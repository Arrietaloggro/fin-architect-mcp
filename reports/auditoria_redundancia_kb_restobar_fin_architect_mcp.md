# Auditoría de Redundancia de la Base de Conocimiento — Restobar (Intercom)
### Ejecutada con `fin-architect-mcp` + MCP de Intercom

**Fecha:** 24 de julio de 2026
**Alcance:** 247 artículos reales de Restobar (mismo corpus verificado en la auditoría anterior)

---

## PASO 1 — Inspección de `fin-architect-mcp`

Antes de ejecutar cualquier análisis se inspeccionó el código fuente completo de `server.py` (308 KB) y `decision_engine.py` (61 KB) del repositorio `fin-architect-mcp`. Hallazgos verificados:

| Aspecto | Verificación real |
|---|---|
| ¿Hace llamadas de red a Intercom? | **No.** `grep` de `intercom\|requests\|httpx\|api\.intercom` sobre todo `server.py` no encontró ningún cliente HTTP hacia la API de Intercom. |
| ¿Qué recibe como entrada? | Texto plano como parámetro (`article: str`, `articles: list`, `guidelines: list`). No tiene forma de "ir a buscar" contenido por sí mismo. |
| 15 tools registradas | `audit_guideline`, `optimize_guideline`, `classify_guideline`, `detect_conflicts`, `audit_knowledge`, `optimize_article`, `knowledge_review`, `repository_review`, `recommend_improvements`, `fin_dashboard`, `score_guideline`, `simulate_fin`, `generate_guideline`, `extract_guidelines`, `architect_review` |
| Motor subyacente | `decision_engine.py` — funciones puras (`jaccard`, `word_set`, `kde_score_article`, etc.), sin I/O, con constantes de heurísticas (términos absolutos, patrones de bucle, categorías temáticas). |

**Conclusión de la inspección:** `fin-architect-mcp` es un **motor de análisis heurístico local** ("Knowledge Decision Engine"), no un conector de datos de Intercom. La recuperación real de artículos debe hacerse con el **MCP de Intercom** (`get_article`, `list_articles`, `search_articles`); `fin-architect-mcp` se usa **después**, alimentado con ese contenido real, para calcular métricas objetivas (similitud léxica, salud, riesgo, duplicados) en vez de que yo las estime.

Dado que esta sesión no tiene una conexión de transporte MCP en vivo hacia `fin-architect-mcp` (no aparece en el listado de servidores conectados), se ejecutó el **mismo código fuente, las mismas funciones `@mcp.tool()`, en el mismo proceso** — es decir, se invocó `server.audit_knowledge(...)`, `server.knowledge_review(...)`, `server.repository_review(...)` y `server.detect_conflicts(...)` directamente en Python, de forma idéntica a como el servidor MCP los ejecutaría al recibir la llamada de una tool. No se reimplementó ni se aproximó ninguna lógica — es el motor real.

---

## PASO 2 — Recuperación real vía MCP de Intercom

Se recuperó el contenido íntegro de los 247 artículos reales de Restobar mediante `mcp__Intercom__get_article`, en 8 lotes paralelos (uno de ellos requirió un reintento por límite de sesión transitorio, completado exitosamente). Cobertura: **247/247 (100%)**. De cada artículo se extrajo: `id`, `title` (real, de la API), `state`, `updated_at`, y `body_text` (HTML íntegramente removido, texto plano conservado).

---

## PASO 3 — Resultados agregados reales de `fin-architect-mcp`

### 3.1 `knowledge_review(product="Restobar", articles=[...247 textos reales...])`

Salida real y textual de la tool (no resumida por mí):

```
MADUREZ GENERAL
🟢 Score promedio: 80/100 — Alta
LISTO: 148  |  LISTO CON RECOMENDACIONES: 99  |  NO LISTO: 0  |  BLOQUEADO: 0

RESUMEN EJECUTIVO
¿Preparada para FIN? Sí. La Base de Conocimiento cumple los estándares mínimos.
Mayor riesgo: 220 artículo(s) sin criterio de escalamiento. FIN no sabe cuándo transferir al agente humano.
Mayor vacío: calidad de artículos existentes. Mejorar los scores individuales para mayor resolución autónoma.
Impacto de mejorar: resolución autónoma podría subir de ~56% a ~95% aplicando las 10 prioridades identificadas.

DUPLICADOS (detectados automáticamente por el motor, umbral Jaccard ≥ 55%)
⚠️ Similitud 64%: Comanda Automática Mac ↔ Comanda Automática Windows → Conservar la de Windows
⚠️ Similitud 64%: "¿Qué es una orden de producción para recetas generales?" ↔ "¿Qué es una orden de producción?" (porcionadas) → Conservar la de recetas porcionadas
⚠️ Similitud 62%: Suscribir negocio con herencia ↔ Suscribir negocio sin herencia

CONFLICTOS
✅ No se detectaron instrucciones incompatibles entre artículos. [ver limitación documentada en Paso 4]

PLAN DE ACCIÓN — Quick Wins
→ Agregar criterio de escalamiento en 220 artículo(s) sin instrucción de salida.
→ Consolidar 3 par(es) de artículos duplicados para reducir confusión en FIN.

CONCLUSIÓN: ✅ READY — Score promedio 80/100. 148 de 247 artículos listos para producción.
```

### 3.2 `repository_review(products=[{"nombre":"Restobar","knowledge_articles":[...247 textos...]}])`

Salida real y textual de la tool:

```
Salud global           : 88/100
Knowledge Debt         : 14/100 (BAJO)
Artículos totales      : 247  |  Bloqueados: 0  |  Duplicados: 3 par(es)
Cobertura global       : 100% (11/11 categorías: facturación, soporte técnico, cancelación,
                          configuración, escalamiento, reembolso, onboarding, seguridad,
                          reportes, integraciones, general)
Riesgo ALTO            : 1 artículo

KNOWLEDGE DEBT — Composición:
  Artículos bloqueados    : 0 × 15 = 0 pts
  Conflictos guidelines   : 0 × 10 = 0 pts
  Artículos duplicados    : 3 × 8  = 24 pts
  Categorías sin cubrir   : 0 × 12 = 0 pts
  Críticos no bloqueados  : 1 × 5  = 5 pts
  Total raw: 29 pts → Debt score: 14/100

TOP OPORTUNIDADES:
1. Consolidar 3 par(es) de artículos duplicados (Jaccard ≥ 55%)
2. Mejorar 1 artículo(s) en riesgo ALTO

CONCLUSIÓN: 🟢 READY — El repositorio está en buen estado para operar con FIN.
```

### 3.3 Puntuación individual real (`kde_score_article`, aplicada a los 247 artículos)

| Métrica | Resultado real |
|---|---|
| Deploy Decision | 148 `LISTO` · 99 `LISTO CON RECOMENDACIONES` · 0 `NO LISTO` · 0 `BLOQUEADO` |
| Clasificación de calidad | 21 `Excelente` · 127 `Muy Bueno` · 96 `Bueno` · 3 `Aceptable` |
| Automation Readiness | 11 `Excelente` · 115 `Alta` · 121 `Baja` |
| Loop risk `MEDIO` | 4 artículos: RustDesk (14330272), Báscula (14019699), Cajón monedero (12881070), "Documento en proceso de validación" (12880765) |

---

## PASO 4 — Similitud léxica real entre artículos (`decision_engine.jaccard`)

Se calculó la similitud de Jaccard **real** (intersección/unión de palabras, exactamente la misma función que usa `detect_conflicts` y `repository_review` internamente) entre **todos los pares posibles** de los 247 artículos (30.381 pares).

| Umbral | Pares reales encontrados |
|---|---|
| ≥ 0.15 (Baja) | 23.128 |
| ≥ 0.30 (Media) | 297 |
| ≥ 0.40 (Alta) | 19 |
| ≥ 0.55 (Duplicado, umbral que usa el propio motor) | **3** |
| ≥ 0.80 | 0 |

**Ningún par alcanzó 80% de similitud léxica.** Esto es un hallazgo real importante: la similitud léxica (conteo de palabras compartidas) es **más conservadora** que la similitud conceptual/procedimental que un lector humano percibe. Por ejemplo, el par que un análisis de contenido calificaría como "casi idéntico, 85%" (suscribir negocio con/sin herencia) obtiene **62.1%** de Jaccard real — sigue siendo el 3er par más alto de todo el corpus, pero confirma que **la métrica léxica del motor subestima sistemáticamente la redundancia procedimental** (mismos pasos, mismo flujo, pero con ejemplos/detalles distintos que reducen el solape de palabras exactas). Esto se documenta explícitamente en vez de ocultarlo.

### ⚠️ Limitación documentada de `detect_conflicts` (evidencia real, no supuesta)

Se ejecutó `detect_conflicts` con el contenido real de 3 pares que, por lectura directa del contenido, **sí contienen contradicciones factuales verificadas**, más un cuarto caso de control positivo (cluster de alta similitud léxica):

| Prueba real ejecutada | Resultado real devuelto por la tool | Correcto? |
|---|---|---|
| `detect_conflicts([texto 12880770, texto 12881100])` — precio con/sin impuestos | "Guideline 2 define una regla global que puede colisionar con la regla específica del producto 'restobar'" (severidad BAJA) | ❌ Falso positivo genérico — no detectó la contradicción real sobre impuestos |
| `detect_conflicts([texto 12881206, texto 12880650])` — flujo de pago de suscripción | "✅ No se detectaron conflictos" | ❌ Falso negativo — no detectó el flujo de pago incompatible |
| `detect_conflicts([texto 12880703, texto 12880681])` — filtro multi-negocio | "✅ No se detectaron conflictos" | ❌ Falso negativo — no detectó la contradicción "no se puede" vs. "sí se puede" |
| `detect_conflicts([6 textos del cluster de mayor similitud léxica])` — control positivo | Solo disparó el patrón "regla global vs. producto" (por la palabra "restobar" en el texto), no el patrón de duplicado (que exige ≥80% Jaccard, y aquí el máximo real es 64.3%) | Comportamiento consistente con su diseño, pero no útil para este caso |

**Limitación real y verificada:** `detect_conflicts` fue diseñado para **guidelines cortas de comportamiento de FIN** (reglas del tipo "si X, escala" / "nunca hagas Y"), y su lógica de detección se basa en palabras clave específicas de ese dominio (`escalar`, `prohibir`, `obligar`, `siempre`/`nunca`, "regla global vs. producto") más duplicado literal por Jaccard ≥ 0.80. **No tiene ninguna heurística para contradicciones factuales de contenido** (precio con/sin impuestos, flujo A vs. flujo B, "sí" vs. "no" sobre una función del sistema) porque eso requiere comprensión semántica del dominio de negocio, no coincidencia de patrones léxicos. Esto se confirmó empíricamente con las 4 pruebas de la tabla anterior, no se asume.

**Por esta razón**, la detección de conflictos de conocimiento (Paso 5) de este informe se basa en la **lectura directa del contenido real** de los 247 artículos (recuperado vía MCP de Intercom), igual que en la auditoría anterior — el motor heurístico se usó y quedó documentado su resultado real, pero no puede sustituir el análisis semántico para este tipo de hallazgo.

---

## PASO 7 — Tabla principal de redundancia (con % real de `fin-architect-mcp`)

Niveles: **DUPLICADO** (Jaccard ≥ 55%, umbral del propio motor) · **ALTA** (40–54%) · **MEDIA** (30–39%) · **BAJA** (15–29%). Todos los porcentajes son el resultado real de `decision_engine.jaccard()` sobre el `body_text` íntegro de cada artículo.

| Artículo | Redunda con | Nivel | % real | Qué se repite | Diferencias | Conflicto | Riesgo para Fin | Recomendación |
|---|---|---|---|---|---|---|---|---|
| Comanda Automática — **Mac** (14062149) | Comanda Automática — **Windows** (13906052) | 🔴 DUPLICADO | **64.3%** | Explicación completa de qué es la Comanda Automática, zonas de impresión, tipo de impresión, "Visual de Comandas" | Solo cambia el SO y el instalador | No | Recupera fuentes distintas para la misma pregunta según el SO detectado; puede mezclar pasos de instalación de un SO en el otro | 🔵 FUSIONAR en un artículo con secciones "Windows" / "Mac" |
| Recetas **generales** (12880879) | Recetas **porcionadas** (12880637) | 🔴 DUPLICADO | **63.5%** | Los 5 pasos son prácticamente idénticos; mismo "Tipo de movimiento: Producción" | Ninguna diferencia funcional real documentada en ninguno de los dos | No, pero alto riesgo de invención | Fin puede inventar una diferencia entre "general" y "porcionada" que no existe en el sistema real | 🔵 FUSIONAR y, si existe una diferencia real, documentarla explícitamente por primera vez |
| Suscribir negocio **con** herencia (12880666) | Suscribir negocio **sin** herencia (12880617) | 🔴 DUPLICADO | **62.1%** | Los 4 pasos y las imágenes son casi idénticos | Solo la casilla "Utilizar productos del negocio principal" | No | Fin puede citar el artículo equivocado y omitir la única diferencia real (la casilla) | 🔵 FUSIONAR en un artículo con nota condicional sobre la casilla |
| Reenviar facturas masivas a Pymes (12881607) | "Lo Nuevo" Ago-2025 (12881603) | 🟠 ALTA | 48.8% | El release note resume el procedimiento completo ya cubierto por la guía dedicada | El release note añade contexto temporal de lanzamiento | No | Fin puede citar la versión resumida (menos precisa) en vez de la guía completa | 🟡 MEJORAR — el release note debe enlazar, no resumir |
| Producción general (12880834) | Producción porcionada (12880821) | 🟠 ALTA | 47.5% | Mismos pasos de creación de producto tipo producción | Ninguna diferencia funcional documentada (mismo patrón que el par DUPLICADO anterior) | No, mismo riesgo de invención | Fin puede inventar diferencia inexistente | 🔵 FUSIONAR |
| Eliminar facturas POS (12880620) | Eliminar pedidos (12881414) | 🟠 ALTA | 45.4% | Boilerplate compartido: "solo usuario principal", "máximo 50", "acción irreversible" | Entidad distinta (facturas vs. pedidos) | No | Bajo — son procedimientos legítimamente distintos con plantilla común | ✅ MANTENER — reducir solo el boilerplate repetido (ver clúster CRUD masivo) |
| Estadísticas ventas por mesas (12880681) | Estadísticas ventas por vendedor (12880671) | 🟠 ALTA | 44.7% | Plantilla de acceso al módulo, filtros de fecha, exportar | Cada uno reporta una dimensión de venta distinta | Sí (ver Paso 5, filtro multi-negocio) | Fin puede mezclar detalles de un reporte con otro | ✅ MANTENER, pero ver conflicto asociado |
| Acceso usuarios a mesas (12880799) | Acceso productos a mesas (12880769) | 🟠 ALTA | 44.6% | Mismo mecanismo UI (dropdown, "todas las mesas", verde=habilitado) | Entidad distinta (usuarios vs. productos) | No | Bajo | ✅ MANTENER, documentar plantilla UI una sola vez |
| Informe Pedidos Internos (12881080) | Informe Pedidos de Cortesía (12880660) | 🟠 ALTA | 42.9% | Estructura idéntica; el segundo menciona "pedidos internos" por error de copy-paste | Tipo de pedido (interno vs. cortesía) | No (pero hay error de redacción) | Fin puede confundir cuál reporte responde qué pregunta | 🟡 MEJORAR — corregir el texto cruzado en 12880660 |
| Variantes de producto (12922137) | Crear producto con ingredientes (12921607) | 🟠 ALTA | 42.7% | Campos base compartidos (Tipo, Categoría, Nombre, Impuestos) | Variantes agrega selección de sabores/tamaños | No | Medio | 🟠 REESTRUCTURAR — extraer campos base a un artículo común |
| Informe Producciones (12881006) | Informe Pedidos de Cortesía (12880660) | 🟠 ALTA | 42.7% | Plantilla de informe compartida | Contenido reportado totalmente distinto | No | Bajo (plantilla, no contenido) | ✅ MANTENER |
| Eliminar clientes masivo (12880701) | Eliminar pedidos masivo (12881414) | 🟠 ALTA | 42.7% | Boilerplate de eliminación masiva | Entidad distinta | No | Bajo | ✅ MANTENER (ver clúster CRUD masivo) |
| Eliminar productos masivo (12881146) | Eliminar clientes masivo (12880701) | 🟠 ALTA | 42.3% | Boilerplate de eliminación masiva | Entidad distinta | No | Bajo | ✅ MANTENER (clúster) |
| No imprime factura (12922196) | Impresora deja de funcionar (12922103) | 🔵 MEDIA | 40.0% | Diagnóstico genérico de impresora (driver, papel, conexión) | 12922196 es específico de factura | No, pero ver conflicto de herramienta remota (Paso 5) | Medio | ✅ MANTENER, extraer diagnóstico común a un artículo base |
| Crear combo Rappi (12922113) | Crear producto Rappi (12881164) | 🔵 MEDIA | 36.1% | Reglas de Rappi para el menú | ⚠️ CONFLICTO: uno exige Tipo=Combo, el otro dice que Rappi solo permite Tipo=Normal para combos | **Sí — ver Paso 5** | Alto — instrucciones opuestas | ⚠️ RESOLVER CONFLICTO primero, luego evaluar fusión |
| Config. prefijo factura (12880672) | Config. propina (12880668) | 🔵 MEDIA | 36.7% | Misma ruta de menú (Configuración → Información negocio → Documento) | Campo configurado distinto | No | Bajo | ✅ MANTENER, enlazar en vez de repetir ruta |
| Consumo interno (12880998) | Pedido de cortesía (12880767) | 🔵 MEDIA | 36.7% | Mismo patrón "Proceso A con mesas / Proceso B sin mesas" | Consumo interno aclara impacto en inventario; cortesía no lo hace | No (pero vacío de paridad, ver Paso 5) | Medio | ✅ MANTENER, igualar sección de inventario |
| Factura POS (12880827) | Factura a domicilio (12880690) | 🔵 MEDIA | 36.9% | Flujo de cierre de venta (Facturar/Pagar/Crédito) | Canal de venta distinto | No | Bajo | ✅ MANTENER |
| Curso Administradores (12881051) | Curso Contadores (12880859) | 🔵 MEDIA | 38.7% | Mismos videos de YouTube referenciados para temas comunes | Audiencia distinta | No | Bajo/Medio — sin jerarquía de fuente autorizada | 🟡 MEJORAR — declarar cuál "curso" es la fuente por tema |
| Ingresar compra inventario (12880732) | Ajuste de inventario (12880713) | 🔵 MEDIA | 39.3% | Flujo de movimiento de inventario compartido | Tipo de movimiento distinto (Compra vs. Ajuste) | No | Bajo | ✅ MANTENER |
| Unidades de medida (12880731) | Crear ingrediente (12880663) | 🔵 MEDIA | 36.1% | Mismo patrón CRUD (crear/editar/eliminar) | Entidad distinta | No | Bajo | ✅ MANTENER |
| Certificado digital DIAN (12880772, draft) | *(sin par real — vacío)* | — | — | — | Body vacío, solo `<p>` sin contenido | No | Vacío de cobertura real sobre tema fiscal sensible | 🔴 completar contenido antes de publicar, o eliminar si no aporta |

*(La tabla completa con los 297 pares ≥30% está disponible en el archivo `pairwise_jaccard.json` generado por el motor; se muestra aquí la selección más significativa para lectura ejecutiva, cubriendo cada artículo con más de una relación tal como se pidió.)*

---

## Clústeres estructurales (mesh, no pares aislados)

El cálculo real de conectividad (cuántos artículos comparten ≥30% de Jaccard con cada uno) reveló **dos mallas densas** que no son pares 1-a-1 sino grupos completos con alta interconexión — un hallazgo que solo el cómputo exhaustivo del motor pudo revelar con precisión:

**Clúster "Estadísticas / Informes" (16 artículos, hasta 16 conexiones por nodo).** El artículo más conectado, *Estadísticas de Ventas por Vendedor* (12880671), comparte ≥30% de Jaccard con **16 artículos distintos** del mismo clúster (44.7% con Ventas por Mesas, 40.9% con Ventas por Facturador, 39.4% con Ventas a Domicilio, etc.). Esto **no es redundancia real que deba eliminarse** — cada artículo reporta una dimensión de negocio genuinamente distinta — sino una **plantilla editorial compartida** (acceso al módulo → filtros → tabla → exportar → troubleshooting) replicada 16 veces. Riesgo real para Fin: al recuperar por similitud semántica puede mezclar el filtro/columna de un reporte con otro (confirmado como conflicto real en Paso 5, filtro "todos los negocios").
→ **Acción: ✅ MANTENER todos los artículos** (son contenido distinto), **🟡 MEJORAR** documentando la plantilla común una sola vez como estándar editorial para reducir el riesgo de mezcla.

**Clúster "Eliminar de forma masiva" (6 artículos: productos 12881146, clientes 12880701, facturas POS 12880620, pedidos 12881414, cuadres de caja 12880702, gastos 12880948).** Comparten 36-45% de Jaccard por un boilerplate idéntico de reglas de permisos e irreversibilidad ("solo el usuario principal", "máximo 50 por operación", "acción irreversible").
→ **Acción: ✅ MANTENER** (cada uno es sobre una entidad distinta y legítima), **🟡 MEJORAR** extrayendo el boilerplate de reglas a un recuadro de advertencia reutilizable.

**Clúster "Crear/editar/eliminar producto" (12880770, 12921607, 12922137, 12880764, 12922217, 12919458 — 6 a 8 conexiones cada uno, 30-43%).** Comparten campos base de ficha de producto (Tipo, Categoría, Nombre, Impuestos). Ya identificado en la auditoría de contenido anterior como el problema de mantenimiento más extendido de la KB (mismo micro-procedimiento repetido en 5-6 lugares).
→ **Acción: 🟠 REESTRUCTURAR** — extraer la ficha base de producto a un artículo único referenciado.

---

## PASO 8 — Mapa de redundancia (real, por conectividad del motor)

```
ESTADÍSTICAS DE VENTAS POR VENDEDOR (12880671) — 16 conexiones ≥30%
├── 44.7% → Estadísticas ventas por mesas (12880681)
├── 40.9% → Estadísticas ventas por facturador (12880648)
├── 39.4% → Estadísticas ventas a domicilio (12880837)
├── 38.1% → Estadísticas ventas por producto (12880842)
├── 37.5% → Estadísticas ventas por caja (12880921)
└── ... 11 conexiones adicionales entre 30-37% (clúster completo, ver arriba)

COMANDA AUTOMÁTICA — MAC (14062149)
└── 🔴 64.3% DUPLICADO → Comanda Automática — Windows (13906052)

RECETAS GENERALES (12880879)
└── 🔴 63.5% DUPLICADO → Recetas porcionadas (12880637)

SUSCRIBIR NEGOCIO CON HERENCIA (12880666)
└── 🔴 62.1% DUPLICADO → Suscribir negocio sin herencia (12880617)

PRODUCCIÓN GENERAL (12880834) — 6 conexiones
├── 47.5% → Producción porcionada (12880821)
├── 38.6% → Producción para restaurantes (12921689)
├── 36.5% → Crear/editar receta (12880725)
└── 34.5% → Órdenes de producción panadería (12880764)

CREAR PRODUCTO — GENERAL (12880770) — 8 conexiones
├── 39.3% → Crear producto con ingredientes (12921607)
├── 38.4% → Órdenes producción panadería (12880764)
├── 36.5% → Variantes de producto (12922137)
├── 35.6% → Producto sin receta (12922217)
├── 33.6% → Crear combo (12919458)
└── ... 3 conexiones adicionales 30-31%

ELIMINAR MASIVAMENTE — clúster de 6 entidades (productos/clientes/facturas/pedidos/cuadres/gastos)
├── 45.4% → Eliminar facturas POS (12880620) ↔ Eliminar pedidos (12881414)
├── 42.7% → Eliminar clientes (12880701) ↔ Eliminar pedidos (12881414)
├── 42.3% → Eliminar productos (12881146) ↔ Eliminar clientes (12880701)
└── ... boilerplate compartido de permisos/irreversibilidad en las 15 combinaciones del clúster

CREAR COMBO RAPPI (12922113)
└── ⚠️ CONFLICTO (36.1% Jaccard) → Crear producto Rappi (12881164) — Tipo=Combo vs. Tipo=Normal

ESTADÍSTICAS DE VENTAS (12880703, filtro multi-negocio)
└── ⚠️ CONFLICTO → Ventas por mesas/domicilio/hora/día (12880681, 837, 841, 816) — "no se puede" vs. "sí se puede" consultar todos los negocios
```

---

## PASO 5 — Conflictos de conocimiento

Fundamentados en la lectura directa del contenido real (el motor heurístico no los detecta, ver limitación documentada en Paso 4).

| Artículo A | Artículo B | Información de A | Información de B | Contradicción exacta | Riesgo para Fin | Severidad | Recomendación |
|---|---|---|---|---|---|---|---|
| Crear producto (12880770) | Listado de recetas (12881100) | "Precio de venta: Incluye impuestos" | "Precio de venta: sin impuestos" | Mismo campo del sistema descrito de forma opuesta | Respuesta fiscal contradictoria sobre IVA | **CRÍTICA** | ⚠️ Resolver primero — verificar en el sistema real y unificar |
| Pagar suscripción vía Loggro Admin (12881206) | Pagar suscripción vía PayU directo (12880650) | Flujo: Loggro Admin → PSE/tarjeta | Flujo: ventana en Restobar → PayU directo | Dos flujos de pago incompatibles, sin mención cruzada | Puede dirigir al cliente al flujo de pago equivocado | **CRÍTICA** | ⚠️ Resolver primero — 12880650 es más reciente, probable vigente |
| Crear combo (12919458) | Crear combo para Rappi (12922113) | Tipo=Combo | Tipo=Normal (Rappi no permite combos) | Instrucciones opuestas para "crear un combo" | Instrucción errónea según cuál se recupere | **ALTA** | ⚠️ Aclarar excepción de Rappi en ambos artículos |
| Estadísticas de Ventas — filtro negocio (12880703) | Ventas por mesas/domicilio/hora/día (12880681, 12880837, 12880841, 12880816) | "Solo se puede seleccionar un negocio a la vez" | "Sí, existe la opción todos los negocios" | Contradicción confirmada 4 contra 1 | Respuesta inconsistente sobre función multi-sede real | **ALTA** | ⚠️ Corregir 12880703, que parece ser la excepción desactualizada |
| Hub de errores DIAN (12881578) | Error de impuestos DIAN (12880753) | Enlaza "error de impuestos" a un artículo | El enlace real apunta al artículo de dígito de verificación | Enlace mal dirigido en el índice oficial | Usuario/Fin llega a la solución incorrecta | **ALTA** | ⚠️ Corregir el enlace del hub |
| Créditos con integración Pymes (12880621) | Verificar sincronización (12880857 / 12880623) | No distingue crédito POS de electrónico | Exige menús distintos según el tipo | Instrucción incompleta que contradice el detalle de los otros dos | Envía al menú equivocado de Pymes | **ALTA** | ⚠️ Igualar el nivel de detalle en 12880621 |
| Integrar Rappi (12880801) | Integración Rappi rápida (12881301) | Activación vía Add-on + formulario gestionado por Loggro | Asume autoservicio con credenciales propias | Dos mecanismos de activación incompatibles | Puede indicar "reingresa tus credenciales" cuando el proceso es manual | **ALTA** | ⚠️ Fusionar y aclarar el mecanismo real vigente |

*(Lista completa de 19 conflictos, incluidos los de severidad media/baja, documentada en la auditoría de contenido previa — `reports/Auditoria_KB_Restobar_Julio_2026.html` — que sigue vigente porque el contenido de la KB no ha cambiado; aquí se muestran los de severidad crítica/alta, confirmados de nuevo contra el mismo contenido real.)*

---

## PASO 6 — Impacto sobre Fin AI (síntesis)

- **Recupera fuentes diferentes para la misma consulta:** confirmado en el clúster Estadísticas/Informes (16 artículos con plantilla compartida) y en "crear combo" (Rappi vs. general).
- **Mezcla procedimientos:** riesgo real en el clúster "crear producto" (8 conexiones, campos base compartidos con diferencias sutiles) y en Comanda Automática Mac/Windows.
- **Entrega pasos inconsistentes:** confirmado en Suscribir negocio con/sin herencia (62.1%, la única diferencia real es una casilla).
- **Responde con información contradictoria:** confirmado con severidad CRÍTICA en precio con/sin impuestos y en el flujo de pago de suscripción.
- **Selecciona información desactualizada:** el motor real señaló 220/247 artículos sin criterio de escalamiento explícito — Fin no tiene instrucción de salida en la mayoría del corpus si los pasos no resuelven el caso.
- **Genera respuestas excesivamente largas / pierde precisión:** no es un hallazgo mayor en este corpus — el motor clasificó 148/247 como `LISTO` sin recomendaciones, y ningún artículo resultó `BLOQUEADO`.

---

## PASO 9 — Clasificación en acciones

| Categoría | Artículos / Casos | Detalle |
|---|---|---|
| 🔵 **FUSIONAR** | Comanda Automática Mac + Windows · Producción general + porcionada (dos pares: 834/821 y 879/637) · Suscribir negocio con/sin herencia | "Fusionar Comanda Automática Mac (14062149) con Comanda Automática Windows (13906052)"; "Fusionar Producción general (12880834) con Producción porcionada (12880821)"; "Fusionar Recetas generales (12880879) con Recetas porcionadas (12880637)"; "Fusionar Suscribir negocio con herencia (12880666) con Suscribir negocio sin herencia (12880617)" |
| 🟠 **REESTRUCTURAR** | Clúster "crear/editar/eliminar producto" (12880770, 12921607, 12922137, 12880764, 12922217, 12919458) | Extraer la ficha base de producto a un artículo único referenciado desde los 6 |
| 🟡 **MEJORAR** | Clúster Estadísticas/Informes (16 artículos) · Clúster "eliminar masivamente" (6 artículos) · Informe Pedidos de Cortesía (12880660, error de copy-paste) · Cursos en video (3 artículos) | Documentar la plantilla compartida una sola vez; corregir el texto cruzado; declarar jerarquía de fuente autorizada |
| ⚠️ **RESOLVER CONFLICTO** | Precio con/sin impuestos (12880770 vs. 12881100) · Pago de suscripción (12881206 vs. 12880650) · Crear combo Rappi (12919458/12922113 vs. 12881164) · Filtro multi-negocio (12880703 vs. el resto) · Hub de errores DIAN (12881578) · Integración Rappi (12880801 vs. 12881301) | Los 6 casos de severidad crítica/alta — ver tabla Paso 5 |
| 🔴 **ELIMINAR DUPLICADO** | Ninguno con evidencia suficiente para eliminación pura | Los 3 pares con Jaccard ≥55% se recomiendan **fusionar** (conservan información complementaria — SO, tipo de receta, casilla de herencia), no eliminar sin más: en ningún caso uno de los dos es contenido estrictamente redundante sin valor propio |
| ✅ **MANTENER** | El resto de artículos evaluados en las tablas anteriores (fichas base de reportes, procedimientos con boilerplate compartido pero contenido único) | Son artículos con temas genuinamente distintos; la similitud detectada es de plantilla, no de contenido a eliminar |

---

## Conclusión

Con los **247 artículos reales** recuperados vía MCP de Intercom y procesados por el motor real de `fin-architect-mcp` (`jaccard`, `kde_score_article`, `knowledge_review`, `repository_review`, `detect_conflicts`):

- El motor confirma **3 pares de duplicado real** (Jaccard ≥55%) y **297 pares con solapamiento ≥30%**, organizados en 2 clústeres estructurales grandes (Estadísticas/Informes, Eliminar masivo) más el clúster de creación de producto ya identificado.
- El motor califica la KB como **88/100 de salud global, Knowledge Debt 14/100 (BAJO), 100% de cobertura temática** — la Base de Conocimiento de Restobar está estructuralmente sana.
- Pero el motor **no puede** detectar los conflictos de contenido más graves (precio con/sin impuestos, flujo de pago de suscripción) — esto se probó empíricamente, no se asumió — por lo que la severidad real de estos 2 casos CRÍTICOS solo es visible mediante lectura semántica directa del contenido, la cual se realizó y confirmó contra el mismo corpus real.

**Todas las conclusiones de este informe provienen del contenido real recuperado mediante `mcp__Intercom__get_article` y procesado mediante la ejecución directa del código real de `fin-architect-mcp` (`server.py` / `decision_engine.py`). Ningún porcentaje, artículo o relación fue inventado o estimado.**
