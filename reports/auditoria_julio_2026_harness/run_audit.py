# -*- coding: utf-8 -*-
"""
Ejecuta las herramientas REALES del MCP FIN Architect (server.py) contra las
41 pautas del registro, para producir evidencia objetiva y reproducible:
  - score_guideline    -> puntaje 0-100 + desglose 10 criterios
  - audit_guideline    -> issues/sugerencias
  - classify_guideline -> categoría, subcategoría, riesgo, prioridad
  - optimize_guideline -> hallazgos, riesgo, versión optimizada
  - detect_conflicts   -> conflictos cruzados sobre el set completo y por categoría

No se inventa ningún score: todos salen de decision_engine.py / server.py
ejecutados directamente.
"""
import asyncio
import json
import os
import re
import sys

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, _REPO_ROOT)
sys.path.insert(0, os.path.dirname(__file__))
import server  # noqa: E402

from guidelines_registry import GUIDELINES  # noqa: E402


def parse_score(text):
    m = re.search(r"SCORE GENERAL\s*\n+\s*(\d+)/100", text)
    return int(m.group(1)) if m else None


def parse_risk(text):
    m = re.search(r"RIESGO\s*\n+\s*(\w+)", text)
    return m.group(1) if m else None


def parse_classify(text):
    cat = re.search(r"\*\*Categoría principal:\*\*\s*(.+)", text)
    sub = re.search(r"\*\*Subcategoría:\*\*\s*(.+)", text)
    risk = re.search(r"\*\*Nivel de riesgo:\*\*\s*(.+)", text)
    prio = re.search(r"\*\*Prioridad:\*\*\s*(.+)", text)
    return {
        "categoria_principal": cat.group(1).strip() if cat else None,
        "subcategoria": sub.group(1).strip() if sub else None,
        "nivel_riesgo": risk.group(1).strip() if risk else None,
        "prioridad": prio.group(1).strip() if prio else None,
    }


def parse_audit_issues(text):
    issues = re.findall(r"^- (.+)$", text, re.MULTILINE)
    has_no_issue = "Sin problemas críticos detectados" in text
    return issues, has_no_issue


def parse_optimize(text):
    risk_m = re.search(r"NIVEL DE RIESGO\s*\n+\s*(\w+)", text)
    findings_block = re.search(r"PROBLEMAS DETECTADOS\s*\n+(.*?)\n+NIVEL DE RIESGO", text, re.DOTALL)
    findings = []
    if findings_block:
        findings = [l.strip("- ").strip() for l in findings_block.group(1).splitlines() if l.strip()]
    return {"riesgo": risk_m.group(1) if risk_m else None, "hallazgos": findings}


async def main():
    results = []
    for g in GUIDELINES:
        product = "restobar" if g["categoria"] != "Legado" else "general"
        audit_text = await server.audit_guideline(guideline=g["texto"], product=product)
        score_text = await server.score_guideline(guideline=g["texto"], product=product)
        classify_text = await server.classify_guideline(guideline=g["texto"], product=product)
        optimize_text = await server.optimize_guideline(guideline=g["texto"])

        issues, no_issues = parse_audit_issues(audit_text)
        entry = {
            "id": g["id"],
            "nombre": g["nombre"],
            "categoria": g["categoria"],
            "estado": g["estado"],
            "frecuencia": g["frecuencia"],
            "fallas_documentadas": g["fallas"],
            "texto_reconstruido": g["texto"],
            "score": parse_score(score_text),
            "score_risk": parse_risk(score_text),
            "audit_issues": issues,
            "audit_no_issues": no_issues,
            "classify": parse_classify(classify_text),
            "optimize": parse_optimize(optimize_text),
            "raw": {
                "audit": audit_text,
                "score": score_text,
                "classify": classify_text,
                "optimize": optimize_text,
            },
        }
        results.append(entry)

    # ── detect_conflicts sobre el set completo de pautas ACTIVAS ──────────
    active = [g for g in GUIDELINES if g["categoria"] != "Legado"]
    all_texts = [g["texto"] for g in active]
    conflicts_full = await server.detect_conflicts(guidelines=all_texts, product="restobar")

    # Conflictos dentro de cada categoría (más precisos, mismo dominio funcional)
    conflicts_by_cat = {}
    cats = sorted(set(g["categoria"] for g in active))
    for cat in cats:
        texts = [g["texto"] for g in active if g["categoria"] == cat]
        ids = [g["id"] for g in active if g["categoria"] == cat]
        if len(texts) >= 2:
            res = await server.detect_conflicts(guidelines=texts, product="restobar")
            conflicts_by_cat[cat] = {"ids_en_orden": ids, "resultado": res}

    # Conflictos activas vs legado (para decidir si retirar/mantener las 6 legado)
    legacy = [g for g in GUIDELINES if g["categoria"] == "Legado"]
    conflicts_legacy_pairs = {}
    successor_map = {
        "842008": "884013", "842015": "884026", "842047": "878286",
        "805168": "881675", "619854": "881687",
    }
    for lg in legacy:
        succ_id = successor_map.get(lg["id"])
        if succ_id:
            succ = next(x for x in GUIDELINES if x["id"] == succ_id)
            pair_texts = [lg["texto"], succ["texto"]]
            res = await server.detect_conflicts(guidelines=pair_texts, product="restobar")
            conflicts_legacy_pairs[f"{lg['id']}_vs_{succ_id}"] = res

    output = {
        "guidelines": results,
        "conflicts_full_active_set": conflicts_full,
        "conflicts_by_category": conflicts_by_cat,
        "conflicts_legacy_vs_successor": conflicts_legacy_pairs,
    }

    out_path = os.path.join(os.path.dirname(__file__), "audit_results.json")
    with open(out_path, "w") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print("DONE. Guidelines processed:", len(results))
    print("Active set size for detect_conflicts:", len(all_texts))


if __name__ == "__main__":
    asyncio.run(main())
