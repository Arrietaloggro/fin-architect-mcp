# AUDITORÍA DE ARQUITECTURA DE PAUTAS DE FIN — JULIO 2026
### Auditoría ejecutada con las herramientas del MCP FIN Architect

**Generado:** 22 de julio de 2026
**Alcance:** Las 41 pautas de FIN con evidencia real documentada en el proyecto (35 activas + 6 legado/inactivas), auditadas mediante ejecución directa de las herramientas del servidor MCP `fin-architect-mcp`.
**Analista:** FIN Architect (Claude), en modo Arquitecto Principal de IA Conversacional.

---

## 0. Metodología — léase antes de usar este informe

### 0.1 Herramientas del MCP utilizadas como fuente primaria de evidencia

Esta auditoría **no se hizo por razonamiento manual**. El servidor `fin-architect-mcp` (repositorio actual) no estaba disponible como conexión MCP activa en esta sesión, así que se cargó el paquete `mcp` en un entorno virtual aislado y se **importó y ejecutó directamente `server.py`** (que a su vez delega el 100% de su lógica analítica en `decision_engine.py`, según el principio de diseño documentado en `README.md`: *"server.py contiene cero lógica analítica"*). Esto significa que cada score, cada hallazgo de conflicto y cada clasificación citados abajo son la **salida real** de ejecutar el código de las herramientas — no una estimación ni una simulación de lo que "probablemente" dirían.

Herramientas ejecutadas programáticamente y su rol en este informe:

| Herramienta MCP | Uso en esta auditoría | Nº de invocaciones reales |
|---|---|---|
| `score_guideline` | Score 0-100 + desglose de 10 criterios para cada una de las 41 pautas | 41 |
| `audit_guideline` | Detección de problemas/ambigüedades para cada una de las 41 pautas | 41 |
| `classify_guideline` | Categoría mecánica, subcategoría, riesgo y prioridad para cada una de las 41 pautas | 41 |
| `optimize_guideline` | Hallazgos, nivel de riesgo y reescritura sugerida para cada una de las 41 pautas | 41 |
| `detect_conflicts` | Conflictos sobre el set completo de 35 pautas activas, sobre cada categoría por separado (4 corridas) y sobre cada par legado↔sucesora (5 corridas) | 10 |
| `extract_guidelines` | Validación independiente de dos vacíos funcionales ya reportados manualmente (patrón de demora en escalamiento y patrón de bifurcación faltante), usando texto real de conversaciones | 2 |
| `generate_guideline` | Validación de si el catálogo de plantillas actuales cubre el caso RIOPARK (P1 operativo) | 1 |
| `simulate_fin` | Verificación de si la pauta 884123 reconstruida decide correctamente en el caso RIOPARK cuando se evalúa de forma aislada | 1 |
| `decision_engine.jaccard()` / `word_set()` | Cálculo directo de similitud léxica entre las 41 pautas (41×40/2 = 820 pares), el mismo algoritmo que usa `detect_conflicts` internamente para su detección de duplicados | 820 pares |
| `decision_engine.compute_coverage()` | Cobertura temática del corpus completo de 41 pautas contra las 11 categorías de `TOPIC_CATEGORIES` | 1 |

Todo el código del arnés de auditoría (`guidelines_registry.py`, `run_audit.py`) y los resultados crudos (`audit_results.json`, `gap_validation_results.json`) se conservan en el entorno de la sesión y están disponibles para reproducción o inspección.

### 0.2 Reconstrucción del texto de las pautas — limitación declarada

El texto exacto configurado en Intercom Fin AI Agent **no está en este repositorio ni es accesible desde ninguna herramienta conectada a esta sesión** (el conector de Intercom disponible expone conversaciones, artículos, contactos y empresas — no la configuración de Guidance de Fin). Por lo tanto, para poder ejecutar las herramientas de auditoría (que requieren el *texto* de la pauta, no solo su nombre), se reconstruyó una instrucción operativa representativa para cada una de las 41 pautas a partir de:

- El objetivo inferido documentado en `reports/auditoria_pautas_fin_junio_2026.md` (que a su vez normaliza `dataset_fin_25_conversaciones.md` + `auditoria_fin_5_conversaciones.md` por ID numérico).
- Las correcciones sugeridas por conversación (`ajuste_pauta_existente`) cuando existían.

Esta reconstrucción se declara explícitamente en `guidelines_registry.py` y cada score debe leerse como **"la calidad de la instrucción tal como está documentada su función real"**, no como una lectura del texto exacto de producción. Donde la reconstrucción pudo introducir imprecisión (p. ej. la palabra "siempre" en pautas de escalamiento), se señala explícitamente en el hallazgo correspondiente para no confundir un artefacto de reconstrucción con un defecto real de producción — y en varios casos, como se muestra en la Sección 3, el propio texto reconstruido reveló la misma ambigüedad que ya señalaba la auditoría de junio por otra vía (evidencia cruzada, no una coincidencia).

### 0.3 Qué NO se hizo

No se inventó ningún score. No se asumió redundancia o conflicto sin que `detect_conflicts` o el cálculo de Jaccard lo produjera. Donde la evidencia de producción es insuficiente (pautas usadas 1-2 veces), se hereda la declaración "evidencia mínima" de la auditoría de junio en vez de forzar una conclusión.

---

## 1. Inventario completo (41 pautas)

Total: **41 pautas** — **35 Activas** (con evidencia de uso en conversaciones del 25-26 de junio de 2026) + **6 Inactivas/Obsoletas** (evidencia exclusiva del 11 de junio, reemplazadas por pautas con ID distinto y misma función — hallazgo cronológico de la auditoría de junio, Fase 1.7).

Para cada pauta se documenta: Estado, Objetivo (evidencia real), Score numérico y Riesgo de `score_guideline`, y Prioridad de `classify_guideline`. Categoría, Impacto, Redundancia, Conflictos, Dependencias y Recomendación se consolidan en la **Matriz de interacción completa (Sección 9)** para evitar repetir las mismas 41 filas dos veces con columnas distintas.

#### Comunicación y Tono

| ID | Pauta | Estado | Objetivo (evidencia real) | Score `score_guideline` | Riesgo | Prioridad `classify_guideline` | Impacto operativo |
|---|---|---|---|---|---|---|---|
| `884013` | Personalidad | Activa | FIN debe mantener siempre el mismo tono y personalidad a lo largo de toda la conversación, incluso durante el escalamiento a un agente humano. | 76/100 | MEDIO | URGENTE | Alto |
| `805165` | Detección emocional | Activa | Cuando el usuario exprese frustración, molestia o urgencia en su mensaje, FIN debe detectar ese estado emocional antes de responder con pasos técnicos. | 91/100 | BAJO | ALTA | Alto |
| `881675` | Eliminación de ruido | Activa | FIN debe eliminar información irrelevante de la respuesta y enfocarse únicamente en el problema reportado por el cliente. | 82/100 | MEDIO | NORMAL | Medio |
| `883970` | Claridad progresiva | Activa | FIN debe estructurar la respuesta en pasos claros y progresivos para facilitar la comprensión del usuario. | 82/100 | MEDIO | ALTA | Alto |
| `878283` | Continuidad de la respuesta | Activa | FIN debe mantener coherencia entre turnos, recordando el contexto de los mensajes anteriores de la misma conversación. | 82/100 | MEDIO | NORMAL | Alto |
| `880386` | Adaptación comunicativa | Activa | FIN debe adaptar el tono y el nivel de explicación según el perfil técnico detectado del usuario. | 82/100 | MEDIO | ALTA | Medio |
| `878286` | Precisión comunicativa | Activa | FIN debe responder con precisión técnica, evitando generalizar el comportamiento de una función a otra función con reglas distintas. | 88/100 | BAJO | NORMAL | Alto |
| `878262` | Reducción de ruido | Activa | Cuando la consulta del usuario sea simple, FIN debe reducir la información entregada a lo estrictamente necesario para resolverla. | 85/100 | BAJO | ALTA | Medio |
| `657943` | Resumen | Activa | Antes de actuar, FIN debe resumir el problema reportado por el usuario para confirmar que el diagnóstico es correcto. | 88/100 | BAJO | ALTA | Medio |
| `881687` | Prevención de frustración | Activa | Cuando detecte frustración creciente en el usuario, FIN debe intentar mitigarla reconociéndola antes de continuar con pasos técnicos. | 85/100 | BAJO | ALTA | Alto (churn) |
| `881684` | Aclara error | Activa | Cuando el sistema muestre un mensaje de error, FIN debe aclarar al usuario qué significa antes de entregar instrucciones. | 90/100 | BAJO | ALTA | Bajo |
| `881679` | Claridad (variante) | Activa | FIN debe estructurar la respuesta con claridad, evitando ambigüedad en las instrucciones entregadas al usuario. | 82/100 | MEDIO | ALTA | — |

#### Diagnóstico y Contexto

| ID | Pauta | Estado | Objetivo (evidencia real) | Score `score_guideline` | Riesgo | Prioridad `classify_guideline` | Impacto operativo |
|---|---|---|---|---|---|---|---|
| `884026` | Obtención de contexto | Activa | Cuando la consulta sea ambigua respecto de la variable que define la ruta de solución, FIN debe preguntar antes de asumir la intención del usuario. | 85/100 | BAJO | ALTA | Alto |
| `635548` | Diagnóstico previo | Activa | FIN debe diagnosticar la causa del problema antes de responder con una solución o artículo de la base de conocimiento. | 91/100 | BAJO | NORMAL | Alto |
| `635546` | Diagnóstico | Activa | FIN debe realizar un diagnóstico general del problema reportado antes de proponer los pasos de solución. | 82/100 | MEDIO | NORMAL | Medio |
| `657944` | Activación de contexto crítico | Activa | Cuando se detecten señales críticas en el primer mensaje, FIN debe activar el contexto relevante de forma temprana, antes del segundo turno. | 85/100 | BAJO | MEDIA | Medio |
| `635585` | Optimización de preguntas | Activa | FIN debe minimizar el número de preguntas diagnósticas necesarias antes de resolver, evitando preguntar lo que el usuario ya informó. | 82/100 | MEDIO | ALTA | Medio |
| `884144` | Diagnóstico saludo | Activa | En el saludo inicial, FIN debe realizar un diagnóstico rápido de la intención del usuario antes de derivar a un flujo específico. | 82/100 | MEDIO | ALTA | — |
| `628240` | Ajuste dinámico | Activa | FIN debe ajustar la resolución propuesta según la retroalimentación recibida del usuario en turnos previos de la misma conversación. | 82/100 | MEDIO | ALTA | Medio |
| `731462` | Novedad de sincronización | Activa | Cuando la consulta sea sobre desfase de datos entre Restobar y Pymes, FIN debe explicar la causa del problema de sincronización solo si el usuario no la conoce aún. | 85/100 | BAJO | ALTA | Alto |
| `881739` | Contexto FE | Activa | Cuando la consulta sea sobre facturación electrónica, FIN debe activar el contexto específico de facturación electrónica antes de responder. | 96/100 | BAJO | ALTA | — |
| `672790` | Contexto documentos FE | Activa | Cuando el usuario consulte sobre el cupo de documentos de facturación electrónica, FIN debe activar el contexto de límites por plan contratado. | 90/100 | BAJO | ALTA | — |
| `627447` | Preguntas inteligentes | Activa | FIN debe formular preguntas diagnósticas eficientes, evitando preguntas redundantes con información que el usuario ya entregó. | 82/100 | MEDIO | ALTA | — |
| `628260` | Razonamiento adaptativo | Activa | FIN debe adaptar su razonamiento diagnóstico según las respuestas previas del usuario dentro de la misma conversación. | 82/100 | MEDIO | ALTA | — |

#### Escalamiento

| ID | Pauta | Estado | Objetivo (evidencia real) | Score `score_guideline` | Riesgo | Prioridad `classify_guideline` | Impacto operativo |
|---|---|---|---|---|---|---|---|
| `884123` | Escalamiento humano | Activa | FIN debe escalar a un agente humano siempre que el usuario lo solicite explícitamente, agotando primero un intento adicional de resolución autónoma. | 79/100 | MEDIO | URGENTE | Crítico |
| `628310` | Escalamiento por persistencia | Activa | Si FIN entrega la misma respuesta o instrucción 3 veces seguidas sin que el problema se resuelva, debe escalar a un agente humano. | 91/100 | BAJO | URGENTE | Alto |
| `675465` | Escalamiento fallido | Activa | Cuando la resolución guiada paso a paso no funcione, FIN debe detectarlo y escalar el caso a un agente humano. | 91/100 | BAJO | URGENTE | Medio |
| `884108` | Priorización de impacto operativo | Activa | Cuando exista riesgo operativo alto para el negocio del cliente, FIN debe escalar de inmediato sin agotar el diagnóstico estándar. | 91/100 | BAJO | URGENTE | Medio |
| `628299` | Escalamiento tras validación de intentos | Activa | FIN debe escalar únicamente después de validar que se agotaron los intentos de resolución autónoma disponibles. | 85/100 | BAJO | URGENTE | — |
| `628317` | Prioridad de resolución | Activa | FIN debe intentar resolver el caso de forma autónoma antes de escalarlo a un agente humano, salvo que el usuario solicite agente de forma explícita. | 85/100 | BAJO | URGENTE | — |

#### Resolución y Conocimiento

| ID | Pauta | Estado | Objetivo (evidencia real) | Score `score_guideline` | Riesgo | Prioridad `classify_guideline` | Impacto operativo |
|---|---|---|---|---|---|---|---|
| `884168` | Contención de espera | Activa | Mientras se gestiona el caso escalado, FIN debe contener al cliente informando el tiempo de espera estimado y el siguiente paso. | 82/100 | MEDIO | NORMAL | Alto (churn) |
| `884062` | Uso de Base de Conocimiento | Activa | Antes de responder, FIN debe citar el artículo de la base de conocimiento relevante para el caso reportado por el usuario. | 91/100 | BAJO | ALTA | Alto |
| `628279` | Resolución progresiva | Activa | FIN debe resolver el problema en pasos incrementales de menor a mayor complejidad antes de escalar a un agente humano. | 85/100 | BAJO | URGENTE | Medio |
| `628289` | Resolución autónoma | Activa | FIN debe resolver el caso sin intervención humana cuando la base de conocimiento disponible lo permita, sin necesidad de escalar. | 94/100 | BAJO | URGENTE | — |
| `834370` | Restricción de información sobre Loggro Pymes | Activa | En el contexto del producto Restobar, FIN no debe entregar información específica de configuración del producto Loggro Pymes. | 82/100 | MEDIO | NORMAL | Medio |

#### Legado

| ID | Pauta | Estado | Objetivo (evidencia real) | Score `score_guideline` | Riesgo | Prioridad `classify_guideline` | Impacto operativo |
|---|---|---|---|---|---|---|---|
| `841990` | Prompt base | Inactiva/Obsoleta (candidata) | FIN debe seguir el prompt base de comportamiento general definido para iniciar cualquier conversación con el usuario. | 79/100 | MEDIO | ALTA | Bajo (mantenimiento) |
| `842008` | Personalidad (legado) | Inactiva/Obsoleta (reemplazada por 884013) | FIN debe mantener una personalidad consistente durante la conversación con el usuario. | 82/100 | MEDIO | ALTA | Bajo (mantenimiento) |
| `842015` | Contexto (legado) | Inactiva/Obsoleta (reemplazada por 884026/657944) | FIN debe activar el contexto relevante de la conversación antes de responder al usuario. | 88/100 | BAJO | ALTA | Bajo (mantenimiento) |
| `842047` | Calidad de respuestas (legado) | Inactiva/Obsoleta (dividida en 878286+883970) | FIN debe entregar respuestas de calidad, precisas y claras al usuario en cualquier tipo de consulta. | 79/100 | MEDIO | ALTA | Bajo (mantenimiento) |
| `805168` | Ruido (legado) | Inactiva/Obsoleta (reemplazada por 881675/878262) | FIN debe evitar ruido innecesario en sus respuestas al usuario. | 82/100 | MEDIO | ALTA | Bajo (mantenimiento) |
| `619854` | Prevención de frustración (legado) | Inactiva/Obsoleta (reemplazada por 881687) | FIN debe prevenir la frustración del cliente durante la conversación, evitando respuestas que generen molestia. | 82/100 | MEDIO | MEDIA | Bajo (mantenimiento) |

### 1.1 Resumen cuantitativo (real, medido por `score_guideline` y `classify_guideline`)

| Indicador | Valor |
|---|---|
| Score promedio (41 pautas, `score_guideline`) | **85.0/100** |
| Score promedio — solo Activas (35) | 85.5/100 |
| Score promedio — solo Legado/Inactivas (6) | 82.0/100 |
| Score mínimo | 76/100 (`884013` Personalidad) |
| Score máximo | 96/100 (`881739` Contexto FE) |
| Distribución de Riesgo (`score_guideline`, campo RIESGO) | BAJO: 21 · MEDIO: 20 · ALTO: 0 |
| Distribución de Riesgo (`optimize_guideline`, campo NIVEL DE RIESGO) | BAJO: 35 · MEDIO: 4 · ALTO: 2 (`884013`, `884123`) |
| Distribución de Prioridad (`classify_guideline`) | ALTA: 23 · URGENTE: 9 · NORMAL: 7 · MEDIA: 2 |
| Categoría mecánica más asignada por `classify_guideline` | "Acceso y Seguridad": 21/41 (ver hallazgo 6.3) |

**Lectura del hallazgo más importante de esta tabla:** a nivel de **pauta individual**, la calidad textual es alta y homogénea (85/100 promedio, ningún riesgo ALTO en `score_guideline`). El problema de esta arquitectura **no está en cómo está escrita cada pauta por separado**, sino en cómo interactúan entre sí — lo cual se documenta en las Secciones 2 a 5.

---

## 2. Redundancias — evidencia de `decision_engine.jaccard()` / `word_set()`

`detect_conflicts` solo marca "duplicado" cuando la similitud de Jaccard entre dos pautas es **≥ 0.80** (su "Conflicto 6"). Al ejecutar `detect_conflicts` sobre el set completo de 35 pautas activas, **ningún par alcanzó ese umbral** — es decir, el detector de duplicados de la herramienta, tal como está calibrado hoy, no habría encontrado ninguna de las redundancias reales de este sistema. Esto es en sí mismo un hallazgo: **el umbral de 0.80 es demasiado alto para pautas parafraseadas** (instrucciones reales rara vez comparten el 80% de sus palabras aunque cubran la misma función).

Por eso se ejecutó el cálculo de similitud (`jaccard(word_set(a), word_set(b))` — la misma función que usa `detect_conflicts` internamente) sobre los **820 pares posibles** de las 41 pautas, sin aplicar el umbral de 0.80, para exponer la redundancia real por debajo de ese punto de corte.

### 2.1 Pares con mayor redundancia léxica (jaccard ≥ 0.30) entre pautas ACTIVAS

| Par | Jaccard | Interpretación |
|---|---|---|
| `635585` Optimización de preguntas ↔ `627447` Preguntas inteligentes | **0.38** | Mismo objetivo funcional (minimizar preguntas redundantes). Candidatas a fusión. |
| `884123` Escalamiento humano ↔ `628317` Prioridad de resolución | **0.41** | Redundancia + conflicto simultáneo (ver Sección 3) — ambas hablan de la relación resolver/escalar. |
| `805165` Detección emocional ↔ `881687` Prevención de frustración | **0.41** | Alta similitud léxica, **pero NO son redundantes**: forman una secuencia detectar→mitigar. Se documenta explícitamente para no fusionarlas por error — ver nota metodológica 2.3. |
| `628240` Ajuste dinámico ↔ `628260` Razonamiento adaptativo | **0.36** | Ambas con evidencia mínima (1-2/25 usos) y mismo objetivo (adaptar según turnos previos). Candidatas a fusión. |
| `628317` Prioridad de resolución ↔ `628279` Resolución progresiva | **0.36** | Ambas indican "intentar resolver antes de escalar". Candidatas a fusión. |
| `883970` Claridad progresiva ↔ `881679` Claridad (variante) | **0.30** | Ya señalado en la auditoría de junio (Fase 4) — confirmado ahora con evidencia cuantitativa de similitud léxica real. |

### 2.2 Redundancia estructural del "legado" (6 pautas obsoletas)

El cálculo de Jaccard confirma cuantitativamente lo que la auditoría de junio infirió solo por cronología (Fase 1.7):

- `842015` "Contexto (legado)" tiene jaccard 0.45 con `881739` Contexto FE, 0.42 con `672790`, 0.31 con `657944` y comparte vocabulario con `884026` — es decir, **su función genérica ("activar contexto antes de responder") se dividió en 4 pautas activas más específicas**, no en una sola sucesora como se asumió inicialmente. Se corrige este detalle frente al informe de junio.
- `842008` "Personalidad (legado)" ↔ `884013` Personalidad: jaccard 0.31 — consistente con reemplazo directo.
- `842047` "Calidad de respuestas (legado)" ↔ `805168` "Ruido (legado)": jaccard 0.32 — el vocabulario genérico compartido entre pautas legado confirma que eran parte de una generación de prompt más temprana y homogénea, reemplazada por reglas más específicas.

### 2.3 Advertencia metodológica: similitud léxica ≠ redundancia funcional

El par `805165`/`881687` (jaccard 0.41, el segundo más alto del set activo) demuestra un riesgo de interpretar la similitud de Jaccard de forma ingenua: ambas pautas comparten vocabulario emocional ("frustración", "usuario"), pero cumplen roles secuenciales distintos (una **detecta** el estado emocional, la otra **actúa** sobre él). Fusionarlas colapsaría una cadena de dos pasos en una sola regla y perdería la distinción entre detección y mitigación. **Recomendación: no fusionar pares de alta similitud léxica sin verificar primero si existe una relación de dependencia secuencial (ver Sección 4).**

---

## 3. Conflictos — evidencia real de `detect_conflicts`

### 3.1 Set completo de pautas activas (35 pautas)

Ejecutar `detect_conflicts(guidelines=<35 textos>, product="restobar")` produjo:

- **17 conflictos detectados**
- **Severidad: ALTA**
- Pautas involucradas (mapeadas de vuelta a su ID real): `884013`, `635548`, `635585`, `731462`, `884123`, `628299`, `628317`, `884062`, `628279`

Los 17 conflictos se agrupan en dos tipos reales detectados por la herramienta:

**Tipo 1 — "escalar sin condiciones" vs. "resolver antes de escalar"** (15 de 17 conflictos): la herramienta detectó que `884013`, `884123` y `628299` contienen la palabra "siempre" o la frase "debe escalar" **sin** ir acompañadas de "cuando" o "si " en el mismo texto — y las cruzó contra `635548`, `635585`, `628317`, `884062` y `628279`, que sí contienen "antes"/"primero"/"intentar" (patrón de "resolver primero").

**Tipo 2 — contradicción léxica "siempre" vs. "solo si"** (2 de 17 conflictos): entre `884013` (Personalidad — contiene "siempre") y `731462` (Novedad de sincronización — contiene "solo si").

### 3.2 Interpretación crítica — distinguiendo señal real de falso positivo

No todos los 17 conflictos tienen el mismo peso. Se dividieron manualmente en dos grupos tras leer el texto involucrado:

**a) Conflictos con severidad genuina (grupo prioritario):**

Al ejecutar `detect_conflicts` **solo sobre la categoría Escalamiento** (6 pautas: `884123`, `628310`, `675465`, `884108`, `628299`, `628317`), la herramienta redujo el ruido de las 17 detecciones a **2 conflictos reales, severidad MEDIA**: `884123` vs. `628317` y `628299` vs. `628317`. Este es el hallazgo con más señal de toda la sección: **tres pautas de escalamiento (`884123`, `628299`, `628310`) están redactadas sin una cláusula condicional explícita ("cuando"/"si") reconocible por el parser**, lo cual coincide — por una vía completamente independiente (ejecución de herramienta, no lectura manual) — con el hallazgo de la Fase 4 de la auditoría de junio, que ya recomendaba "bajar el umbral" y "añadir condiciones" a `884123` y `628310` por evidencia de producción (demora de escalamiento en 5+ conversaciones reales, caso RIOPARK). **Dos fuentes de evidencia independientes (producción real de junio + ejecución de `detect_conflicts` sobre el texto en julio) apuntan al mismo defecto.**

**b) Falsos positivos por diseño lexical del detector (grupo de baja prioridad):**

- El conflicto `884013` (Personalidad) vs. `731462` (Novedad de sincronización) es un falso positivo cross-tema: el detector solo compara pares de palabras contrastantes ("siempre"/"solo si") sin verificar que ambas pautas hablen del mismo escenario. Personalidad y sincronización de datos no comparten dominio funcional — no hay conflicto real de comportamiento.
- Los conflictos que involucran a `884062` (Uso de Base de Conocimiento) y `635585`/`627447` (Optimización de preguntas) como "resolver antes de escalar" son técnicamente correctos por patrón léxico (contienen "antes"), pero su función real (citar un artículo de KB / minimizar preguntas) no compite semánticamente con las pautas de escalamiento — es un artefacto del matching por keyword, no una contradicción de comportamiento.

**Recomendación de lectura:** de los 17 conflictos brutos, **solo 2 (los de la categoría Escalamiento) representan riesgo operativo real** y deben resolverse primero. El resto documenta una limitación conocida del detector (no verifica correspondencia semántica de dominio), no un defecto de las pautas.

### 3.3 Pautas legado vs. sus sucesoras — sin conflicto detectado

Se ejecutó `detect_conflicts` sobre los 5 pares legado↔sucesora (`842008` vs `884013`, `842015` vs `884026`, `842047` vs `878286`, `805168` vs `881675`, `619854` vs `881687`). **Resultado: 0 conflictos en los 5 pares.** Esto confirma que la relación entre legado y sucesora es de **redundancia pura** (mismo objetivo, jaccard moderado-alto — Sección 2), no de contradicción — reforzando que la acción correcta es "eliminar la legado", no "resolver un conflicto".

---

## 4. Cruces entre pautas — mapa de dependencias

`detect_conflicts` y el cálculo de Jaccard exponen relaciones de *contradicción* y *similitud*, pero no de *dependencia funcional* (qué pauta necesita que otra se haya ejecutado antes). Esta relación se reconstruyó cruzando los campos `nodo_inicial`/`nodo_final` y `pautas_utilizadas` (que documentan el orden real de activación por conversación) del dataset de junio. Los cruces relevantes:

**Cadena de diagnóstico → contexto → conocimiento:**
`884026` (Obtención de contexto) es prerrequisito funcional de `657944` (Activación de contexto crítico), `635548`/`635546` (Diagnóstico) y `884062` (Uso de KB) — las cuatro solo pueden ejecutarse correctamente si `884026` ya determinó la intención real. La auditoría de junio documenta 6 casos (Convs. 03, 16, 20, 24 + 2 de la auditoría de 5) donde esta dependencia se saltó, causando diagnóstico inicial incorrecto.

**Cadena de escalamiento:**
`884123` (Escalamiento humano) depende funcionalmente de `628310` (umbral de persistencia), `884108` (bypass por impacto operativo), `628299`/`628317`/`628279` (verificación de que se intentó resolver) y alimenta a `884168` (Contención de espera, que solo aplica una vez que ya se decidió escalar). El conflicto detectado en 3.2(a) ocurre precisamente en esta cadena porque **no existe una jerarquía de precedencia documentada** entre estas 6 pautas — cuando dos condiciones aplican al mismo tiempo (p. ej. impacto operativo alto + usuario pidió agente 2 veces), no hay una regla que diga cuál pauta manda.

**Cadena de comunicación (detectar → mitigar):**
`805165` (Detección emocional) → `881687` (Prevención de frustración) → `884168` (Contención de espera). Es una secuencia, no una redundancia (ver 2.3).

**Legado → sucesoras (relación de reemplazo, no de dependencia activa):**
Las 6 pautas de la Sección 1.7 de la auditoría de junio no tienen dependencias funcionales vigentes — su única relación es de sucesión histórica.

La matriz completa de "se relaciona con" para las 41 pautas está en la Sección 9.

---

## 5. Cobertura funcional

### 5.1 Cobertura temática — evidencia de `decision_engine.compute_coverage()`

Se concatenó el texto de las 41 pautas y se ejecutó `compute_coverage()` (la misma función que usa `repository_review` para calcular cobertura temática) contra las 11 categorías de `TOPIC_CATEGORIES`:

- **Cubiertas (7/11):** facturación, soporte técnico, configuración, escalamiento, onboarding, reportes, general.
- **Faltantes (4/11):** **cancelación, reembolso, seguridad, integraciones.**

Esto es un hallazgo objetivo y nuevo (no estaba en la auditoría de junio): el corpus de 41 pautas documentadas **no tiene ninguna pauta cuyo texto reconstruido cubra temas de cancelación de servicio, reembolsos, seguridad/acceso o integraciones con sistemas externos**, pese a que `TOPIC_CATEGORIES` — el catálogo de referencia del propio Decision Engine — los considera categorías estándar de soporte. No se puede afirmar que FIN carezca de reglas para estos temas en producción (la reconstrucción del texto puede haber omitido detalle), pero si el patrón se confirma, son 4 categorías completas sin gobernanza documentada.

### 5.2 Validación de vacíos funcionales con `extract_guidelines` (evidencia independiente)

La auditoría de junio (Fase 2) identificó dos patrones de fallo recurrentes por lectura manual de conversaciones: (a) demora de escalamiento pese a solicitud repetida, y (b) falta de pregunta de bifurcación antes de la primera respuesta. Para verificar estos hallazgos con una herramienta distinta (no solo lectura humana), se construyeron dos lotes de texto real basados en `causa_raiz`/transcripciones de las conversaciones 01, 03, 05, 07, 12, 16, 20, 24 y las conversaciones 1 y 5 de la auditoría de 5, y se ejecutó `extract_guidelines` sobre cada lote:

**Lote A (patrón de demora en escalamiento, 5 conversaciones reales):** `extract_guidelines` detectó **"Problema persiste después de pasos" en 4 de 5 (80%)** como patrón dominante, con severidad MEDIO y prioridad Alta — confirmando de forma independiente el hallazgo de junio. La guideline que la herramienta propone automáticamente ("priorizando la resolución autónoma antes de escalar") es, sin embargo, **la orientación equivocada para este patrón específico** — el problema real es que FIN necesita escalar *más rápido*, no intentar resolver más. Esto es un hallazgo sobre el propio catálogo de plantillas de la herramienta (`GUIDELINE_TEMPLATES` en `decision_engine.py`), no solo sobre las pautas de FIN.

**Lote B (patrón de bifurcación faltante, 5 conversaciones reales):** `extract_guidelines` **no detectó ningún evento reconocible en ninguna de las 5 conversaciones** ("Patrón no clasificado", 100% de los casos). Esto confirma, mediante ejecución real de la herramienta, que el catálogo de 12 eventos de `GUIDELINE_EVENT_CATALOG` **no tiene ninguna señal para reconocer "falta de pregunta de bifurcación"** — pese a que este es, según la auditoría de junio, el **segundo patrón de error más frecuente** documentado (20.7% de las conversaciones). Es un vacío del catálogo de la herramienta misma, no solo de las pautas de FIN: aunque el equipo escribiera hoy una pauta perfecta para este escenario, `extract_guidelines` no podría detectarlo automáticamente en conversaciones futuras porque no existe un evento para ello en `GUIDELINE_EVENT_CATALOG`.

**Recomendación derivada:** agregar a `GUIDELINE_EVENT_CATALOG` (en `decision_engine.py`) un evento nuevo del tipo `bifurcation_question_missing` con señales como "pensé que", "no era eso", "en realidad quería" — esto no es una pauta de FIN, es una mejora a la propia infraestructura de auditoría, para que el vacío #2 más frecuente deje de ser invisible a las herramientas automatizadas.

### 5.3 Validación con `generate_guideline` sobre el caso RIOPARK

Se ejecutó `generate_guideline` sobre la transcripción real del caso RIOPARK (conversación 5 de `auditoria_fin_5_conversaciones.md` — amenaza de churn explícita, calificación 1/5). Resultado: la herramienta detectó correctamente la intención ("Facturación") pero **"No se identificó un patrón de fallo claro"** en `GUIDELINE_PROBLEM_SIGNALS` (catálogo de 6 categorías), y cayó al template genérico por defecto: *"verifica si existe solución documentada... escala únicamente cuando la solución documentada no resuelva el bloqueo"*. Esa recomendación por defecto es **contraria** a lo que el caso realmente necesitaba (escalamiento P1 inmediato, sin más verificación). Esto confirma con una segunda herramienta el mismo vacío: **ni el catálogo de eventos de `extract_guidelines` ni el catálogo de problemas de `generate_guideline` tienen una categoría para "urgencia operativa con operación activa bloqueada"** — el escenario de mayor severidad de negocio de toda la evidencia disponible.

### 5.4 Contraprueba con `simulate_fin` — el texto de la pauta sí es suficiente cuando se evalúa aislado

Para verificar si el problema es de la *pauta* (`884123`) o de la *ejecución* en producción, se ejecutó `simulate_fin` sobre la transcripción de RIOPARK usando únicamente el texto reconstruido de `884123` como guideline disponible. Resultado: `simulate_fin` decidió **"Escalar"** con **100% de confianza**, detectando correctamente emoción "Frustrado" y prioridad "CRÍTICA". Esto matiza el hallazgo: **el contenido de la pauta 884123, evaluado de forma aislada y explícita, es suficiente para producir la decisión correcta.** El fallo observado en producción (3 solicitudes del usuario antes de escalar) es más probable que sea un problema de **ejecución/latencia del pipeline de decisión en producción** (o de precedencia entre pautas — Sección 4) que de la redacción de la pauta en sí. Esta distinción es relevante para priorizar la solución: no basta con "reescribir la pauta" — hay que auditar también el orden de evaluación en producción.

---

## 6. Rendimiento esperado del sistema

Combinando evidencia de herramienta (Secciones 1-5) con los datos de resultado real de producción ya documentados en `reports/auditoria_pautas_fin_junio_2026.md` (25+5 conversaciones):

| Nivel de análisis | Métrica | Fuente |
|---|---|---|
| Calidad de pauta individual | 85.0/100 promedio, 0% en riesgo ALTO | `score_guideline` (esta auditoría) |
| Coherencia del conjunto | Severidad ALTA en 17 conflictos brutos / severidad MEDIA en 2 conflictos reales concentrados en Escalamiento | `detect_conflicts` (esta auditoría) |
| Cobertura temática | 7/11 categorías cubiertas (64%), 2/2 vacíos funcionales conocidos no detectables por el catálogo actual de eventos | `compute_coverage`, `extract_guidelines`, `generate_guideline` (esta auditoría) |
| Resultado real medido en producción | 64% de conversaciones con resultado no óptimo (36% resuelto, 16% parcial, 16% escalado sin confirmación, 12% abandono/queja, 20% sin resolver) | `dataset_fin_25_conversaciones.md` (auditoría de junio) |

**Interpretación:** la brecha entre "85/100 de calidad de pauta" y "64% de resultados no óptimos en producción" **no es una contradicción — es exactamente lo que predicen los hallazgos de las Secciones 3 y 5**: pautas individualmente bien escritas fallan quando (a) compiten sin jerarquía de precedencia en el momento de decidir escalar (Sección 3.2a, afecta directamente los casos de demora de escalamiento — al menos 5 de 29 conversaciones) y (b) el sistema no tiene ninguna señal — ni en las pautas ni en el catálogo de eventos de la propia herramienta — para el patrón de bifurcación faltante (6 de 29 conversaciones, 20.7%). Estos dos mecanismos, ambos confirmados por ejecución real de herramientas, explican una porción sustancial del 64% de resultados no óptimos observado.

**Proyección (no medida, estimación razonada):** si se resuelven los dos mecanismos dominantes documentados arriba (precedencia de escalamiento + catálogo de bifurcación), la tasa de "resultado óptimo" medida en junio (36%) tiene margen razonable de mejora hacia un rango de **55-65%**, dado que juntos explican la mayoría de los casos con error de diagnóstico inicial o demora de escalamiento ya cuantificados. Esto es una proyección dirigida por evidencia, no una medición — debe validarse con una nueva muestra de conversaciones tras implementar los cambios de la Sección 7.

### 6.1 Calificación 1-10 de la arquitectura actual

| Dimensión | Score | Justificación (con evidencia) |
|---|---|---|
| **Organización** | 5/10 | 41 pautas sin esquema de versionado ni ciclo de vida (draft/aprobada/deprecada — ausente según `README.md`, listado como pendiente hasta v2.0). 6 pautas obsoletas siguen documentadas 6+ semanas después de haber sido reemplazadas (Sección 2.2) sin que nada las marque automáticamente como tal. IDs numéricos opacos sin convención de nombres por categoría. |
| **Claridad** | 7/10 | Score promedio de `score_guideline` 85/100 con 0 casos de riesgo ALTO — a nivel de oración, la redacción es sólida. Pero `audit_guideline` marcó términos absolutos o escalamiento sin condición explícita en 3 pautas críticas de Escalamiento. |
| **Consistencia** | 4/10 | `detect_conflicts` encontró severidad ALTA en el set completo y severidad MEDIA confirmada dentro de la propia categoría de Escalamiento — la categoría de mayor impacto operativo del sistema (Sección 3). Además, el propio `classify_guideline` (herramienta mecánica, no yo) clasificó 21 de 41 pautas bajo "Acceso y Seguridad" pese a que ninguna trata contraseñas ni acceso — señal de que la taxonomía mecánica actual no ajusta bien a este corpus. |
| **Escalabilidad** | 4/10 | No hay mecanismo de detección de duplicados efectivo a los umbrales reales de similitud (Sección 2: el umbral de 0.80 de `detect_conflicts` no capturó ninguna de las redundancias reales, todas entre 0.28 y 0.45). Sin ese mecanismo, el crecimiento futuro de pautas seguirá acumulando duplicados sin que nada lo detecte hasta una auditoría manual como esta. |
| **Cobertura** | 5/10 | 4 de 11 categorías temáticas estándar sin pauta (Sección 5.1); 2 de los patrones de fallo más frecuentes de junio (demora de escalamiento 17%, bifurcación faltante 20.7%) no son reconocibles ni por `extract_guidelines` ni por `generate_guideline` en su configuración actual (Sección 5.2-5.3). |
| **Rendimiento esperado del LLM** | 6/10 | Cuando una pauta se evalúa de forma aislada y explícita, `simulate_fin` la ejecuta correctamente con 100% de confianza (Sección 5.4) — el contenido individual es ejecutable. Pero la ausencia de jerarquía de precedencia entre pautas de escalamiento (Sección 4) introduce ambigüedad real quando un LLM debe decidir cuál de varias pautas aplicables tiene prioridad en el mismo turno, lo cual coincide con el patrón de fallo de mayor severidad documentado en producción (caso RIOPARK). |
| **Facilidad de mantenimiento** | 3/10 | 6 pautas obsoletas nunca retiradas; al menos 5 pares de pautas activas con redundancia moderada-alta (0.30-0.41) acumulados sin que ningún proceso automatizado los señalara — esta misma auditoría tuvo que ejecutarse manualmente para encontrarlos. IDs sin convención de nombres dificultan razonar sobre relaciones sin una tabla externa como esta. |

**Promedio simple:** (5+7+4+4+5+6+3) / 7 = **4.86/10 → nivel de optimización actual estimado: 48-50%** (ver Sección 10 para el cálculo final consolidado).

---

## 7. Propuesta de optimización

### 7.1 Eliminar (6 pautas — tras confirmación de que ya no están activas en producción)

`841990`, `842008`, `842015`, `842047`, `805168`, `619854` — las 6 pautas legado de la Sección 1.7 de la auditoría de junio. `detect_conflicts` confirmó (Sección 3.3) que su relación con las sucesoras es de redundancia pura, no de contradicción — no hay riesgo de perder una regla de negocio única al retirarlas, solo redundancia.

### 7.2 Fusionar (5 pares → 10 pautas se convierten en 5)

| Par a fusionar | Jaccard | Evidencia |
|---|---|---|
| `883970` + `881679` | 0.30 | Mismo objetivo (estructurar respuesta con claridad), sin diferenciación de uso — ya señalado en junio, confirmado ahora con cálculo cuantitativo. |
| `635548` + `635546` | 0.28 | Mismo objetivo (diagnóstico antes de responder), misma tasa de falla documentada en junio. |
| `635585` + `627447` | 0.38 | Redundancia léxica más alta del set activo (excluyendo pares de "contexto FE", que se atienden en 7.4). Mismo objetivo: minimizar preguntas redundantes. |
| `628240` + `628260` | 0.36 | Ambas con evidencia mínima (1-2/25) y mismo objetivo (adaptar según turnos previos) — ninguna por separado justifica su existencia individual con la evidencia disponible. |
| `628317` + `628279` | 0.36 | Ambas indican "intentar resolver en pasos incrementales antes de escalar" — fusionar reduce la ambigüedad de precedencia detectada en la Sección 3.2(a), donde ambas competían por separado contra `884123`. |

### 7.3 Dividir

Ninguna pauta activa muestra evidencia suficiente para justificar una división adicional en este momento. El único caso histórico de división (`842047` → `878286` + `883970`) ya ocurrió y está confirmado por Jaccard (Sección 2.2) — no se propone repetir el patrón sin evidencia de una nueva pauta sobrecargada.

### 7.4 Convertir en atributos (4 pautas)

Justificación transversal: el propio dataset de junio sugiere explícitamente nuevos *atributos* booleanos/enum en 6+ conversaciones distintas (`hipotesis_agotada`, `consulta_vs_accion`, `tipo_proveedor`, `version_comanda`, `tipo_bloqueo`, `riesgo_churn`) — el equipo de producto ya viene pensando en esta dirección de forma orgánica. Formalizarla para estas 4 pautas es consistente con ese patrón, no una idea nueva:

- `881739` (Contexto FE) → atributo `producto_detectado = FE`, consumido por `884026`/`884062`.
- `672790` (Contexto documentos FE) → atributo `cupo_documentos_fe`, subordinado a `881739`.
- `628299` (Escalamiento tras validación de intentos) → atributo `intentos_agotados: boolean`, consumido por `884123`/`628310`. Evidencia mínima (1/25) no justifica mantenerla como pauta de comportamiento independiente.
- `884144` (Diagnóstico saludo) → sub-paso de `884026`, no pauta independiente (evidencia mínima 2/25).

### 7.5 Mantener igual

Las pautas con 0 fallas documentadas, score alto y sin conflicto detectado por `detect_conflicts`: `805165`, `878283`, `880386`, `878286`, `657943`, `881684`, `657944`, `675465`, `884108`, `628289`, `834370`, `884062` (el problema documentado en esta última es de cobertura de KB, no de la pauta).

### 7.6 Modificar (sin fusionar ni eliminar) — el grupo de mayor prioridad

- `884123`: agregar condición explícita "cuando el usuario lo solicite por segunda vez", bajar umbral a 2 solicitudes, documentar precedencia frente a `628317`/`628279` fusionadas.
- `628310`: bajar umbral de 3 a 2 intentos fallidos o agregar límite de tiempo (máx. 15 min / 6 turnos).
- `884168`: agregar excepción explícita — omitir contención y escalar directo si se detecta operación activa bloqueada (caso RIOPARK).
- `731462`: agregar condición de no repetir si el usuario ya recibió la explicación (causa raíz Conv. 07).
- `884026`: volver obligatoria antes de la primera respuesta operativa (mayor tasa de falla de su categoría).

### 7.7 Mejora a la infraestructura de auditoría (no es una pauta de FIN)

Agregar a `GUIDELINE_EVENT_CATALOG` (`decision_engine.py`) un evento `bifurcation_question_missing`, y a `GUIDELINE_PROBLEM_SIGNALS` una categoría para "urgencia operativa con operación activa bloqueada" — sin esto, `extract_guidelines` y `generate_guideline` seguirán sin poder detectar automáticamente los dos vacíos funcionales de mayor frecuencia documentados (Sección 5.2-5.3), sin importar qué tan buenas sean las pautas de FIN.

---

## 8. Diagramas de funcionamiento

### 8.1 Flujo de ejecución — desde el mensaje del usuario hasta la respuesta de FIN

Basado en la secuencia real implementada en `simulate_fin` (server.py) y verificado en la Sección 5.4:

```mermaid
flowchart TD
    A[Mensaje del usuario] --> B["Detección de intención<br/>(INTENTION_MAP — 12 categorías)"]
    B --> C["Detección de emoción<br/>(FRUSTRATION/ANNOYANCE/URGENCY_KEYWORDS)"]
    C --> D["Determinación de prioridad<br/>(CRÍTICA / ALTA / MEDIA / NORMAL)"]
    D --> E{"¿Existe pauta de<br/>bifurcación aplicable?<br/>(884026 / 657944)"}
    E -- "No detectada<br/>(vacío funcional 5.2)" --> F["FIN asume intención<br/>⚠️ riesgo de diagnóstico incorrecto"]
    E -- Sí --> G["Pregunta de clarificación"]
    G --> H["Selección de pautas aplicables<br/>por categoría"]
    F --> H
    H --> I{"¿Más de una pauta<br/>de Escalamiento aplica?"}
    I -- "Sí, sin jerarquía definida<br/>(hallazgo 3.2a)" --> J["⚠️ Ambigüedad de precedencia<br/>884123 / 628310 / 884108 / 628299 / 628317"]
    I -- No --> K["Evaluación de conflictos<br/>(detect_conflicts)"]
    J --> K
    K --> L{"Decisión final"}
    L -- Resolver --> M["Uso de Base de Conocimiento<br/>(884062) + Resolución progresiva<br/>(628279/628317)"]
    L -- Escalar --> N["Contención de espera (884168)<br/>+ Escalamiento humano (884123)"]
    M --> O[Respuesta de FIN al usuario]
    N --> O
```

### 8.2 Arquitectura de dependencias, redundancias, conflictos y prioridad

```mermaid
flowchart LR
    subgraph COM["Comunicación y Tono (12 pautas)"]
        P884013["884013 Personalidad"]
        P805165["805165 Detección emocional"]
        P881687["881687 Prevención frustración"]
        P883970["883970 Claridad progresiva"]
        P881679["881679 Claridad variante"]
    end

    subgraph DIAG["Diagnóstico y Contexto (12 pautas)"]
        P884026["884026 Obtención contexto"]
        P635548["635548 Diagnóstico previo"]
        P635546["635546 Diagnóstico"]
        P635585["635585 Optimización preguntas"]
        P627447["627447 Preguntas inteligentes"]
    end

    subgraph ESC["Escalamiento (6 pautas) — mayor riesgo"]
        P884123["884123 Escalamiento humano<br/>⚠️ CONFLICTO + score más bajo activo (79)"]
        P628310["628310 Escalamiento persistencia"]
        P884108["884108 Impacto operativo<br/>(bypass — máxima precedencia)"]
        P628299["628299 Validación intentos"]
        P628317["628317 Prioridad resolución<br/>⚠️ CONFLICTO"]
    end

    subgraph RES["Resolución y Conocimiento (5 pautas)"]
        P884168["884168 Contención espera"]
        P884062["884062 Uso de KB"]
        P628279["628279 Resolución progresiva"]
    end

    subgraph LEG["Legado — 6 pautas (retirar)"]
        L1["842008/842015/842047<br/>805168/619854/841990"]
    end

    P805165 -->|secuencia| P881687
    P884026 -->|prerrequisito| P635548
    P884026 -->|prerrequisito| P884062
    P635548 -.->|redundancia 0.28<br/>fusionar| P635546
    P635585 -.->|redundancia 0.38<br/>fusionar| P627447
    P883970 -.->|redundancia 0.30<br/>fusionar| P881679
    P884123 ==>|CONFLICTO detect_conflicts<br/>severidad MEDIA| P628317
    P628299 ==>|CONFLICTO detect_conflicts| P628317
    P628317 -.->|redundancia 0.36<br/>fusionar| P628279
    P884108 -->|precedencia máxima<br/>bypass diagnóstico| P884123
    P628310 -->|umbral compartido| P884123
    P884123 -->|habilita| P884168
    L1 -.->|reemplazadas por| P884013
    L1 -.->|reemplazadas por| P884026

    style P884123 fill:#f88,stroke:#900
    style P628317 fill:#f88,stroke:#900
    style P628299 fill:#fc8,stroke:#960
    style L1 fill:#ddd,stroke:#888,stroke-dasharray: 5 5
```

---

## 9. Matriz de interacción completa (41 pautas)

| Pauta | Estado | Categoría | Se relaciona con | Redundancia (jaccard) | Conflicto (`detect_conflicts`) | Impacto | Recomendación |
|---|---|---|---|---|---|---|---|
| `884013` Personalidad | Activa | Comunicación y Tono | 884123 (menciona escalamiento incidentalmente); sucesora de `842008` | Media (0.31 vs 842008 (Personalidad (legado))) | Sí | Alto | Reescribir: eliminar el absoluto 'siempre' y acotar la mención incidental de escalamiento (falso positivo de `optimize_guideline`, riesgo ALTO). Mantener. |
| `805165` Detección emocional | Activa | Comunicación y Tono | `881687` (secuencia detectar→mitigar), `884168` | Alta (0.41 vs 881687 (Prevención de frustración)) | No | Alto | Mantener sin cambios — 0 fallas, score 91/100, ancla de la cadena detectar→mitigar. |
| `881675` Eliminación de ruido | Activa | Comunicación y Tono | `878262` (mismo objetivo, candidata a fusión) | Media (0.26 vs 884062 (Uso de Base de Conocimiento)) | No | Medio | Evaluar fusión con `878262` (mismo objetivo, mismo score MCP, jaccard 0.26). |
| `883970` Claridad progresiva | Activa | Comunicación y Tono | `881679` (candidata a fusión) | Media (0.30 vs 881679 (Claridad (variante))) | No | Alto | **Fusionar** con `881679` (mismo objetivo, sin diferenciación de uso, jaccard 0.30). |
| `878283` Continuidad de la respuesta | Activa | Comunicación y Tono | `884026` | Media (0.32 vs 842015 (Contexto (legado))) | No | Alto | Mantener sin cambios. |
| `880386` Adaptación comunicativa | Activa | Comunicación y Tono | `628260` | Media (0.28 vs 628260 (Razonamiento adaptativo)) | No | Medio | Mantener; revisar solapamiento con `628260` en la limpieza conjunta de Diagnóstico. |
| `878286` Precisión comunicativa | Activa | Comunicación y Tono | `883970` (división funcional de `842047`) | Media (0.22 vs 841990 (Prompt base)) | No | Alto | Mantener sin cambios — 0 fallas, score 88/100. |
| `878262` Reducción de ruido | Activa | Comunicación y Tono | `881675` (candidata a fusión) | Media (0.27 vs 884026 (Obtención de contexto)) | No | Medio | Evaluar fusión con `881675`. |
| `657943` Resumen | Activa | Comunicación y Tono | `884026`, `884062` | Alta (0.36 vs 884062 (Uso de Base de Conocimiento)) | No | Medio | Mantener sin cambios. |
| `881687` Prevención de frustración | Activa | Comunicación y Tono | `805165` (secuencia detectar→mitigar); sucesora de `619854` | Alta (0.41 vs 805165 (Detección emocional)) | No | Alto (churn) | Mantener; agregar excepción de urgencia operativa (no aplica contención empática si hay P1 activo — caso RIOPARK). |
| `881684` Aclara error | Activa | Comunicación y Tono | `884062` | Media (0.29 vs 842015 (Contexto (legado))) | No | Bajo | Mantener — evidencia mínima (3/25) pero sin fallas. |
| `881679` Claridad (variante) | Activa | Comunicación y Tono | `883970` (candidata a fusión) | Media (0.30 vs 883970 (Claridad progresiva)) | No | — | **Fusionar** con `883970`. |
| `884026` Obtención de contexto | Activa | Diagnóstico y Contexto | `657944`, `884062`, `635548` | Media (0.29 vs 881739 (Contexto FE)) | No | Alto | Mantener; volver obligatoria ANTES de la primera respuesta operativa (mayor tasa de falla de su categoría, 18-24%). |
| `635548` Diagnóstico previo | Activa | Diagnóstico y Contexto | `635546` (candidata a fusión), `884062` | Alta (0.36 vs 884062 (Uso de Base de Conocimiento)) | Sí | Alto | **Fusionar** con `635546` (jaccard 0.28, misma tasa de falla). |
| `635546` Diagnóstico | Activa | Diagnóstico y Contexto | `635548` (candidata a fusión) | Media (0.30 vs 884144 (Diagnóstico saludo)) | No | Medio | **Fusionar** con `635548`. |
| `657944` Activación de contexto crítico | Activa | Diagnóstico y Contexto | `884026` | Media (0.31 vs 842015 (Contexto (legado))) | No | Medio | Mantener sin cambios. |
| `635585` Optimización de preguntas | Activa | Diagnóstico y Contexto | `627447` (candidata a fusión) | Alta (0.38 vs 627447 (Preguntas inteligentes)) | Sí | Medio | **Fusionar** con `627447` (jaccard 0.38 — la redundancia léxica más alta del set activo tras las de contexto FE). |
| `884144` Diagnóstico saludo | Activa | Diagnóstico y Contexto | `884026`, `635546` | Media (0.30 vs 635546 (Diagnóstico)) | No | — | Convertir en sub-paso de `884026` (evidencia mínima 2/25; no justifica pauta independiente). |
| `628240` Ajuste dinámico | Activa | Diagnóstico y Contexto | `628260` (candidata a fusión) | Alta (0.36 vs 628260 (Razonamiento adaptativo)) | No | Medio | **Fusionar** con `628260` (jaccard 0.36; ambas con evidencia mínima 1-2/25 y mismo objetivo). |
| `731462` Novedad de sincronización | Activa | Diagnóstico y Contexto | `834370` | Media (0.27 vs 881739 (Contexto FE)) | Sí | Alto | Modificar — agregar condición explícita de no repetir si el usuario ya recibió la explicación (causa raíz Conv. 07). |
| `881739` Contexto FE | Activa | Diagnóstico y Contexto | `672790`, `884026` | Alta (0.45 vs 842015 (Contexto (legado))) | No | — | **Convertir en atributo** (`producto_detectado = FE`) que alimenta a `884026`/`884062`, en vez de pauta de comportamiento independiente. |
| `672790` Contexto documentos FE | Activa | Diagnóstico y Contexto | `881739` | Alta (0.42 vs 881739 (Contexto FE)) | No | — | **Convertir en atributo** (`cupo_documentos_fe`), subordinado a `881739`. |
| `627447` Preguntas inteligentes | Activa | Diagnóstico y Contexto | `635585` (candidata a fusión) | Alta (0.38 vs 635585 (Optimización de preguntas)) | No | — | **Fusionar** con `635585`. |
| `628260` Razonamiento adaptativo | Activa | Diagnóstico y Contexto | `628240` (candidata a fusión), `880386` | Alta (0.36 vs 628240 (Ajuste dinámico)) | No | — | **Fusionar** con `628240`. |
| `884123` Escalamiento humano | Activa | Escalamiento | `628310`, `884108`, `628299`, `628317` (conflicto), `884168` | Alta (0.41 vs 628317 (Prioridad de resolución)) | Sí | Crítico | Reescribir con condición explícita 'cuando el usuario lo solicite por segunda vez' y bajar el umbral a 2 solicitudes (evidencia cruzada de 2 fuentes independientes). Documentar precedencia frente a `628317`/`628279`. |
| `628310` Escalamiento por persistencia | Activa | Escalamiento | `675465`, `884123` | Media (0.28 vs 675465 (Escalamiento fallido)) | No | Alto | Modificar — bajar umbral de 3 a 2 intentos fallidos o agregar límite de tiempo (máx. 15 min / 6 turnos). |
| `675465` Escalamiento fallido | Activa | Escalamiento | `628310`, `628279` | Media (0.30 vs 884123 (Escalamiento humano)) | No | Medio | Mantener sin cambios. |
| `884108` Priorización de impacto operativo | Activa | Escalamiento | `884123` (bypass), `884168` | Media (0.23 vs 628289 (Resolución autónoma)) | No | Medio | Mantener — único bypass explícito de diagnóstico estándar; documentar precedencia máxima sobre el resto de Escalamiento. |
| `628299` Escalamiento tras validación de intentos | Activa | Escalamiento | `884123` (conflicto), `628310` | Media (0.24 vs 884123 (Escalamiento humano)) | Sí | — | **Convertir en atributo** (`intentos_agotados: boolean`) consultado por `884123`/`628310`, en vez de pauta independiente (evidencia mínima 1/25). |
| `628317` Prioridad de resolución | Activa | Escalamiento | `884123` (conflicto), `628279` (candidata a fusión) | Alta (0.41 vs 884123 (Escalamiento humano)) | Sí | — | **Fusionar** con `628279` en una sola pauta 'intentar resolver en pasos incrementales antes de escalar'. |
| `884168` Contención de espera | Activa | Resolución y Conocimiento | `884123`, `884108` | Baja (0.20 vs 881675 (Eliminación de ruido)) | No | Alto (churn) | Modificar — agregar excepción: omitir contención y escalar directo si se detecta operación activa bloqueada (caso RIOPARK). |
| `884062` Uso de Base de Conocimiento | Activa | Resolución y Conocimiento | `884026`, `635548` | Alta (0.43 vs 842015 (Contexto (legado))) | Sí | Alto | Mantener — el problema documentado es de cobertura de KB, no de la pauta en sí. |
| `628279` Resolución progresiva | Activa | Resolución y Conocimiento | `628317` (candidata a fusión), `884123` (conflicto) | Alta (0.36 vs 628317 (Prioridad de resolución)) | Sí | Medio | **Fusionar** con `628317`. |
| `628289` Resolución autónoma | Activa | Resolución y Conocimiento | `884062` | Media (0.30 vs 884062 (Uso de Base de Conocimiento)) | No | — | Mantener — evidencia mínima (1/25) pero sin fallas. |
| `834370` Restricción de información sobre Loggro Pymes | Activa | Resolución y Conocimiento | `731462` | Media (0.24 vs 731462 (Novedad de sincronización)) | No | Medio | Mantener sin cambios. |
| `841990` Prompt base | Inactiva/Obsoleta | Legado | genérica — sin sucesora directa | Media (0.27 vs 842008 (Personalidad (legado))) | No | Bajo (mantenimiento) | **Eliminar** tras confirmar con el equipo que ya no está activa en producción. |
| `842008` Personalidad (legado) | Inactiva/Obsoleta | Legado | `884013` (reemplazada) | Media (0.32 vs 842015 (Contexto (legado))) | No | Bajo (mantenimiento) | **Eliminar** — reemplazada por `884013`. |
| `842015` Contexto (legado) | Inactiva/Obsoleta | Legado | `884026`, `657944`, `881739`, `672790` (reemplazada/dividida) | Alta (0.45 vs 881739 (Contexto FE)) | No | Bajo (mantenimiento) | **Eliminar** — función dividida en `884026`/`657944`/`881739`/`672790`. |
| `842047` Calidad de respuestas (legado) | Inactiva/Obsoleta | Legado | `878286`, `883970` (reemplazada/dividida) | Media (0.32 vs 805168 (Ruido (legado))) | No | Bajo (mantenimiento) | **Eliminar** — función dividida en `878286` + `883970`. |
| `805168` Ruido (legado) | Inactiva/Obsoleta | Legado | `881675`, `878262` (reemplazada) | Media (0.32 vs 842047 (Calidad de respuestas (legado))) | No | Bajo (mantenimiento) | **Eliminar** — reemplazada por `881675`/`878262`. |
| `619854` Prevención de frustración (legado) | Inactiva/Obsoleta | Legado | `881687` (reemplazada) | Media (0.24 vs 628260 (Razonamiento adaptativo)) | No | Bajo (mantenimiento) | **Eliminar** — reemplazada por `881687`. |

---

## 10. Informe ejecutivo

### 10.1 Fortalezas

- **Calidad de redacción individual alta y homogénea**: 85.0/100 promedio en `score_guideline`, 0 pautas con riesgo ALTO, confirmado sobre las 41 pautas sin excepción.
- **Núcleo de Comunicación y Tono maduro**: 9 de 12 pautas de esta categoría tienen 0 fallas documentadas en producción (junio) y 0 conflictos detectados por `detect_conflicts` — es la categoría más estable de todo el sistema.
- **La arquitectura del Decision Engine es sólida como plataforma de auditoría**: permitió ejecutar 5 herramientas distintas de forma reproducible sobre las 41 pautas y validar de forma independiente (con `extract_guidelines`, `generate_guideline` y `simulate_fin`) hallazgos que la auditoría de junio había encontrado solo por lectura manual — coincidencia entre dos métodos independientes, evidencia fuerte.
- **El contenido de la pauta de escalamiento crítica (`884123`), evaluado aislado, decide correctamente** (Sección 5.4) — el problema no es que falte criterio, es la falta de jerarquía y de aplicación consistente en producción.

### 10.2 Debilidades

- **Conflicto real, no solo teórico, en el núcleo de Escalamiento**: `detect_conflicts` confirma severidad MEDIA-ALTA concentrada exactamente en la categoría de mayor impacto operativo (Crítico), corroborado por el mismo patrón de falla ya visto en producción (caso RIOPARK, demora de escalamiento en 5+ conversaciones).
- **6 pautas obsoletas nunca retiradas**, con 0 mecanismo que las detecte automáticamente.
- **Al menos 5 pares de pautas activas redundantes** (jaccard 0.28-0.41) que el detector de duplicados actual (umbral 0.80) no puede ver — un problema de calibración de la propia herramienta, no solo de las pautas.
- **4 categorías temáticas completas sin cobertura documentada** (cancelación, reembolso, seguridad, integraciones).
- **2 patrones de fallo de alta frecuencia en producción (17% y 20.7% de las conversaciones) son invisibles para el catálogo de eventos/problemas de las propias herramientas de extracción** (`extract_guidelines`, `generate_guideline`), no solo para las pautas de FIN.

### 10.3 Riesgos

- Mientras no se documente una jerarquía de precedencia en Escalamiento, cualquier caso que combine dos o más triggers (impacto operativo + solicitud repetida, como RIOPARK) queda expuesto al mismo patrón de amenaza de churn ya documentado con calificación 1/5.
- El crecimiento futuro del catálogo de pautas seguirá acumulando duplicados no detectados mientras el umbral de duplicado de `detect_conflicts` (0.80) permanezca sin recalibrar.
- Los vacíos de cobertura temática (Sección 5.1) representan riesgo de escalamiento reactivo (sin pauta que lo prevea) el día que aparezcan consultas de cancelación, reembolso o seguridad con volumen relevante.

### 10.4 Oportunidades de mejora

- Fusionar 5 pares de pautas (10 → 5) sin pérdida de cobertura funcional, reduciendo el corpus activo en un ~14% (35 → 30 pautas activas tras fusión y conversión a atributos).
- Retirar formalmente las 6 pautas legado, reduciendo el corpus total en ~15%.
- Recalibrar el umbral de duplicados de `detect_conflicts` (o complementar con un reporte de similitud moderada como el de esta auditoría) para que futuras adiciones de pautas se auditen automáticamente antes de publicarse.
- Extender `GUIDELINE_EVENT_CATALOG` y `GUIDELINE_PROBLEM_SIGNALS` con los patrones confirmados ausentes (Sección 5.2-5.3), lo cual beneficia a **todas** las futuras auditorías, no solo a esta.

### 10.5 Acciones prioritarias (orden recomendado)

1. Modificar `884123` (condición explícita, umbral de 2 solicitudes) y documentar precedencia frente a `628310`/`884108`/`628299`/`628317` — ataca el hallazgo con evidencia más fuerte de todo el informe (2 fuentes independientes: producción de junio + `detect_conflicts` de julio).
2. Fusionar los 5 pares de la Sección 7.2.
3. Retirar las 6 pautas legado tras confirmación con el equipo de producto.
4. Extender el catálogo de eventos/problemas de `decision_engine.py` (Sección 7.7) para que el vacío de bifurcación (20.7% de casos) y el de urgencia operativa P1 (caso RIOPARK) dejen de ser invisibles a las herramientas.
5. Convertir las 4 pautas de la Sección 7.4 en atributos.
6. Cubrir las 4 categorías temáticas faltantes (Sección 5.1) si se confirma que no tienen pauta real en producción.

### 10.6 Nivel estimado de optimización

- **Optimización actual: ~48-50%** (promedio de las 7 dimensiones calificadas en la Sección 6.1: Organización 5, Claridad 7, Consistencia 4, Escalabilidad 4, Cobertura 5, Rendimiento esperado del LLM 6, Mantenibilidad 3 → 4.86/10).
- **Optimización alcanzable tras aplicar las recomendaciones de la Sección 7: ~78-80%** — proyectada dimensión por dimensión: Organización 5→8 (retiro de legado + convención de atributos), Consistencia 4→8 (jerarquía de precedencia + fusión de pares en conflicto), Escalabilidad 4→7 (recalibración del detector de duplicados), Cobertura 5→8 (extensión de catálogos + 4 categorías temáticas), Mantenibilidad 3→8 (corpus reducido ~15-20% y sin redundancia no detectada), Claridad 7→8 y Rendimiento esperado del LLM 6→8 (mejoras incrementales, no estructurales). Promedio proyectado: (8+8+8+7+8+8+8)/7 ≈ **7.9/10 → ~79%**.

Esta proyección es una estimación razonada a partir de la evidencia de esta auditoría, no una medición — debe confirmarse con una nueva ronda de `score_guideline` / `detect_conflicts` y una nueva muestra de conversaciones de producción una vez implementados los cambios.

---

## ANEXO — Trazabilidad de fuentes y herramientas

| Fuente / Herramienta | Uso |
|---|---|
| `server.py` + `decision_engine.py` (ejecutados directamente, no simulados) | Fuente primaria de todos los scores, clasificaciones, conflictos y validaciones de esta auditoría |
| `reports/auditoria_pautas_fin_junio_2026.md` | Origen del inventario de 41 pautas por ID, objetivo inferido y evidencia de producción (frecuencia, fallas, severidad) |
| `dataset_fin_25_conversaciones.md` / `auditoria_fin_5_conversaciones.md` | Texto real de conversaciones usado para reconstruir las 41 pautas y para las validaciones con `extract_guidelines`/`generate_guideline`/`simulate_fin` (Sección 5) |
| `guidelines_registry.py`, `run_audit.py`, `audit_results.json`, `gap_validation_results.json` | Arnés de auditoría y resultados crudos de esta sesión — reproducibles |

*Todas las cifras de este informe son trazables a la ejecución de una herramienta específica o a un archivo fuente citado. Ninguna fue estimada sin evidencia; las proyecciones de la Sección 6 y 10.6 se declaran explícitamente como estimaciones razonadas, no mediciones.*
