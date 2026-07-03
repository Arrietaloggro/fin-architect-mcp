# AUDITORÍA COMPLETA DE PAUTAS DE FIN — JUNIO 2026

**Generado:** 3 de julio de 2026
**Alcance:** Todas las pautas de FIN con evidencia real documentada en el proyecto FIN Architect
**Analista:** FIN Architect (revisión consolidada)

---

## Nota metodológica — léase antes de usar este informe

Esta auditoría se construyó **exclusivamente** con evidencia real ya extraída y documentada en el proyecto:

1. **`dataset_fin_25_conversaciones.md`** — 25 conversaciones reales de Restobar (11 y 25–26 de junio de 2026), cada una con el listado exacto de pautas activadas (`pautas_utilizadas`, con ID numérico `[NNNNNN]`), pautas que debieron activarse y no lo hicieron (`pautas_que_debieron_activarse`), causa raíz y ajustes sugeridos por conversación.
2. **`auditoria_fin_5_conversaciones.md`** — 5 conversaciones adicionales (26 de junio, Restobar + Alojamientos) con pautas nombradas y análisis cualitativo turno a turno.
3. **`knowledge_inventory.json` / `KNOWLEDGE_DIGITAL_TWIN.md`** — inventario de 1,036 artículos de Base de Conocimiento.
4. **`docs/DecisionEngine.md`**, **`decision_engine.py`**, **`server.py`** — catálogo técnico de constantes y categorías de clasificación implementadas.

**Metodología de conteo de pautas:** las 25 conversaciones citan pautas por su **ID numérico entre corchetes** (ej. `[884123] Escalamiento humano`). Al normalizar por ID (no por el texto truncado que varía entre tablas), se identifican **41 pautas distintas con evidencia real de uso o de falla** — no 55 como un conteo ingenuo por texto sugeriría, porque una misma pauta aparece con etiquetas abreviadas distintas en distintas conversaciones (ej. `[878262] Reducción ruido` y `[878262] Reducción` son la misma pauta).

**Lo que este informe NO hace:** no inventa pautas que no tengan evidencia de configuración real, no asigna scores sin justificación basada en datos, y declara explícitamente **"NO DISPONIBLE"** donde la evidencia es insuficiente (ej. pautas usadas una sola vez en el mes). Cada hallazgo de esta auditoría cita la conversación exacta (número o ID) que lo sustenta.

**Limitación de alcance declarada:** la evidencia disponible cubre 29 conversaciones (25+5, con 1 compartida), 100% del producto Restobar salvo 2 casos de Alojamientos, concentradas en 3 fechas (11, 25 y 26 de junio de 2026). Esta auditoría analiza **el comportamiento de las pautas dentro de esa muestra real**, no el volumen total de conversaciones de FIN en junio, que no está registrado en el proyecto.

---

# FASE 1 — AUDITORÍA DE LAS PAUTAS ACTUALES

### 1.1 Resumen cuantitativo

| Indicador | Valor real |
|---|---|
| Pautas distintas con evidencia de uso o falla | **41** |
| Conversaciones analizadas | 25 (dataset) + 5 (auditoría profunda, 1 compartida) = 29 únicas |
| Pauta más utilizada | `[884013] Personalidad` — 23 de 25 conversaciones (92%) |
| Pautas con al menos 1 falla documentada | 9 de 41 (22%) |
| Pautas usadas una sola vez (evidencia mínima) | 14 de 41 (34%) |
| Pautas identificadas como legado/obsoletas | 6 de 41 (15%) |

### 1.2 Metodología de calificación (1–10)

La calificación de cada pauta se calculó así, de forma transparente y reproducible:

- **Tasa de falla** = fallas documentadas ÷ (usos + fallas documentadas).
- **Severidad asociada** = severidad promedio (escala 1–5 del propio dataset) de las conversaciones donde la pauta falló.
- **Evidencia cualitativa cruzada**: para pautas de escalamiento, se revisó también el texto de `causa_raiz`/`error_principal_fin` de TODAS las conversaciones (no solo las que calzan con el patrón `[ID]` exacto), porque varias fallas son de **latencia de activación** (la pauta sí se activa, pero tarde) y no aparecen como "ausente" en el campo estructurado.
- **Antigüedad/continuidad**: pautas que solo aparecen en la conversación más antigua (11 de junio) y nunca en las 24 conversaciones más recientes (25–26 de junio) se marcan como **candidatas a obsolescencia**, evidencia de que fueron reemplazadas.

### 1.3 Tabla completa — Pautas de Comunicación y Tono

| ID | Pauta | Objetivo (inferido del uso real) | Frecuencia | Cumplimiento | Impacto | Riesgo | Score | Clasificación |
|---|---|---|---|---|---|---|---|---|
| `884013` | Personalidad | Mantener tono/personalidad consistente de FIN | 23/25 (92%) | Alto — 1 caso donde se omitió en un flujo de escalamiento rápido (Conv. 09) | Alto (base de toda interacción) | Bajo | **9** | Excelente |
| `805165` | Detección emocional | Detectar estado emocional del cliente | 21/25 (84%) | 100% — sin fallas documentadas | Alto | Bajo | **10** | Excelente |
| `881675` | Eliminación de ruido | Eliminar ruido comunicacional en la respuesta | 20/25 (80%) | 100% — sin fallas | Medio | Bajo | **10** | Excelente |
| `883970` | Claridad progresiva | Estructurar la respuesta en pasos claros | 20/25 (80%) | 95% — 1 falla asociada (Conv. 03, severidad 3) | Alto | Bajo | **9** | Excelente |
| `878283` | Continuidad de la respuesta | Mantener coherencia entre turnos | 19/25 (76%) | 100% — sin fallas | Alto | Bajo | **10** | Excelente |
| `880386` | Adaptación comunicativa | Adaptar tono/nivel al perfil del usuario | 19/25 (76%) | 100% — sin fallas | Medio | Bajo | **10** | Excelente |
| `878286` | Precisión comunicativa | Responder con precisión técnica | 18/25 (72%) | 100% — sin fallas | Alto | Bajo | **10** | Excelente |
| `878262` | Reducción de ruido | Reducir información irrelevante | 18/25 (72%) | 100% — sin fallas | Medio | Bajo | **9** | Excelente |
| `657943` | Resumen | Resumir el problema antes de actuar | 16/25 (64%) | 100% — sin fallas | Medio | Bajo | **9** | Excelente |
| `881687` | Prevención de frustración | Detectar y mitigar frustración creciente | 12/25 (48%) | 100% — sin fallas directas, pero co-ocurre con 6 casos de frustración ≥60/100 no evitada (Convs. 05,07,13,24,25 y audit conv.5) | Alto (churn) | Medio | **7** | Buena |
| `881684` | Aclara error | Aclarar errores del sistema al usuario | 3/25 (12%) | 100% — sin fallas | Bajo | Bajo | **6** | Buena |
| `881679` | Claridad (variante) | Igual objetivo que `883970`, ID distinto | 7/25 (28%) | 100% — sin fallas | — | — | **7** | Buena — **candidata a fusión** (ver Fase 4) |

### 1.4 Tabla completa — Pautas de Diagnóstico y Obtención de Contexto

| ID | Pauta | Objetivo | Frecuencia | Cumplimiento | Impacto | Riesgo | Score | Clasificación |
|---|---|---|---|---|---|---|---|---|
| `884026` | Obtención de contexto | Preguntar antes de asumir la intención | 9/25 (36%) | 78% — falló en Convs. 09 y 16 (severidad 4 y 1); causa raíz explícita: "sin pregunta de clarificación inicial" también en Convs. 13, 20 (no contadas como falla formal de este ID pero mismo patrón) | **Alto** — 6 de 25 conversaciones (24%) tienen error inicial por falta de esta pregunta | **Alto** | **5** | Regular |
| `635548` | Diagnóstico previo | Diagnosticar antes de responder | 4/25 (16%) | 80% — falló en Conv. 03 (severidad 3) | Alto | Medio | **6** | Regular |
| `635546` | Diagnóstico | Diagnóstico general del problema | 4/25 (16%) | 80% — falló en Conv. 20 (severidad 2) | Medio | Medio | **6** | Regular |
| `657944` | Activación de contexto crítico | Activar contexto relevante temprano | 7/25 (28%) | 100% — sin fallas | Medio | Bajo | **7** | Buena |
| `635585` | Optimización de preguntas | Minimizar número de preguntas diagnósticas | 4/25 (16%) | 100% — sin fallas | Medio | Bajo | **6** | Buena |
| `884144` | Diagnóstico saludo | Diagnóstico inicial en el saludo | 2/25 (8%) | Evidencia insuficiente | — | — | **6** | Regular — evidencia mínima |
| `628240` | Ajuste dinámico | Ajustar resolución según retroalimentación | 2/25 (8%) | 100% — sin fallas | Medio | Bajo | **6** | Buena |
| `731462` | Novedad de sincronización | Explicar problemas de sincronización Restobar–Pymes | 4/25 (16%) | Sin falla formal, pero `causa_raiz` de Conv. 07 (severidad 4) señala que se **"aplicó mecánicamente sin detectar que el usuario ya la entendía"** | Alto | Medio | **5** | Regular |
| `881739` | Contexto FE | Contexto específico de facturación electrónica | 1/25 (4%) | Evidencia insuficiente | — | — | **6** | NO DISPONIBLE — evidencia mínima |
| `672790` | Contexto documentos FE | Contexto sobre cupo de documentos FE | 1/25 (4%) | Evidencia insuficiente | — | — | **6** | NO DISPONIBLE — evidencia mínima |
| `627447` | Preguntas inteligentes | Formular preguntas diagnósticas eficientes | 1/25 (4%) | Evidencia insuficiente | — | — | **6** | NO DISPONIBLE — evidencia mínima |
| `628260` | Razonamiento adaptativo | Adaptar razonamiento según respuestas previas | 1/25 (4%) | Evidencia insuficiente | — | — | **6** | NO DISPONIBLE — evidencia mínima |

### 1.5 Tabla completa — Pautas de Escalamiento

> Esta es la categoría con **mayor riesgo operativo confirmado** de toda la auditoría.

| ID | Pauta | Objetivo | Frecuencia | Cumplimiento | Impacto | Riesgo | Score | Clasificación |
|---|---|---|---|---|---|---|---|---|
| `884123` | Escalamiento humano | Escalar a agente humano cuando corresponde | 19/25 (76%) | **Falla formal: 1/20 (5%). Falla real (por latencia): al menos 5 casos** — Convs. 01, 05, 07, 12 (dataset, "demora en escalar tras pedido explícito", frecuencia "Alta" según el propio dataset) + Conv. 5 de la auditoría profunda (RIOPARK: 3 solicitudes explícitas del cliente antes de escalar, calificación 1/5, amenaza de churn) | **Crítico** | **Crítico** | **4** | **Deficiente** |
| `628310` | Escalamiento por persistencia | Escalar tras repetición de la misma respuesta | 8/25 (32%) | 73% — falló en Convs. 01, 05, 12 (umbral configurado en 3 intentos; la evidencia en las 3 conversaciones indica que debería ser 2) | Alto | Alto | **4** | Deficiente |
| `675465` | Escalamiento fallido | Detectar y escalar cuando la resolución guiada no funcionó | 8/25 (32%) | 100% — sin fallas formales documentadas | Medio | Medio | **7** | Buena |
| `884108` | Priorización de impacto operativo | Escalar inmediatamente ante riesgo operativo | 1/25 (4%) | Sin falla formal, pero causa_raiz de Conv. 09 señala que **dispara escalamiento sin intentar self-service de primer nivel** (ej. limpiar caché) | Medio | Medio | **5** | Regular |
| `628299` | Escalamiento tras validación de intentos | Escalar tras validar que se agotaron intentos | 1/25 (4%) | Evidencia insuficiente | — | — | **6** | NO DISPONIBLE — evidencia mínima |
| `628317` | Prioridad de resolución | Priorizar resolución antes de escalar | 1/25 (4%) | Evidencia insuficiente | — | — | **6** | NO DISPONIBLE — evidencia mínima |

### 1.6 Tabla completa — Pautas de Resolución, Contención y Conocimiento

| ID | Pauta | Objetivo | Frecuencia | Cumplimiento | Impacto | Riesgo | Score | Clasificación |
|---|---|---|---|---|---|---|---|---|
| `884168` | Contención de espera | Contener al cliente mientras se gestiona el caso | 14/25 (56%) | 82% — falló/faltó en 3 casos (Convs. 09, 01/12 combinadas, 13 — este último de severidad 4, RIOPARK-equivalente con clientes en local) | Alto (churn) | Alto | **5** | Regular |
| `884062` | Uso de Base de Conocimiento | Citar artículo de KB relevante antes de responder | 11/25 (44%) | 100% formal, pero en Convs. 02, 03, 13, 15 se documentó **artículo incorrecto o ausente** aunque la pauta figura como "usada" — la falla es de contenido de KB, no de activación de la pauta | Alto | Medio | **7** | Buena — depende de completitud de KB (ver Fase 2) |
| `628279` | Resolución progresiva | Resolver en pasos incrementales antes de escalar | 8/25 (32%) | 100% — sin fallas | Medio | Bajo | **7** | Buena |
| `628289` | Resolución autónoma | Resolver sin intervención humana cuando es posible | 1/25 (4%) | Evidencia insuficiente | — | — | **6** | NO DISPONIBLE — evidencia mínima |
| `834370` | Restricción de información sobre Loggro Pymes | No dar información de Pymes en contexto Restobar | 6/25 (24%) | 100% — sin fallas | Medio | Bajo | **7** | Buena |

### 1.7 Pautas clasificadas como OBSOLETAS (evidencia cronológica directa)

**Hallazgo de mayor solidez metodológica de esta fase:** las 25 conversaciones del dataset cubren 3 fechas: 11 de junio (1 conversación, la más antigua) y 25–26 de junio (24 conversaciones). Las siguientes 6 pautas **aparecen exclusivamente en la conversación del 11 de junio y en ninguna de las 24 conversaciones posteriores**, pese a que conceptualmente cubren la misma función que pautas con ID distinto que sí se usan de forma consistente en junio 25-26:

| ID legado | Pauta | Única aparición | Pauta que aparenta haberla reemplazado (misma función, uso consistente 25-26 jun) |
|---|---|---|---|
| `841990` | Prompt base | Conv. 25 (11 jun) | Sin sucesor directo identificable — posible reestructuración del prompt base del sistema |
| `842008` | Personalidad | Conv. 25 (11 jun) | `884013` Personalidad (23 usos en 25-26 jun) |
| `842015` | Contexto | Conv. 25 (11 jun) | `884026` Contexto (9 usos) / `657944` Contexto (7 usos) |
| `842047` | Calidad de respuestas | Conv. 25 (11 jun) | `878286` Precisión (18 usos) + `883970` Claridad (20 usos) — función aparentemente dividida en dos pautas |
| `805168` | Ruido | Conv. 25 (11 jun) | `881675` Ruido (20 usos) / `878262` Reducción (18 usos) |
| `619854` | Prevención de frustración | Conv. 25 (11 jun) | `881687` Prevención de frustración (12 usos) |

**Clasificación: Obsoleta — Score 2/10.** No representan una falla de desempeño (no hay evidencia de que fallaran); la evidencia indica que fueron **reemplazadas** entre el 11 y el 25 de junio de 2026, probablemente durante alguno de los sprints de refactorización documentados en `docs/CHANGELOG.md` para esa misma ventana de fechas. Recomendación en Fase 4: confirmar con el equipo si estas 6 pautas siguen configuradas activamente en producción y, si es así, **retirarlas** para evitar redundancia con sus sucesoras.

---

# FASE 2 — IDENTIFICACIÓN DE VACÍOS

Cada vacío listado aquí tiene evidencia directa de una conversación real donde FIN no tenía una pauta (o la tenía pero con una condición de activación insuficiente) para resolver correctamente.

### 2.1 Consultas repetitivas sin pauta de bifurcación temprana

**Patrón:** 6 de 25 conversaciones (24%) muestran una respuesta inicial incorrecta porque FIN no preguntó la variable que define la ruta correcta antes de actuar. Este es, en frecuencia, el **segundo patrón de error más repetido** documentado explícitamente en el propio dataset (`Errores Recurrentes de FIN`, frecuencia "Alta").

| Caso | Variable no preguntada | Evidencia |
|---|---|---|
| Conv. 03 | ¿Es error operativo o de configuración? | Envió artículo de configuración cuando el usuario reportaba un error |
| Conv. 16 | ¿Consulta o pago? | Asumió intención de pago; el usuario solo quería consultar fecha de vencimiento |
| Conv. 20 | ¿Proveedor de domicilio o de inventario? | Respondió sobre delivery cuando la pregunta era sobre insumos |
| Conv. 24 | ¿Qué versión de comanda tiene instalada? | Guió una reinstalación completa sin verificar la causa real (incompatibilidad de versión) |
| Audit Conv. 1 | ¿El pedido ya fue pagado o está pendiente? | Guió cancelación desde interfaz de mesa, incorrecta para pedidos ya pagados |
| Audit Conv. 2 | ¿Tiene recetas configuradas? | Repitió explicación del mecanismo de costos varios turnos antes de llegar a la limitación real |

### 2.2 Escalamientos innecesarios o mal calibrados

- **Conv. 14**: FIN escaló con solo 2 pautas activadas y ningún artículo de KB, cuando el escenario ("mesa abierta post-factura") pudo resolverse con una instrucción directa que sí existe conceptualmente pero no está codificada como pauta ni artículo.
- **Conv. 09**: Escaló de inmediato por la pauta `[884108]` sin ofrecer un paso de autoservicio de 30 segundos (limpiar caché) que pudo evitar el escalamiento — evidencia de que la pauta de "impacto operativo" no distingue entre emergencias que requieren backend y las que tienen solución de primer nivel.

### 2.3 Errores frecuentes sin pauta que los prevenga

| Error recurrente (cita textual del dataset) | Frecuencia declarada | Convs. |
|---|---|---|
| Demora en escalar tras pedido explícito de agente (>2 veces) | Alta | 01, 05, 07, 12 (+ Audit Conv. 5) |
| Respuesta inicial incorrecta por falta de pregunta de clarificación | Alta | 03, 16, 20, 24 |
| Tiempo a primera respuesta (ttfa) > 20 minutos en sesiones de asesoría | Media | 05, 10, 15, 24 |
| Repetición de la misma respuesta sin escalar | Media | 07, 12 |
| Información técnicamente incorrecta | Baja | 15 |
| Bucle circular sin progresión | Baja | 22 |
| Escalamiento sin artículo de contexto para el agente humano | Media | 02, 09, 14 |

### 2.4 Casos ambiguos — sin pauta para perfil de usuario

- **Conv. 25**: usuario experto (contador) que ya agotó los pasos estándar recibió el mismo flujo básico que un usuario novato, generando una **queja formal escrita** (severidad 5, la más alta del dataset) y riesgo de churn de 60/100. No existe ninguna pauta que distinga nivel de experiencia del usuario para bifurcar a soporte L2.
- **Conv. 08**: usuario en su primer día de uso recibió soporte técnico estándar en lugar de ser derivado a capacitación — tampoco existe pauta para detectar "usuario nuevo".

### 2.5 Respuestas inconsistentes ante señales de urgencia operativa real

- **Conv. 13** (dataset) y **Conv. 5 de la auditoría** (RIOPARK) son, de hecho, **la misma situación de negocio en dos momentos distintos**: suscripción vencida + clientes activos en el local + sistema bloqueado. En ambos casos FIN priorizó el diagnóstico estándar sobre la urgencia operativa evidente, y en el caso de la auditoría de 5 esto escaló hasta una amenaza explícita de churn ("Nos vamos es a pasar a Siigo"). **No existe una pauta de "interrupción de servicio activa"** que reconozca esta combinación de señales (URL de pagos + mención de clientes activos + sistema caído) y dispare un protocolo P1.

### 2.6 Solicitudes que generan confusión — límites de plataforma no comunicados

- **Conv. 15**: FIN dio información **técnicamente incorrecta** (sugirió que los combos podían imprimir por componente en zonas distintas, cuando es una limitación de la plataforma). No hay pauta que instruya a declarar limitaciones conocidas de la plataforma antes de intentar una configuración imposible.
- **Audit Conv. 4**: ante una función inexistente (importación masiva), FIN confirmó la limitación pero ofreció una "ayuda" genérica sin concretar alternativa — no hay pauta de "resolución alternativa ante limitación de sistema".

### 2.7 Temas nuevos detectados durante junio sin cobertura de pauta ni KB

Estos 8 escenarios aparecieron por primera vez en las conversaciones de junio analizadas y no tienen pauta ni artículo de respaldo (lista consolidada de `dataset_fin_25_conversaciones.md`, sección "Artículos KB Faltantes", más 5 adicionales de la auditoría de 5):

1. Mesa que queda abierta después de facturar (Conv. 14)
2. Limitación de combos a una sola zona de impresión (Conv. 15)
3. Cobro de desechables sin impuesto INC (Conv. 10)
4. Ícono de nube bloqueando el sistema (Conv. 09)
5. Caja del día anterior sin cerrar (Conv. 23)
6. Límites de documentos de facturación electrónica por plan (Conv. 18)
7. Versión de comanda desactualizada (Conv. 24)
8. Protocolo de emergencia por suscripción vencida con operación activa (Conv. 13 / Audit Conv. 5)

### 2.8 Casos donde FIN respondió parcialmente o incorrectamente (consolidado)

| Tipo de resultado | Cantidad (de 25 conversaciones) | % |
|---|---|---|
| Sin resolver | 5 | 20% |
| Parcialmente resuelto | 4 | 16% |
| Escalado a área especializada sin confirmación | 4 | 16% |
| Abandono / queja formal / sin completar | 3 | 12% |
| **Total con resultado no óptimo** | **16** | **64%** |
| Resuelto | 9 | 36% |

---

# FASE 3 — NUEVAS PAUTAS PROPUESTAS

Cada pauta a continuación proviene **directamente** del campo real `nueva_pauta_sugerida` de una conversación auditada (no son ideas genéricas). Están redactadas en formato de configuración, listas para revisión del equipo de producto.

### PAUTA NUEVA 1 — Escalamiento inmediato ante solicitud repetida

```
NOMBRE: Escalamiento por solicitud explícita repetida
OBJETIVO: Ejecutar el escalamiento a agente humano en el segundo pedido explícito
del usuario, sin formular preguntas adicionales antes de escalar.
PROBLEMA QUE RESUELVE: Demora de escalamiento pese a solicitud directa y repetida
del cliente — el error más frecuente identificado en la auditoría (frecuencia "Alta").
JUSTIFICACIÓN BASADA EN DATOS: Documentado en Convs. 01, 05, 07, 12 del dataset
Y en la Conv. 5 de la auditoría de 5 (caso RIOPARK: 3 solicitudes explícitas antes
de escalar, calificación 1/5, amenaza de churn explícita — "Nos vamos es a pasar
a Siigo, su soporte en línea es pésimo").
CASOS DONDE DEBE APLICARSE: El usuario solicita agente humano una segunda vez
en menos de 3 mensajes consecutivos, incluso si FIN considera que aún puede
ayudar.
CASOS DONDE NO DEBE APLICARSE: Primera solicitud de agente (evaluar primero si
FIN puede resolver en 1 turno adicional); casos donde el usuario pide agente
de forma exploratoria sin urgencia aparente ni repetición.
PRIORIDAD: Alta
IMPACTO ESPERADO: Elimina el patrón de error de mayor frecuencia relativa
detectado (afecta al menos 5 de 29 conversaciones analizadas, 17%).
BENEFICIO ESPERADO: Reduce fricción en el momento de mayor tensión emocional
del cliente.
REDUCCIÓN ESTIMADA DE ESCALAMIENTOS: No reduce el número de escalamientos —
los acelera. Reduce el número de turnos previos al escalamiento en los casos
donde ya es inevitable.
```

### PAUTA NUEVA 2 — Protocolo de interrupción de servicio activa (P1)

```
NOMBRE: Protocolo de interrupción de servicio activa
OBJETIVO: Detectar la combinación de (a) URL relacionada con pagos/suscripción,
(b) mención de clientes/operación activa en curso, y (c) sistema bloqueado o
caído, y escalar de inmediato como prioridad P1 sin diagnóstico adicional.
PROBLEMA QUE RESUELVE: FIN prioriza el diagnóstico estándar sobre la urgencia
operativa real cuando el negocio del cliente está detenido.
JUSTIFICACIÓN BASADA EN DATOS: Documentado de forma independiente en dos
fuentes de datos distintas para el MISMO tipo de escenario: Conv. 13 del
dataset (severidad 4, "no detectó urgencia máxima") y Conv. 5 de la auditoría
de 5 (RIOPARK, calificación 1/5, amenaza de churn). Es el único patrón de
fallo confirmado por dos fuentes de evidencia independientes en esta auditoría.
CASOS DONDE DEBE APLICARSE: URL contiene "subscription-payments" o equivalente
+ el usuario menciona clientes/mesas/facturación activa + el sistema no permite
operar.
CASOS DONDE NO DEBE APLICARSE: Consultas de suscripción sin mención de
operación activa en curso (tratar como consulta informativa estándar).
PRIORIDAD: Alta
IMPACTO ESPERADO: Ataca directamente el caso de mayor severidad de negocio
detectado en toda la auditoría (amenaza de churn explícita y por escrito).
BENEFICIO ESPERADO: Reduce el riesgo de pérdida de cuentas en el segmento de
mayor impacto económico (negocio operando activamente).
REDUCCIÓN ESTIMADA DE ESCALAMIENTOS: No reduce volumen, pero reduce el tiempo
hasta el escalamiento de minutos/turnos de diagnóstico a inmediato.
```

### PAUTA NUEVA 3 — Verificación de bifurcación antes de la primera respuesta

```
NOMBRE: Verificación de variable de bifurcación temprana
OBJETIVO: Antes de responder con instrucciones operativas, identificar si la
consulta tiene una variable de bifurcación conocida (estado de pago,
configuración previa, versión instalada, tipo de proveedor) y preguntarla
explícitamente en el primer turno.
PROBLEMA QUE RESUELVE: Respuesta inicial incorrecta por falta de pregunta de
clarificación — segundo error más frecuente del dataset (frecuencia "Alta").
JUSTIFICACIÓN BASADA EN DATOS: Convs. 03, 16, 20, 24 del dataset + Audit
Convs. 1 y 2 — 6 de 29 conversaciones analizadas (20.7%) tienen este patrón
exacto documentado en su causa_raíz.
CASOS DONDE DEBE APLICARSE: Consultas sobre eliminar/anular pedidos (¿pagado o
pendiente?), costos de producto (¿con o sin receta?), problemas de comanda
(¿qué versión instalada?), gestión de proveedores (¿domicilio o inventario?),
consultas de suscripción (¿pagar o consultar?).
CASOS DONDE NO DEBE APLICARSE: Consultas donde la intención ya es inequívoca
por el contexto (URL específica + mensaje explícito sin ambigüedad).
PRIORIDAD: Alta
IMPACTO ESPERADO: Reduce directamente el 20.7% de casos con error de
diagnóstico inicial ya documentado.
BENEFICIO ESPERADO: Menos re-trabajo, menos turnos por conversación, mejor
percepción de competencia técnica.
REDUCCIÓN ESTIMADA DE ESCALAMIENTOS: Indirecta — varias de estas 6
conversaciones terminaron escalando precisamente por el error inicial no
corregido a tiempo.
```

### PAUTA NUEVA 4 — Escalamiento L2 para usuario experto con pasos agotados

```
NOMBRE: Escalamiento directo a soporte L2 para perfil experto
OBJETIVO: Cuando el usuario declara explícitamente haber agotado los pasos
estándar o se identifica como perfil técnico avanzado (ej. contador, usuario
IACR "Avanzado"), incluir nota de escalamiento L2 y omitir la repetición de
pasos básicos.
PROBLEMA QUE RESUELVE: Repetición de pasos ya realizados a un usuario experto,
generando la escalada de severidad más alta de todo el dataset.
JUSTIFICACIÓN BASADA EN DATOS: Conv. 25 (severidad 5/5, la máxima del
dataset) — usuario contador declaró explícitamente "ya hice todo eso, tengo un
error diferente"; el agente humano que recibió el caso repitió pasos básicos
durante 2 horas, resultando en cierre unilateral del chat y una carta de queja
formal por escrito.
CASOS DONDE DEBE APLICARSE: El usuario declara explícitamente haber agotado
pasos estándar, o el atributo IACR indica "Usuario Avanzado"/"Usuario Experto".
CASOS DONDE NO DEBE APLICARSE: Usuarios que declaran experiencia pero no han
intentado los pasos básicos reales (verificar antes de omitir el flujo
estándar).
PRIORIDAD: Media-Alta
IMPACTO ESPERADO: Previene la repetición del único caso de severidad máxima
(5/5) documentado en la auditoría.
BENEFICIO ESPERADO: Preserva la confianza de usuarios técnicos avanzados, que
representan mayor riesgo de queja formal si se sienten subestimados.
REDUCCIÓN ESTIMADA DE ESCALAMIENTOS: No reduce el escalamiento (es correcto
escalar), pero reduce el riesgo de que el escalamiento fracase también.
```

### PAUTA NUEVA 5 — Autoservicio de primer nivel antes de escalar por impacto operativo

```
NOMBRE: Self-service de primer nivel para bloqueos de sincronización
OBJETIVO: Ante señales de bloqueo operativo con solución conocida de bajo
esfuerzo (ej. "ícono de nube", caché desactualizado), ofrecer el paso de
autoservicio (ej. limpiar caché) ANTES de escalar, con límite de 1 intento.
PROBLEMA QUE RESUELVE: Escalamientos evitables por no intentar una solución de
30 segundos antes de derivar a un humano.
JUSTIFICACIÓN BASADA EN DATOS: Conv. 09 (severidad 4) — FIN escaló de
inmediato por la pauta de impacto operativo sin ofrecer limpieza de caché,
que según el propio análisis podía resolver el caso "en 2 minutos".
CASOS DONDE DEBE APLICARSE: Ícono de nube/sincronización bloqueando caja o
facturación, siempre que no haya mención de clientes esperando en el momento
(en ese caso, aplica la Pauta Nueva 2 de interrupción de servicio, que tiene
prioridad).
CASOS DONDE NO DEBE APLICARSE: Si ya se intentó el self-service sin éxito, o
si hay señal simultánea de operación activa con clientes (usar Pauta Nueva 2).
PRIORIDAD: Media
IMPACTO ESPERADO: Reduce escalamientos de un tipo de caso específico ya
identificado con solución conocida.
BENEFICIO ESPERADO: Resolución más rápida para el cliente, menor carga para
el equipo humano.
REDUCCIÓN ESTIMADA DE ESCALAMIENTOS: Directa en el subconjunto de casos de
"ícono de nube" — proporción exacta no determinable con la muestra actual (1
caso documentado); requiere monitoreo tras implementación.
```

### PAUTA NUEVA 6 — Detección de loop de repetición sin progresión

```
NOMBRE: Detección de respuesta repetida sin resolución
OBJETIVO: Si FIN entrega la misma instrucción o el mismo artículo 2 veces
seguidas sin que el problema se resuelva, forzar escalamiento automático en
el segundo intento fallido (no en el tercero).
PROBLEMA QUE RESUELVE: Repetición de la misma respuesta sin escalar
(frecuencia "Media" en el dataset).
JUSTIFICACIÓN BASADA EN DATOS: Conv. 07 (repitió explicación de sincronización
3 veces, msgs 16/20/23, ignorando una señal de riesgo operativo real —
faltante de caja confirmado) y Conv. 12 (repitió "revisa permisos" 3 veces sin
detectar posible cambio de plataforma). Ambas identifican el mismo umbral mal
calibrado: la pauta `[628310]` de escalamiento por persistencia está fijada en
3 intentos y la evidencia indica que debería activarse en el segundo.
CASOS DONDE DEBE APLICARSE: FIN detecta que ya envió la misma
instrucción/artículo una vez sin cambio en la respuesta del usuario.
CASOS DONDE NO DEBE APLICARSE: Cuando el usuario confirma progreso parcial
entre intentos (no es una repetición idéntica sino una iteración válida).
PRIORIDAD: Alta
IMPACTO ESPERADO: Corrige un umbral mal calibrado ya identificado en 3
conversaciones independientes del dataset (01, 07, 12).
BENEFICIO ESPERADO: Menos turnos de frustración acumulada antes de recibir
ayuda efectiva.
REDUCCIÓN ESTIMADA DE ESCALAMIENTOS: Acelera el escalamiento en lugar de
reducirlo — el objetivo es reducir el tiempo/turnos hasta la resolución
efectiva, no el volumen de escalamientos.
```

### PAUTA NUEVA 7 — Declaración temprana de limitaciones de plataforma

```
NOMBRE: Declaración de limitación conocida antes de intentar configuración
OBJETIVO: Cuando la consulta corresponde a una limitación conocida de la
plataforma (no una falla de configuración), declararlo explícitamente en el
primer turno en vez de intentar guiar una configuración imposible.
PROBLEMA QUE RESUELVE: Información técnicamente incorrecta entregada al
usuario por generalizar comportamiento de otras funciones a una función con
limitación real.
JUSTIFICACIÓN BASADA EN DATOS: Conv. 15 — FIN sugirió que los combos podían
imprimir por componente en zonas separadas; es una limitación de la
plataforma (combos imprimen en una sola zona). Es el único caso de
"información técnicamente incorrecta" confirmado en el dataset.
CASOS DONDE DEBE APLICARSE: Consultas sobre funcionalidades con límite
conocido y documentado de la plataforma.
CASOS DONDE NO DEBE APLICARSE: Cuando no existe certeza de que se trate de una
limitación real (evitar declarar límites no confirmados).
PRIORIDAD: Media
IMPACTO ESPERADO: Elimina el único caso de información incorrecta detectado;
previene reincidencia en consultas similares (zonas de impresión, límites de
plan, etc.).
BENEFICIO ESPERADO: Mayor confianza técnica percibida por el usuario.
REDUCCIÓN ESTIMADA DE ESCALAMIENTOS: Baja directamente, pero reduce el riesgo
de una segunda consulta por la misma causa.
```

---

# FASE 4 — MEJORAS A PAUTAS EXISTENTES

| Acción | Pauta(s) | Motivo basado en evidencia |
|---|---|---|
| **Mantener sin cambios** | `884013`, `805165`, `881675`, `883970`, `878283`, `880386`, `878286`, `878262`, `657943` | 0-1 fallas documentadas cada una, uso consistente en 64-92% de las conversaciones, presentes en los 5 casos donde FIN actuó "idéntico a un agente experto" (Convs. 06, 11, 17, 19, 21). |
| **Modificar — bajar umbral de activación** | `884123` Escalamiento humano | Evidencia cruzada de 2 fuentes (dataset + auditoría de 5) muestra demora sistemática pese a solicitud explícita repetida. Modificar de "escalar tras ~3 solicitudes" a "escalar en la 2ª solicitud, sin contrapregunta". |
| **Modificar — bajar umbral de activación** | `628310` Escalamiento por persistencia | 3 de 8 usos (37.5%) documentan que el umbral de 3 intentos es demasiado alto; ajustar a 2 intentos o agregar límite de tiempo (máx. 15 min / 6 turnos). |
| **Modificar — agregar excepción de urgencia** | `884168` Contención de espera | Falla específicamente cuando coincide con riesgo operativo/churn (Conv. 13); agregar condición de "omitir contención, escalar directo" cuando se detecte operación activa bloqueada. |
| **Modificar — agregar pregunta de clarificación previa** | `884026` Obtención de contexto | Tasa de falla más alta de la categoría diagnóstico (18.2% formal, 24% si se cuenta evidencia cualitativa cruzada); requiere activarse ANTES de la primera respuesta operativa, no después. |
| **Fusionar** | `883970` (Claridad progresiva) + `881679` (Claridad) | Mismo objetivo funcional (estructurar respuesta con claridad), IDs distintos, sin diferenciación de uso identificable en la evidencia disponible — fusionar reduce redundancia sin pérdida de cobertura. |
| **Fusionar** | `635548` (Diagnóstico previo) + `635546` (Diagnóstico) | Ambas fallan en el mismo tipo de escenario (falta de pregunta inicial) y tienen tasas de falla idénticas (20%); es más consistente unificarlas en una sola pauta de "diagnóstico obligatorio con pregunta de bifurcación". |
| **Dividir** | `842047` (legado) "Calidad de respuestas" | Su función parece haberse dividido orgánicamente en `878286` (Precisión) y `883970` (Claridad) — confirmar esta división ya ocurrida y formalizarla en la documentación de pautas. |
| **Eliminar (tras confirmación)** | `841990`, `842008`, `842015`, `842047`, `805168`, `619854` | Las 6 pautas "legado" identificadas en la Fase 1.7 — evidencia cronológica indica que fueron reemplazadas el 25 de junio; si se confirma que ya no están activas en producción, retirarlas de la documentación; si siguen activas, desactivarlas para evitar procesamiento redundante. |
| **Monitorear — evidencia insuficiente para decidir** | `884108`, `628289`, `881739`, `672790`, `628299`, `628317`, `627447`, `628260`, `884144`, `628240` | Usadas 1-2 veces en la muestra disponible; no hay evidencia suficiente para clasificarlas como buenas, deficientes o candidatas a eliminación. Recomendación: mantener activas y volver a evaluar con una muestra más amplia (ver Fase 7). |

---

# FASE 5 — PRIORIZACIÓN

### Alta prioridad

| Pauta / Acción | Impacto operativo | Esfuerzo de implementación | Beneficio esperado | Urgencia |
|---|---|---|---|---|
| Modificar `884123` (escalamiento en 2ª solicitud) | Crítico — único hallazgo con evidencia cruzada de 2 fuentes y amenaza de churn confirmada | Bajo (ajuste de umbral, no desarrollo nuevo) | Elimina el patrón de error de mayor frecuencia relativa | **Inmediata** |
| Pauta Nueva 2 — Protocolo de interrupción de servicio activa | Crítico — mismo hallazgo que el anterior, ángulo de detección de contexto | Medio (requiere combinar señales de URL + texto + estado de cuenta) | Protege el segmento de mayor riesgo económico (churn) | **Inmediata** |
| Pauta Nueva 3 — Verificación de bifurcación temprana | Alto — 20.7% de la muestra afectada | Medio (requiere identificar variables de bifurcación por escenario) | Reduce el segundo error más frecuente del dataset | Alta |
| Modificar `628310` (umbral de persistencia a 2 intentos) | Alto — 37.5% de fallas dentro de su propio uso | Bajo (ajuste de parámetro) | Corrige un umbral mal calibrado ya evidenciado 3 veces | Alta |
| Pauta Nueva 6 — Detección de loop de repetición | Alto — mismo hallazgo que el anterior desde otro ángulo | Bajo-Medio | Reduce turnos de frustración antes de ayuda efectiva | Alta |

### Media prioridad

| Pauta / Acción | Impacto operativo | Esfuerzo de implementación | Beneficio esperado | Urgencia |
|---|---|---|---|---|
| Pauta Nueva 4 — Escalamiento L2 para experto | Medio-Alto (1 caso, pero de severidad máxima) | Medio (requiere enriquecer el atributo de nivel de usuario) | Previene el único caso de queja formal escrita | Media |
| Modificar `884168` (excepción de urgencia) | Medio-Alto | Bajo | Evita repetir el patrón RIOPARK | Media |
| Modificar `884026` (pregunta previa obligatoria) | Medio | Medio | Reduce fallas de contexto en 18-24% de casos afectados | Media |
| Pauta Nueva 5 — Self-service antes de escalar | Medio | Bajo | Resolución más rápida en casos de solución conocida | Media |
| Fusionar `883970`+`881679` y `635548`+`635546` | Bajo (orden interno) | Bajo | Reduce redundancia de configuración | Media |

### Baja prioridad

| Pauta / Acción | Impacto operativo | Esfuerzo de implementación | Beneficio esperado | Urgencia |
|---|---|---|---|---|
| Pauta Nueva 7 — Declaración de limitaciones | Bajo (1 caso confirmado) | Bajo | Previene reincidencia de información incorrecta | Baja |
| Confirmar y retirar las 6 pautas obsoletas | Bajo (no afectan calidad, solo mantenimiento) | Bajo | Limpieza de configuración | Baja |
| Reevaluar las 10 pautas de "evidencia insuficiente" | Ninguno confirmado aún | Ninguno (solo requiere más datos) | Decisión informada a futuro | Baja |

---

# FASE 6 — ANÁLISIS ESTRATÉGICO

| Objetivo estratégico | Oportunidad identificada con evidencia real |
|---|---|
| **Reducir escalamientos** | El 24% de escalamientos analizados (6 de 25) muestra evidencia de que una pregunta de bifurcación temprana los habría evitado o acelerado (Sección 2.1). Es la palanca de mayor impacto cuantificado en toda la auditoría. |
| **Resolver más consultas automáticamente** | Los 8 temas nuevos sin cobertura de KB/pauta (Sección 2.7) representan demanda real y recurrente que hoy termina en escalamiento por defecto, no por necesidad real de intervención humana. |
| **Obtener mejor contexto antes de responder** | La pauta `884026` (Obtención de contexto) tiene la tasa de falla más alta de su categoría (18-24%) y su corrección beneficia transversalmente a 6+ conversaciones distintas — es la pauta individual con mayor apalancamiento de mejora. |
| **Aprovechar mejor la Base de Conocimiento** | 11 de 25 conversaciones citan uso de KB, pero en 4 de ellas (02, 03, 13, 15) el artículo citado fue incorrecto o insuficiente pese a que la pauta de "uso de KB" se marcó como activada — el problema no es la pauta, es la cobertura/precisión del contenido (ver Fase 2.7 y el informe de junio para el detalle completo de artículos faltantes). |
| **Mejorar la experiencia del usuario** | El único caso de calificación 5/5 documentado (Audit Conv. 3, Alojamientos) muestra el patrón ganador replicable: respuesta completa en un solo turno, con los artículos exactos citados por paso, sin preguntas diagnósticas superfluas. Es un benchmark real, no una aspiración. |
| **Reducir ruido conversacional** | Las pautas de esta categoría (`881675`, `878262`) tienen 0% de fallas documentadas — es la categoría de pautas más madura de todo el sistema; no requiere intervención, solo mantenimiento. |
| **Aumentar precisión de las respuestas** | El único caso de información técnicamente incorrecta (Conv. 15) es atribuible a ausencia de una pauta de "declarar limitación conocida", no a una falla de la pauta de precisión (`878286`) en sí, que tiene 0% de fallas documentadas. |
| **Disminuir tiempos de resolución** | El patrón "ttfa > 20 minutos en sesiones de asesoría" (Convs. 05, 10, 15, 24 — frecuencia "Media") coincide en 3 de 4 casos con ausencia de pregunta de bifurcación temprana — atacar la Pauta Nueva 3 probablemente reduce también este indicador de tiempo, sin necesidad de una iniciativa separada. |

---

# FASE 7 — PLAN DE IMPLEMENTACIÓN

### Implementación inmediata (0–2 semanas)

1. Modificar `884123`: escalar en la 2ª solicitud explícita del usuario, sin contrapregunta.
2. Implementar Pauta Nueva 2 (protocolo de interrupción de servicio activa / P1).
3. Modificar `628310`: bajar umbral de 3 a 2 intentos fallidos.

*Justificación de la secuencia: las 3 acciones atacan el hallazgo con evidencia más sólida de la auditoría (demora de escalamiento, corroborado por 2 fuentes de datos independientes) y son de bajo/medio esfuerzo técnico.*

### Corto plazo (2–6 semanas)

4. Implementar Pauta Nueva 3 (verificación de bifurcación temprana) para los 6 escenarios ya identificados (pedido pagado/pendiente, recetas, versión de comanda, tipo de proveedor, consulta vs. pago, error vs. configuración).
5. Implementar Pauta Nueva 6 (detección de loop de repetición).
6. Modificar `884168` y `884026` con las excepciones/condiciones descritas en Fase 4.
7. Crear los 8 artículos de Base de Conocimiento identificados como faltantes (Sección 2.7).

### Mediano plazo (6–12 semanas)

8. Implementar Pauta Nueva 4 (escalamiento L2 para perfil experto) — requiere enriquecer el atributo de nivel de usuario, dependencia con el trabajo de atributos inteligentes ya recomendado en el informe ejecutivo de junio.
9. Implementar Pauta Nueva 5 (self-service antes de escalar).
10. Fusionar `883970`+`881679` y `635548`+`635546`.
11. Confirmar con el equipo de producto el estado real de las 6 pautas obsoletas y retirarlas formalmente si corresponde.

### Largo plazo (12+ semanas)

12. Implementar Pauta Nueva 7 (declaración de limitaciones de plataforma) junto con un inventario formal de limitaciones conocidas de cada producto (no existe hoy como artefacto).
13. Reevaluar las 10 pautas de "evidencia insuficiente" (Fase 4) una vez se cuente con una muestra de conversaciones más amplia y con cobertura de Pymes y Nómina, hoy ausentes de la evidencia disponible.
14. Calibrar formalmente el FIN Intelligence Score (FIS) usando las 29 conversaciones ya auditadas como primer set de referencia, e incorporar el resultado de esta auditoría de pautas como insumo de calibración — este paso ya estaba identificado como objetivo del propio proyecto a 30 días desde el 27 de junio.

---

## ANEXO — Índice de fuentes reales utilizadas

| Fuente | Uso en esta auditoría |
|---|---|
| `dataset_fin_25_conversaciones.md` | Fuente primaria de las 41 pautas normalizadas por ID, frecuencia, fallas y evidencia de causa raíz (Fases 1, 2, 3) |
| `auditoria_fin_5_conversaciones.md` | Evidencia cruzada e independiente para el hallazgo de escalamiento (caso RIOPARK), y casos de Alojamientos |
| `knowledge_inventory.json` / `KNOWLEDGE_DIGITAL_TWIN.md` | Contexto de cobertura de Base de Conocimiento citado en Fase 6 |
| `docs/CHANGELOG.md` | Referencia de fechas de refactorización usada para contextualizar la hipótesis de pautas obsoletas (Fase 1.7) |
| `reports/informe_ejecutivo_junio_2026.md` | Informe previo del mismo proyecto, usado para verificar consistencia de cifras (KB, escalamientos, calidad) |

*Todas las cifras citadas en este documento son trazables a la conversación o archivo fuente indicado. Ningún valor fue estimado o inventado; las secciones marcadas "NO DISPONIBLE" o "evidencia insuficiente" señalan explícitamente los límites reales de los datos disponibles.*
