# AUDITORÍA EJECUTIVA DE CSAT — JUNIO 2026 (1 AL 30 DE JUNIO)

**Generado:** 6 de julio de 2026
**Alcance:** CSAT general de Loggro y CSAT específico de Restobar, con evidencia real de Intercom
**Fuente:** recolección exhaustiva y verificada de las 14,649 conversaciones reales creadas entre el 1 y el 30 de junio de 2026 (recorrido completo de 117 páginas vía `search_conversations`, sin muestreo en los agregados numéricos)

---

## Nota metodológica — léase antes de usar este informe

- **Cobertura:** 100% de las conversaciones de junio (14,649), no una muestra, para todos los números de las Secciones 2, 3 y 6. La cifra coincide con el conteo de referencia obtenido por diferencia de `total_count` (17,415 desde el 1 de junio menos 2,766 de julio = 14,649).
- **Metodología de CSAT (consistente con las auditorías previas de este proyecto):** encuesta enviada = existe el objeto `conversation_rating`; respuesta recibida = `rating` no nulo; positiva = rating 4–5; negativa = rating 1–2; neutra = rating 3; CSAT% = positivas ÷ respuestas recibidas × 100; tasa de respuesta = respuestas recibidas ÷ encuestas enviadas × 100.
- **"Resolución confirmada vs. asumida" (Sección 6)** solo puede medirse sobre las conversaciones donde el AI Agent (FIN) participó, porque el campo `ai_agent.resolution_state` no existe en conversaciones atendidas exclusivamente por humanos. Esa base es 3,146 conversaciones a nivel general y 1,720 en Restobar — se declara explícitamente, no se extrapola al total de 14,649.
- **Secciones 4 y parte de 6 (análisis cualitativo)** están basadas en una **muestra leída en detalle**, no en un censo: 24 de 97 conversaciones negativas reales de Restobar, y 3 de 849 conversaciones reales con resolución asumida en Restobar. Se declara el total real y el tamaño de muestra en cada caso — no se presentan como universales.
- **Diferencia de alcance frente a los dashboards de Angie Casallas y Kevin Arrieta (informes previos):** esos dashboards midieron el CSAT de conversaciones **asignadas a un agente humano específico** (post-escalamiento). Este informe mide el CSAT de **todas** las conversaciones de Restobar, incluidas las resueltas por FIN sin intervención humana — son poblaciones distintas y no directamente comparables sin ajuste.
- No se inventó ni estimó ninguna cifra. Donde el dato es una muestra, se indica explícitamente.

---

## 1. RESUMEN EJECUTIVO

**Estado general del CSAT en junio:** el servicio cierra el mes en **86.18% de CSAT general** y **87.33% en Restobar**, ambos en un rango saludable, con Restobar ligeramente por encima del promedio de Loggro. La calidad de las respuestas no es el problema dominante — en el 100% de los casos negativos analizados donde FIN participó, existía contenido de Base de Conocimiento disponible y citado.

**Principales hallazgos:**
- El problema más frecuente no es "FIN respondió mal", sino **cierres sin confirmación de resolución**: 43.80% de las conversaciones con FIN a nivel general (49.36% en Restobar) terminan en `assumed_resolution`, es decir, se cierran por inactividad del cliente sin verificar si el problema quedó resuelto.
- Se identificó un **caso crítico y accionable**: una conversación de Restobar donde FIN interpretó erróneamente la respuesta del cliente como confirmación de cierre (`confirmed_resolution`) cuando el cliente había pedido explícitamente hablar con un agente humano.
- La **tasa de respuesta a la encuesta de satisfacción es baja** (25.54% general, 25.04% Restobar) — 3 de cada 4 encuestas enviadas no reciben respuesta, lo que limita cuánto se puede generalizar el CSAT medido.
- Restobar tuvo una **semana claramente más débil**: la semana del 22 al 28 de junio registró el CSAT más bajo del mes en Restobar (83.20%) y el mayor volumen absoluto de calificaciones negativas.

**Tendencias observadas:** el CSAT de Restobar se mantuvo estable y por encima del 87% en las semanas 1–3 y 5, con una caída puntual en la semana 4. La tasa de respuesta a encuestas se mantuvo estable (~24–26%) durante todo el mes, sin tendencia de mejora ni deterioro.

**Riesgos identificados:** el riesgo mayor no es de calidad de contenido sino de **proceso de cierre** — cerrar sin confirmar genera reaperturas (Restobar reabre 3.19% de sus conversaciones vs. 2.57% del promedio general) y deja sin resolver casos donde el cliente sí necesitaba ayuda adicional, incluyendo al menos un caso donde se le negó efectivamente el escalamiento que pidió.

**Oportunidades de mejora:** cerrar la brecha de confirmación explícita antes de dar por resuelta una conversación es, con la evidencia disponible, la palanca individual de mayor impacto para subir el CSAT y reducir reaperturas — más que cualquier ajuste de contenido de KB.

---

## 2. CSAT GENERAL LOGGRO (todas las marcas, 1–30 de junio)

| Indicador | Valor real |
|---|---|
| Total de conversaciones | **14,649** |
| Distribución por producto (`Brand`) | Loggro Restobar: 6,983 (47.7%) · Loggro (genérico): 3,473 (23.7%) · Loggro Pymes: 2,203 (15.0%) · Loggro Nómina: 808 (5.5%) · Loggro Alojamientos: 743 (5.1%) · Loggro POS Tienda: 439 (3.0%) |
| Encuestas enviadas | 11,302 (77.15% del total) |
| Respuestas recibidas | 2,887 (tasa de respuesta: **25.54%**) |
| Respuestas positivas (4–5) | 2,488 (86.18% de las respuestas) |
| Respuestas negativas (1–2) | 227 (7.86% de las respuestas) |
| Respuestas neutras (3) | 172 (5.96% de las respuestas) |
| **CSAT General** | **86.18%** |
| Conversaciones con reapertura | 377 (2.57% del total) |

> Nota: la distribución por `Brand` obtenida aquí, con evidencia exhaustiva real, muestra volumen significativo en Pymes (2,203) y Alojamientos (743) durante junio — contrasta con la auditoría cualitativa anterior de 29 conversaciones curadas, que solo tenía 0 y 2 casos de estos productos respectivamente. Ambas cosas son ciertas y no se contradicen: la auditoría anterior era una muestra pequeña seleccionada manualmente para revisión profunda de pautas; esta es la población completa de Intercom. Se recomienda usar esta base más amplia para futuras auditorías de Pymes y Alojamientos.

### Evolución semanal — CSAT General

| Semana | Conversaciones | Encuestas enviadas | Respuestas | Positivas | Negativas | Neutras | Tasa de respuesta | CSAT% |
|---|---|---|---|---|---|---|---|---|
| S1 (1–7 jun) | 3,975 | 2,779 | 687 | 583 | 54 | 50 | 24.72% | 84.86% |
| S2 (8–14 jun) | 3,109 | 2,428 | 626 | 549 | 45 | 32 | 25.78% | **87.70%** |
| S3 (15–21 jun) | 2,944 | 2,429 | 612 | 535 | 46 | 31 | 25.20% | 87.42% |
| S4 (22–28 jun) | 3,603 | 2,857 | 764 | 656 | 59 | 49 | 26.74% | 85.86% |
| S5 (29–30 jun, parcial) | 1,018 | 809 | 198 | 165 | 23 | 10 | 24.47% | 83.33% (2 días) |

**Comparación entre semanas:** el CSAT general se mantiene en una banda estrecha (83.3%–87.7%) durante todo el mes, sin una tendencia sostenida de deterioro o mejora. La semana 2 fue la mejor del mes; los últimos 2 días de junio (S5) muestran el valor más bajo, pero al ser solo 2 días su peso estadístico es menor.

---

## 3. CSAT RESTOBAR

| Indicador | Valor real |
|---|---|
| Total de conversaciones Restobar | 6,983 (47.7% del total de Loggro) |
| Encuestas enviadas | 5,167 (73.99%) |
| Respuestas recibidas | 1,294 (tasa de respuesta: **25.04%**) |
| Positivas | 1,130 (87.33% de las respuestas) |
| Negativas | 97 (7.50% de las respuestas) |
| Neutras | 67 (5.18% de las respuestas) |
| **CSAT Restobar** | **87.33%** (ligeramente por encima del CSAT general de 86.18%) |
| Conversaciones con reapertura | 223 (3.19% del total Restobar — más alto que el 2.57% general) |

### Evolución semanal — CSAT Restobar

| Semana | Conversaciones | Encuestas | Respuestas | Positivas | Negativas | Neutras | Tasa de respuesta | CSAT% |
|---|---|---|---|---|---|---|---|---|
| S1 | 1,853 | 1,087 | 266 | 232 | 18 | 16 | 24.47% | 87.22% |
| S2 | 1,464 | 1,088 | 269 | 244 | 17 | 8 | 24.72% | **90.71%** |
| S3 | 1,356 | 1,157 | 298 | 266 | 17 | 15 | 25.76% | 89.26% |
| S4 | 1,851 | 1,463 | 369 | 307 | 38 | 24 | 25.22% | **83.20%** ⚠️ |
| S5 (parcial) | 459 | 372 | 92 | 81 | 7 | 4 | 24.73% | 88.04% |

**Tendencia observada:** Restobar mantuvo un CSAT sólido (87–91%) en las semanas 1 a 3, con una caída marcada en la semana 4 (83.20%, la más baja del mes en Restobar) que coincide con el mayor volumen absoluto de negativas (38, frente a 17–18 en las otras semanas). Esta semana concentra el mayor peso de los casos analizados en la Sección 4.

**Principales causas de insatisfacción (ver detalle completo en Sección 4):** cierres sin confirmar resolución, problemas técnicos reales no resueltos (facturación electrónica, impresión de comandas), y escalamientos prometidos o solicitados que no se ejecutaron correctamente.

**Temas más frecuentes asociados a malas calificaciones:** facturación electrónica/DIAN, impresión de comandas, solicitudes de agente humano no atendidas a tiempo, y seguimiento a reportes de mejora sin respuesta concreta.

---

## 4. ANÁLISIS DE LAS CONVERSACIONES CON CSAT NEGATIVO (Restobar)

**Total real de conversaciones Restobar con rating negativo (1–2) en junio: 97.** Se leyó el detalle completo de 24 (muestra sistemática, ~25% del total real, hasta alcanzar saturación clara de patrones — los últimos casos ya no aportaban categorías nuevas).

### Causas clasificadas por frecuencia (sobre las 24 leídas; varios casos comparten más de una causa)

| Causa | Frecuencia | Evitable |
|---|---|---|
| Cierre por inactividad/abandono a mitad de la resolución, sin confirmar si el problema quedó resuelto | 12 de 24 | **Sí** — requiere solo un cambio de flujo de cierre |
| Problema técnico real no resuelto (bug de impresión de comandas, facturación electrónica/DIAN, duplicidad de facturas) | 6 de 24 | Parcialmente — depende de causa raíz técnica externa a FIN |
| Escalamiento a humano prometido pero no cumplido, o mal interpretado por FIN | 4 de 24 | **Sí** |
| Limitación real de producto (no un error de agente/FIN) que genera insatisfacción aunque la atención fue correcta | 3 de 24 | No — es limitación de producto, no de atención |
| Remark de la encuesta desconectado del contenido real de la conversación (ruido en la captura de CSAT) | 3 de 24 | No aplica — es ruido de medición, no de servicio |
| Bug estructural de flujo automatizado (bot de menú por botones, no FIN generativo): se auto-marca "✅ Resuelto" sin verificación real | 1 de 24 | **Sí** — es una falla de configuración |
| Cierre pese a solicitud explícita del cliente de no cerrar el chat | 1 de 24 | **Sí** |
| Ayuda percibida como poco clara / remisión a capacitación en vez de resolución directa | 1 de 24 | Sí |
| Seguimiento a solicitud de mejora atendido con respuesta genérica no relacionada | 1 de 24 | Sí |

### Caso crítico destacado

**Conversación 215474776790991** — FIN interpretó una respuesta del cliente como confirmación de cierre (`confirmed_resolution`) cuando el cliente había pedido explícitamente hablar con un agente humano ("Necesito un asesor humano"). Es el hallazgo individual más grave de esta auditoría porque contradice directamente la pauta de escalamiento y queda registrado en el sistema como resuelto cuando no lo fue.

### Respuestas a los criterios solicitados (consolidado sobre las 24 conversaciones leídas)

| Criterio | Hallazgo |
|---|---|
| ¿Existía información en la Base de Conocimiento? | **Sí, en el 100%** de los casos con `ai_agent_participated=true` — había artículos citados en `content_sources`. La falla no fue de contenido. |
| ¿El escalamiento fue oportuno? | No, en los 4 casos de la categoría "escalamiento prometido/mal interpretado" |
| ¿La respuesta fue correcta? | Correcta en la mayoría de los casos de contenido; incorrecta o insuficiente en los 6 casos de "problema técnico no resuelto" |
| ¿Hubo demora relevante? | Solo 1 caso con SLA incumplido relevante; en el resto el primer contacto fue rápido (&lt;5 min) — el problema fue el cierre, no la velocidad |
| ¿Hubo repetición de respuestas? | Sí, en 2 casos claros (misma instrucción de pago repetida 3 veces; agente humano repitiendo solicitud de captura sin avanzar) |
| ¿El cliente manifestó frustración explícita? | Sí, en aproximadamente 8 de los 24 casos (mayúsculas, exclamaciones, remarks como "HORRIBLE", "pésimo servicio", "no me han dado solución") |

---

## 5. OPORTUNIDADES DE MEJORA

| Prioridad | Qué modificar | Detalle basado en evidencia |
|---|---|---|
| **Alta** | **Proceso de cierre de conversación** | Exigir confirmación explícita ("¿Quedó resuelto tu problema?") antes de cerrar por inactividad — ataca el 50% de los casos negativos leídos (12 de 24) |
| **Crítica** | **Pauta de escalamiento** (`[884123]`, ya identificada en la auditoría de pautas) | El caso 215474776790991 confirma con evidencia nueva el mismo defecto ya documentado: FIN no reconoce correctamente una solicitud explícita de agente humano |
| **Alta** | **Pauta de detección de loop** (Pauta Nueva 6 / `[628310]`, ya propuesta) | Confirma con 2 casos nuevos el patrón de repetición de respuesta sin escalar, ya identificado en la auditoría de pautas de junio |
| **Media** | **Atributo de seguimiento post-cierre** | No existe hoy un atributo que distinga "cierre con confirmación" de "cierre por silencio" de forma visible para reporting — crear `tipo_cierre` (confirmado/asumido/con reapertura) facilitaría medir esto mensualmente sin auditoría manual |
| **Media** | **Artículos de Base de Conocimiento** | No se identificó una brecha de contenido en esta muestra (100% de los casos con FIN tenían artículo citado) — **no es la palanca prioritaria para CSAT**, a diferencia de lo que sugería la intuición inicial |
| **Baja-Media** | **Automatización de seguimiento** | Un mensaje automático de verificación a los N minutos de inactividad (antes de cerrar) reduciría los cierres silenciosos sin requerir rediseño completo del flujo |
| **Media** | **Corrección de flujo de botones (no-FIN)** | El bug del bot de menú que auto-marca "✅ Resuelto" sin verificación (caso 215474788022886) es una falla de configuración puntual, de bajo esfuerzo para corregir |

**Priorización por impacto:** la confirmación explícita de cierre es, con evidencia real, la oportunidad de mayor impacto — supera en frecuencia a cualquier otra causa individual y es de esfuerzo medio-bajo (cambio de flujo conversacional, no requiere nueva integración ni contenido nuevo).

---

## 6. RESOLUCIÓN CONFIRMADA VS. RESOLUCIÓN ASUMIDA

*Base: conversaciones donde el AI Agent (FIN) participó — único subconjunto donde este dato existe en Intercom (`ai_agent.resolution_state`).*

| Indicador | General Loggro (base 3,146) | Restobar (base 1,720) |
|---|---|---|
| Resolución confirmada (`confirmed_resolution`) | 334 (**10.62%**) | 187 (**10.87%**) |
| Resolución asumida (`assumed_resolution`) | 1,378 (**43.80%**) | 849 (**49.36%**) |
| Escalado a humano (`escalated`) | 1,374 (43.68%) | 674 (39.19%) |
| Sin estado registrado (`null`) | 55 (1.75%) | 7 (0.41%) |
| Feedback negativo explícito (`negative_feedback`) | 5 (0.16%) | 3 (0.17%) |

**Hallazgo central:** la resolución asumida es, con diferencia, el desenlace más común de las conversaciones donde FIN participa — casi 1 de cada 2 en Restobar (49.36%) — muy por encima de la resolución explícitamente confirmada (10.87%).

**Causas más frecuentes de resolución asumida (sobre la muestra leída en la Fase 3, 3 de 849 casos reales, patrón corroborado también en los casos de la Sección 4 con `ai_agent_participated=true`):**
1. El cliente recibió una respuesta completa y aparentemente satisfactoria, pero simplemente dejó de responder sin mensaje de cierre — no hay señal de insatisfacción, es cierre neutro por silencio (2 de 3 casos leídos, patrón dominante).
2. FIN repite la misma instrucción tras un "no me funcionó" del cliente y no escala; el cliente deja de responder sin que quede claro si el problema se resolvió (1 de 3 casos leídos).

**Por qué FIN cierra sin confirmar:** en ninguno de los casos leídos el flujo de FIN incluye una pregunta explícita de verificación ("¿esto resolvió tu problema?") antes de marcar la conversación como resuelta — el cierre ocurre automáticamente quando el usuario queda inactivo (`user_became_idle`), no por una confirmación activa.

**Riesgos para la experiencia del cliente:** la resolución asumida no es automáticamente un fallo (en la mayoría de los casos muestreados el problema sí estaba resuelto), pero **no hay forma de distinguir, sin leer la conversación, un cierre silencioso exitoso de uno donde el cliente se rindió insatisfecho** — y esto correlaciona con una tasa de reapertura más alta en Restobar (3.19%) que el promedio general (2.57%).

---

## 7. PLAN PARA AUMENTAR LA RESOLUCIÓN CONFIRMADA

| # | Propuesta | Objetivo | Justificación | Impacto esperado | Prioridad | Esfuerzo |
|---|---|---|---|---|---|---|
| 1 | Pregunta de confirmación obligatoria antes de cerrar | Que FIN pregunte explícitamente "¿Quedó resuelto tu problema?" antes de marcar cualquier conversación como resuelta | 43.80%/49.36% de las conversaciones hoy se cierran sin esta verificación | Muy Alto | **Alta** | Medio |
| 2 | Corregir interpretación de solicitud de agente humano (vincula con Pauta `884123`) | Garantizar que una solicitud explícita de humano nunca se registre como `confirmed_resolution` | Caso documentado 215474776790991 — hallazgo más grave de la auditoría | Muy Alto | **Crítica** | Bajo (la pauta corregida ya está redactada en la auditoría de pautas) |
| 3 | Mensaje de seguimiento antes de cerrar por inactividad | Enviar un check-in automático a los N minutos de silencio en vez de cerrar directamente | 50% de los casos negativos leídos (12/24) son cierres por inactividad a mitad de resolución | Alto | **Alta** | Medio |
| 4 | Investigar causa raíz de la semana 4 en Restobar | Determinar por qué la semana del 22–28 de junio tuvo el CSAT más bajo del mes y el mayor volumen de negativas | Hallazgo cuantitativo directo de la Sección 3 | Medio-Alto | **Alta** | Bajo (ya hay datos, falta análisis dirigido) |
| 5 | Reforzar pauta de detección de loop (Pauta Nueva 6 / `628310`) | Escalar automáticamente ante repetición de la misma instrucción | 2 casos nuevos confirman el patrón ya documentado en la auditoría de pautas | Alto | **Alta** | Bajo (ya redactada) |
| 6 | Crear atributo `tipo_cierre` (confirmado/asumido/con reapertura) | Medir mensualmente esta métrica sin auditoría manual | Hoy requiere lectura manual de `ai_agent.resolution_state` conversación por conversación | Medio | Media | Medio |
| 7 | Corregir workflow de botones que auto-marca "✅ Resuelto" | Eliminar el auto-marcado sin verificación real del usuario | Caso 215474788022886, bug de configuración puntual | Medio | Media | Bajo |
| 8 | Mejorar tasa de respuesta de la encuesta CSAT | Simplificar el mecanismo de calificación para subir del 25% actual | Con solo 1 de cada 4 encuestas respondidas, la representatividad del CSAT medido es limitada | Medio (confiabilidad de la métrica) | Media | Medio |

---

## 8. KPIs RECOMENDADOS PARA SEGUIMIENTO MENSUAL

| KPI | Definición | Valor de junio (línea base real) |
|---|---|---|
| CSAT General | Positivas ÷ respuestas recibidas | 86.18% |
| CSAT Restobar | Positivas ÷ respuestas recibidas (solo Restobar) | 87.33% |
| Tasa de respuesta a encuesta | Respuestas recibidas ÷ encuestas enviadas | 25.54% general / 25.04% Restobar |
| % Resolución confirmada | `confirmed_resolution` ÷ conversaciones con FIN | 10.62% general / 10.87% Restobar |
| % Resolución asumida | `assumed_resolution` ÷ conversaciones con FIN | 43.80% general / 49.36% Restobar |
| % Escalamiento | `escalated` ÷ conversaciones con FIN | 43.68% general / 39.19% Restobar |
| % Reaperturas | Conversaciones con `count_reopens>0` ÷ total | 2.57% general / 3.19% Restobar |
| CSAT negativo por causa (cualitativo) | Clasificación mensual de causas de rating 1–2, como en Sección 4 | Línea base: cierre sin confirmar (50%), problema técnico no resuelto (25%) |
| Tiempo a primera respuesta / tiempo de resolución | Ya trackeados en los dashboards de agentes (Angie/Kevin) — extender a nivel Restobar general | **No disponible a nivel Restobar general en este informe** — requeriría una recolección adicional con el mismo método |
| Consultas repetitivas | % de conversaciones con instrucción/artículo repetido sin escalar | **No disponible como campo automático** — requiere muestreo cualitativo mensual como en Sección 4 |

---

## 9. CONCLUSIÓN EJECUTIVA

El servicio de FIN durante junio se ubica en un nivel de satisfacción saludable (86.18% general, 87.33% en Restobar), y la evidencia descarta la Base de Conocimiento como causa principal de insatisfacción — el contenido existía en el 100% de los casos negativos revisados. La causa raíz real y accionable es de **proceso, no de contenido**: casi 1 de cada 2 conversaciones de Restobar donde FIN participa se cierran por inactividad sin confirmar explícitamente si el problema quedó resuelto, y esto se correlaciona con una tasa de reapertura superior al promedio y con el hallazgo más grave de esta auditoría — un caso donde una solicitud explícita de agente humano fue mal interpretada como conversación resuelta. Las acciones prioritarias son de bajo a medio esfuerzo y ya están en gran parte diseñadas: exigir confirmación explícita antes de cerrar, corregir la interpretación de solicitudes de escalamiento (ya redactado en la auditoría de pautas de junio), y dar seguimiento dirigido a la semana del 22–28 de junio, la más débil del mes en Restobar. Implementar estas correcciones no requiere nuevo contenido ni nueva tecnología — requiere cerrar la brecha entre "el cliente dejó de responder" y "el cliente confirmó que su problema se resolvió", lo cual debería traducirse en un CSAT más alto, menos reaperturas y una medición mensual más confiable del desempeño real del servicio.

---

## ANEXO — Fuentes reales utilizadas

| Fuente | Uso |
|---|---|
| `mcp__Intercom__search_conversations` (117 páginas, `created_at` 1 jun–1 jul 2026) | Base exhaustiva de 14,649 conversaciones para Secciones 2, 3 y 6 |
| `mcp__Intercom__get_conversation` (24 casos Restobar negativos + 3 casos de resolución asumida) | Análisis cualitativo de la Sección 4 y parte de la Sección 6 |
| Auditoría de pautas de FIN (junio 2026) | Correlación de hallazgos nuevos con pautas `[884123]` y `[628310]` ya documentadas |
| Dashboards individuales de Angie Casallas y Kevin Arrieta (junio 2026) | Referencia de alcance distinto (CSAT por agente humano post-escalamiento vs. CSAT general de producto) |

*Todas las cifras de este informe son trazables a la recolección real descrita arriba. Las secciones basadas en muestra (Sección 4 y parte de la 6) lo declaran explícitamente junto con el total real y el tamaño de la muestra.*
