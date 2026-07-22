# Arnés de auditoría — Julio 2026

Código y resultados crudos usados para producir `../auditoria_arquitectura_pautas_fin_julio_2026.md`.

Este arnés importa `server.py`/`decision_engine.py` directamente (sin transporte MCP/SSE) y ejecuta
las herramientas reales (`audit_guideline`, `score_guideline`, `classify_guideline`,
`optimize_guideline`, `detect_conflicts`, `extract_guidelines`, `generate_guideline`, `simulate_fin`)
contra las 41 pautas reconstruidas en `guidelines_registry.py`.

## Reproducir

Requiere el paquete `mcp` (no está en `requirements.txt` del proyecto porque el servidor normalmente
corre vía SSE; aquí se importa en proceso):

```bash
python3 -m venv /tmp/venv-audit
source /tmp/venv-audit/bin/activate
pip install mcp uvicorn starlette httpx
cd reports/auditoria_julio_2026_harness
python3 run_audit.py
```

Esto regenera `audit_results.json` con los 41 resultados de herramienta. `gap_validation_results.json`
se generó con un script equivalente y ad-hoc para las 4 llamadas de validación de vacíos funcionales
(`extract_guidelines` x2, `generate_guideline`, `simulate_fin`) descritas en la Sección 5 del informe;
no está incluido como script separado porque fue una invocación única, pero su salida cruda sí se
conserva para inspección.

## Archivos

- `guidelines_registry.py` — registro de las 41 pautas con su texto reconstruido y fuente documentada.
- `run_audit.py` — ejecuta las 5 herramientas principales sobre las 41 pautas + `detect_conflicts` cruzado.
- `audit_results.json` — salida cruda de esa ejecución.
- `gap_validation_results.json` — salida cruda de `extract_guidelines`/`generate_guideline`/`simulate_fin`
  usados para validar los vacíos funcionales de la Sección 5 del informe.
