# AUDITORÍA DE PAUTAS DE FIN — VERSIÓN SOLO NOMBRES (JULIO 2026)
### Ejecutada con las herramientas del MCP FIN Architect — sin IDs, GUIDs ni códigos internos

**Generado:** 22 de julio de 2026
**Alcance:** 41 pautas (35 activas + 6 legado/inactivas), referidas exclusivamente por su nombre visible.
**Nota de reproducibilidad:** este informe reutiliza la misma evidencia de herramienta generada en `reports/auditoria_julio_2026_harness/` (ejecución real de `audit_guideline`, `score_guideline`, `classify_guideline`, `optimize_guideline`, `detect_conflicts`, `extract_guidelines`, `generate_guideline`, `simulate_fin` y `decision_engine.jaccard()`/`compute_coverage()` sobre `server.py`/`decision_engine.py`), reformateada para no exponer ningún ID y para seguir la plantilla de pauta redundante solicitada. Ningún score fue recalculado ni cambiado — solo se removieron los identificadores técnicos y se reorganizó la presentación.

---

## Pautas redundantes — ficha detallada

### ────────────────────────────

**Nombre de la pauta:** Claridad progresiva

**Estado:** Activa

**Categoría:** Comunicación y Tono

**Nivel de redundancia:** Medio *(similitud léxica 0.30 — calculada con `decision_engine.jaccard()`, el mismo algoritmo interno de `detect_conflicts`)*

**Pautas relacionadas:** Claridad (variante)

**Problema detectado:** Ambas pautas persiguen el mismo objetivo — estructurar la respuesta con claridad y sin ambigüedad — con redacciones distintas pero sin ninguna diferencia de uso identificable en la evidencia de conversaciones reales disponible.

**Impacto sobre FIN:** Dos reglas activas para el mismo comportamiento aumentan el espacio de contexto que el LLM debe reconciliar en cada turno sin aportar cobertura adicional; en el mejor caso es redundancia neutra, en el peor genera pequeñas variaciones de redacción que el modelo puede interpretar como matices reales donde no los hay.

**Oportunidad de mejora:** Consolidar en una sola instrucción de claridad progresiva que cubra ambos matices de redacción detectados.

**Propuesta de mejora:** *"FIN debe estructurar toda respuesta en pasos claros y progresivos, evitando ambigüedad en las instrucciones entregadas al usuario, de forma que cada paso sea comprensible sin necesitar el paso siguiente."*

**Justificación técnica:** El párrafo propuesto conserva el 100% del objetivo funcional de ambas pautas (progresión + ausencia de ambigüedad) en una sola unidad de instrucción, eliminando la necesidad de que el LLM procese dos reglas semánticamente equivalentes.

**Recomendación:** Fusionar

### ────────────────────────────

**Nombre de la pauta:** Diagnóstico previo

**Estado:** Activa

**Categoría:** Diagnóstico y Contexto

**Nivel de redundancia:** Medio *(jaccard 0.28)*

**Pautas relacionadas:** Diagnóstico

**Problema detectado:** Ambas exigen diagnosticar el problema antes de responder; la auditoría de producción registra la misma tasa de falla para las dos (fallo por ausencia de pregunta inicial), sin que exista un escenario donde una aplique y la otra no.

**Impacto sobre FIN:** Mantener dos reglas de diagnóstico obliga al modelo a decidir cuál invocar en cada caso sin un criterio de diferenciación real, lo que diluye la prioridad de la instrucción de diagnóstico en general — precisamente la categoría con mayor tasa de falla documentada en producción.

**Oportunidad de mejora:** Unificar en una sola pauta de "diagnóstico obligatorio" con una condición de bifurcación explícita incorporada.

**Propuesta de mejora:** *"Antes de proponer cualquier solución o artículo, FIN debe diagnosticar la causa raíz del problema reportado, formulando la pregunta de bifurcación necesaria cuando la intención del usuario no sea inequívoca."*

**Justificación técnica:** Convierte dos reglas parcialmente solapadas en una sola con mayor peso relativo dentro del conjunto de pautas, coherente con el hallazgo de que esta es la categoría de mayor tasa de falla (Sección "Cobertura funcional").

**Recomendación:** Fusionar

### ────────────────────────────

**Nombre de la pauta:** Optimización de preguntas

**Estado:** Activa

**Categoría:** Diagnóstico y Contexto

**Nivel de redundancia:** Alto *(jaccard 0.38 — la redundancia léxica más alta del conjunto activo fuera del grupo de Contexto FE)*

**Pautas relacionadas:** Preguntas inteligentes

**Problema detectado:** Ambas instruyen minimizar preguntas redundantes con información que el usuario ya entregó; no hay evidencia de que sirvan a escenarios distintos.

**Impacto sobre FIN:** Es la redundancia con mayor confirmación cuantitativa del set activo — dos reglas casi idénticas incrementan innecesariamente el volumen de instrucciones que el modelo debe sostener en memoria de contexto para un único comportamiento.

**Oportunidad de mejora:** Fusionar en una sola instrucción de eficiencia en preguntas diagnósticas.

**Propuesta de mejora:** *"FIN debe formular únicamente las preguntas diagnósticas estrictamente necesarias, evitando repetir preguntas sobre información que el usuario ya proporcionó en la conversación."*

**Justificación técnica:** Elimina la duplicidad de mayor magnitud léxica detectada por `decision_engine.jaccard()` sin perder cobertura, ya que ambas instrucciones originales quedan íntegramente representadas.

**Recomendación:** Fusionar

### ────────────────────────────

**Nombre de la pauta:** Ajuste dinámico

**Estado:** Activa

**Categoría:** Diagnóstico y Contexto

**Nivel de redundancia:** Alto *(jaccard 0.36)*

**Pautas relacionadas:** Razonamiento adaptativo

**Problema detectado:** Ambas cubren "adaptar la respuesta según los turnos previos de la conversación"; además, cada una tiene evidencia de uso mínima en producción (una o dos conversaciones), insuficiente para justificar su existencia por separado.

**Impacto sobre FIN:** Dos reglas de adaptación con evidencia mínima y function solapada añaden ruido al conjunto sin beneficio de cobertura demostrado — exactamente el tipo de acumulación silenciosa que un catálogo sin control de duplicados permite.

**Oportunidad de mejora:** Consolidar en una sola pauta de adaptación conversacional y monitorear su desempeño con una muestra más amplia antes de volver a dividirla si aparece evidencia de escenarios distintos.

**Propuesta de mejora:** *"FIN debe ajustar su razonamiento y la resolución propuesta de acuerdo con las respuestas y la retroalimentación del usuario en turnos previos de la misma conversación."*

**Justificación técnica:** Con ambas por separado en un rango de evidencia mínima, la fusión no reduce cobertura observable y sí reduce el número de reglas que compiten por la misma función.

**Recomendación:** Fusionar

### ────────────────────────────

**Nombre de la pauta:** Prioridad de resolución

**Estado:** Activa

**Categoría:** Escalamiento

**Nivel de redundancia:** Alto *(jaccard 0.36 con Resolución progresiva)*

**Pautas relacionadas:** Resolución progresiva

**Problema detectado:** Ambas indican "intentar resolver en pasos incrementales antes de escalar"; además, ambas aparecen simultáneamente como parte del mismo conflicto detectado por `detect_conflicts` contra Escalamiento humano (ver sección Conflictos), lo que agrava el efecto de tener dos reglas redundantes compitiendo a la vez contra una tercera.

**Impacto sobre FIN:** Al competir dos pautas casi idénticas contra la misma condición de escalamiento, se duplica la superficie de ambigüedad de precedencia que el modelo debe resolver en el momento de decidir si escala o continúa intentando resolver.

**Oportunidad de mejora:** Fusionar en una sola pauta de resolución incremental antes de escalar, lo cual también simplifica la resolución del conflicto documentado con Escalamiento humano.

**Propuesta de mejora:** *"Antes de escalar, FIN debe intentar resolver el caso en pasos incrementales de menor a mayor complejidad, salvo que el usuario solicite explícitamente hablar con un agente humano."*

**Justificación técnica:** Reduce de tres a dos el número de reglas involucradas en el conflicto de escalamiento más severo del sistema, facilitando documentar una jerarquía de precedencia clara.

**Recomendación:** Fusionar

### ────────────────────────────

**Nombre de la pauta:** Escalamiento humano

**Estado:** Activa

**Categoría:** Escalamiento

**Nivel de redundancia:** Alto *(jaccard 0.41 — el par más alto de todo el conjunto activo)*

**Pautas relacionadas:** Prioridad de resolución

**Problema detectado:** Además de la redundancia léxica, `detect_conflicts` marca activamente esta combinación como conflicto (severidad media dentro de la categoría Escalamiento): Escalamiento humano ordena escalar sin condición explícita reconocible, mientras Prioridad de resolución indica intentar resolver antes de escalar — dos instrucciones que compiten por el mismo momento de decisión sin una jerarquía documentada.

**Impacto sobre FIN:** Es el hallazgo de mayor severidad de toda la auditoría: coincide con el patrón de fallo de producción de mayor gravedad (demora en escalar pese a solicitud explícita repetida del cliente, con amenaza de cancelación documentada en un caso real). No es solo un problema de redacción — es un riesgo operativo activo.

**Oportunidad de mejora:** No basta con fusionar; se requiere reescribir Escalamiento humano con una condición explícita y documentar su precedencia frente a la pauta de resolución incremental resultante de la fusión anterior.

**Propuesta de mejora:** *"FIN debe escalar a un agente humano de inmediato cuando el usuario lo solicite por segunda vez de forma explícita, sin formular preguntas adicionales previas. Fuera de ese caso, debe agotar un intento de resolución incremental antes de escalar."*

**Justificación técnica:** Introduce la palabra "cuando" con una condición verificable (segunda solicitud explícita), eliminando el patrón "siempre"/"debe escalar" sin condición que `audit_guideline` y `optimize_guideline` marcaron como riesgo alto, y fija explícitamente el orden de precedencia frente a la resolución incremental.

**Recomendación:** Reemplazar

### ────────────────────────────

**Nombre de la pauta:** Contexto FE

**Estado:** Activa

**Categoría:** Diagnóstico y Contexto

**Nivel de redundancia:** Alto *(jaccard 0.42 con Contexto documentos FE)*

**Pautas relacionadas:** Contexto documentos FE

**Problema detectado:** Contexto documentos FE es un caso particular de Contexto FE (cupo de documentos dentro del dominio de facturación electrónica) — no es una redundancia por duplicación accidental, sino una relación jerárquica general/específico que hoy está modelada como dos pautas de comportamiento independientes.

**Impacto sobre FIN:** Modelar una relación general/específico como dos pautas separadas obliga al LLM a razonar sobre cuál aplica primero en vez de simplemente consultar un dato ya resuelto — es una función mejor servida como información estructurada que como instrucción de comportamiento.

**Oportunidad de mejora:** Convertir ambas en un atributo de producto/contexto que las pautas de diagnóstico y resolución puedan consultar directamente, en vez de mantenerlas como pautas de comportamiento activas.

**Propuesta de mejora:** *(no aplica un párrafo de reemplazo — la mejora es estructural, no de redacción)* Definir un atributo de contexto "producto de facturación electrónica detectado" con un sub-valor de "cupo de documentos", consultado por Obtención de contexto y Uso de Base de Conocimiento.

**Justificación técnica:** Elimina la ambigüedad de que dos pautas jerárquicamente relacionadas compitan como reglas de igual nivel, y es coherente con la práctica ya visible en la evidencia de producción, donde varias conversaciones sugieren directamente nuevos atributos en lugar de nuevas pautas.

**Recomendación:** Convertir en atributo

### ────────────────────────────

**Nombre de la pauta:** Personalidad (legado)

**Estado:** Inactiva/Obsoleta

**Categoría:** Legado

**Nivel de redundancia:** Medio *(jaccard 0.31 con Personalidad)*

**Pautas relacionadas:** Personalidad

**Problema detectado:** Cubre exactamente el mismo objetivo que la pauta activa "Personalidad" y solo tiene evidencia de uso en la conversación más antigua disponible — nunca aparece en ninguna de las conversaciones posteriores, lo que indica que fue reemplazada.

**Impacto sobre FIN:** Si esta pauta legado sigue configurada activamente en producción junto con su sucesora, cada turno de conversación se evalúa contra dos instrucciones idénticas en función, consumiendo presupuesto de contexto sin ningún beneficio.

**Oportunidad de mejora:** Confirmar con el equipo si sigue activa en producción y, si es así, retirarla formalmente.

**Propuesta de mejora:** *(no aplica reescritura — la acción es retiro, no fusión de contenido, ya que la sucesora ya cubre el mismo comportamiento).*

**Justificación técnica:** `detect_conflicts` confirma que no hay contradicción entre esta pauta y su sucesora (0 conflictos en la ejecución específica de este par) — la relación es de redundancia pura, por lo que retirarla no elimina ninguna regla de negocio única.

**Recomendación:** Eliminar

### ────────────────────────────

**Nombre de la pauta:** Contexto (legado)

**Estado:** Inactiva/Obsoleta

**Categoría:** Legado

**Nivel de redundancia:** Alto *(jaccard 0.45 con Contexto FE; también comparte vocabulario con Obtención de contexto, Activación de contexto crítico y Contexto documentos FE)*

**Pautas relacionadas:** Obtención de contexto, Activación de contexto crítico, Contexto FE, Contexto documentos FE

**Problema detectado:** Su función genérica ("activar el contexto de la conversación antes de responder") se dividió con el tiempo en cuatro pautas activas más específicas — no tiene una única sucesora, sino que su función quedó repartida.

**Impacto sobre FIN:** Es el caso de mayor redundancia estructural de todo el sistema; si permanece activa, compite de forma difusa contra cuatro reglas más específicas y modernas sin aportar ninguna condición que ellas no cubran ya.

**Oportunidad de mejora:** Retirar formalmente una vez confirmado que las cuatro pautas específicas cubren su función.

**Propuesta de mejora:** *(no aplica — retiro, no reescritura).*

**Justificación técnica:** El valor de similitud más alto de toda la auditoría (0.45) y la ausencia de conflicto detectado frente a sus sucesoras confirman que es redundancia total, no una regla con matiz propio.

**Recomendación:** Eliminar

### ────────────────────────────

**Nombre de la pauta:** Calidad de respuestas (legado)

**Estado:** Inactiva/Obsoleta

**Categoría:** Legado

**Nivel de redundancia:** Medio *(jaccard 0.32 con Ruido (legado); función dividida en Precisión comunicativa + Claridad progresiva)*

**Pautas relacionadas:** Precisión comunicativa, Claridad progresiva

**Problema detectado:** Su función genérica ("respuestas de calidad, precisas y claras") se dividió orgánicamente en dos pautas activas especializadas — una para precisión técnica, otra para estructura progresiva.

**Impacto sobre FIN:** Mantenerla activa junto a sus dos sucesoras triplicaría, sin necesidad, la cantidad de instrucciones relacionadas con calidad de respuesta que el modelo debe reconciliar.

**Oportunidad de mejora:** Confirmar y formalizar en la documentación que esta división ya ocurrió, retirando la pauta legado.

**Propuesta de mejora:** *(no aplica — retiro).*

**Justificación técnica:** La división coincide con la evidencia cronológica (solo aparece en la conversación más antigua) y con el patrón de vocabulario compartido con otra pauta legado de la misma generación, confirmando que pertenece a una versión anterior del sistema de pautas.

**Recomendación:** Eliminar

### ────────────────────────────

**Nombre de la pauta:** Ruido (legado)

**Estado:** Inactiva/Obsoleta

**Categoría:** Legado

**Nivel de redundancia:** Medio *(jaccard 0.32 con Calidad de respuestas (legado))*

**Pautas relacionadas:** Eliminación de ruido, Reducción de ruido

**Problema detectado:** Cubre el mismo objetivo genérico que las dos pautas activas de reducción de ruido comunicacional, sin evidencia de uso posterior a la conversación más antigua.

**Impacto sobre FIN:** Redundancia pura frente a dos pautas activas que ya tienen 0% de fallas documentadas — no aporta cobertura adicional, solo volumen de contexto innecesario.

**Oportunidad de mejora:** Retirar tras confirmación operativa.

**Propuesta de mejora:** *(no aplica — retiro).*

**Justificación técnica:** Coincide con el mismo patrón cronológico y de vocabulario compartido que el resto del grupo legado.

**Recomendación:** Eliminar

### ────────────────────────────

**Nombre de la pauta:** Prevención de frustración (legado)

**Estado:** Inactiva/Obsoleta

**Categoría:** Legado

**Nivel de redundancia:** Medio *(jaccard 0.24 con Razonamiento adaptativo; función real es con Prevención de frustración activa)*

**Pautas relacionadas:** Prevención de frustración

**Problema detectado:** Misma función que su sucesora activa ("prevenir/mitigar la frustración del cliente"), sin evidencia de uso posterior a la conversación más antigua.

**Impacto sobre FIN:** Redundancia pura frente a una pauta activa con score sólido y evidencia de churn asociada — mantenerla no añade cobertura, solo ambigüedad de cuál de las dos aplica.

**Oportunidad de mejora:** Retirar tras confirmación operativa.

**Propuesta de mejora:** *(no aplica — retiro).*

**Justificación técnica:** `detect_conflicts` no encontró contradicción entre esta pauta y su sucesora — confirma redundancia pura, no una regla con condición propia que deba preservarse.

**Recomendación:** Eliminar

### ────────────────────────────

**Nombre de la pauta:** Prompt base

**Estado:** Inactiva/Obsoleta

**Categoría:** Legado

**Nivel de redundancia:** Medio *(jaccard 0.27 con Personalidad (legado); sin sucesora directa identificable)*

**Pautas relacionadas:** Ninguna sucesora directa — su función quedó absorbida por el comportamiento base del sistema.

**Problema detectado:** Es una instrucción genérica de "seguir el prompt base de comportamiento" sin una condición específica; solo tiene evidencia en la conversación más antigua y no vuelve a aparecer.

**Impacto sobre FIN:** Al no tener función diferenciable de las demás pautas ni del comportamiento base del sistema, su sola presencia no aporta señal — es la de menor utilidad marginal de todo el conjunto legado.

**Oportunidad de mejora:** Retirar, ya que no hay evidencia de una función que deba preservarse en otra pauta.

**Propuesta de mejora:** *(no aplica — retiro).*

**Justificación técnica:** Es la única pauta legado sin una sucesora identificable con evidencia de similitud alta — su ausencia de continuidad respalda que fue absorbida por el comportamiento general del sistema, no reemplazada por una regla explícita.

**Recomendación:** Eliminar

---

## Análisis general de la arquitectura

### Inventario de pautas

**Comunicación y Tono (12 activas):** Personalidad · Detección emocional · Eliminación de ruido · Claridad progresiva · Continuidad de la respuesta · Adaptación comunicativa · Precisión comunicativa · Reducción de ruido · Resumen · Prevención de frustración · Aclara error · Claridad (variante)

**Diagnóstico y Contexto (12 activas):** Obtención de contexto · Diagnóstico previo · Diagnóstico · Activación de contexto crítico · Optimización de preguntas · Diagnóstico saludo · Ajuste dinámico · Novedad de sincronización · Contexto FE · Contexto documentos FE · Preguntas inteligentes · Razonamiento adaptativo

**Escalamiento (6 activas):** Escalamiento humano · Escalamiento por persistencia · Escalamiento fallido · Priorización de impacto operativo · Escalamiento tras validación de intentos · Prioridad de resolución

**Resolución y Conocimiento (5 activas):** Contención de espera · Uso de Base de Conocimiento · Resolución progresiva · Resolución autónoma · Restricción de información sobre Loggro Pymes

**Legado — inactivas (6):** Prompt base · Personalidad (legado) · Contexto (legado) · Calidad de respuestas (legado) · Ruido (legado) · Prevención de frustración (legado)

**Tablas completas por categoría** (estado, score de `score_guideline`, riesgo, prioridad de `classify_guideline` e impacto operativo, todo por nombre):

#### Comunicación y Tono

| Pauta | Estado | Score | Riesgo | Prioridad | Impacto |
|---|---|---|---|---|---|
| Personalidad | Activa | 76/100 | MEDIO | URGENTE | Alto |
| Detección emocional | Activa | 91/100 | BAJO | ALTA | Alto |
| Eliminación de ruido | Activa | 82/100 | MEDIO | NORMAL | Medio |
| Claridad progresiva | Activa | 82/100 | MEDIO | ALTA | Alto |
| Continuidad de la respuesta | Activa | 82/100 | MEDIO | NORMAL | Alto |
| Adaptación comunicativa | Activa | 82/100 | MEDIO | ALTA | Medio |
| Precisión comunicativa | Activa | 88/100 | BAJO | NORMAL | Alto |
| Reducción de ruido | Activa | 85/100 | BAJO | ALTA | Medio |
| Resumen | Activa | 88/100 | BAJO | ALTA | Medio |
| Prevención de frustración | Activa | 85/100 | BAJO | ALTA | Alto (churn) |
| Aclara error | Activa | 90/100 | BAJO | ALTA | Bajo |
| Claridad (variante) | Activa | 82/100 | MEDIO | ALTA | Medio |

#### Diagnóstico y Contexto

| Pauta | Estado | Score | Riesgo | Prioridad | Impacto |
|---|---|---|---|---|---|
| Obtención de contexto | Activa | 85/100 | BAJO | ALTA | Alto |
| Diagnóstico previo | Activa | 91/100 | BAJO | NORMAL | Alto |
| Diagnóstico | Activa | 82/100 | MEDIO | NORMAL | Medio |
| Activación de contexto crítico | Activa | 85/100 | BAJO | MEDIA | Medio |
| Optimización de preguntas | Activa | 82/100 | MEDIO | ALTA | Medio |
| Diagnóstico saludo | Activa | 82/100 | MEDIO | ALTA | Bajo |
| Ajuste dinámico | Activa | 82/100 | MEDIO | ALTA | Medio |
| Novedad de sincronización | Activa | 85/100 | BAJO | ALTA | Alto |
| Contexto FE | Activa | 96/100 | BAJO | ALTA | Medio |
| Contexto documentos FE | Activa | 90/100 | BAJO | ALTA | Bajo |
| Preguntas inteligentes | Activa | 82/100 | MEDIO | ALTA | Bajo |
| Razonamiento adaptativo | Activa | 82/100 | MEDIO | ALTA | Bajo |

#### Escalamiento

| Pauta | Estado | Score | Riesgo | Prioridad | Impacto |
|---|---|---|---|---|---|
| Escalamiento humano | Activa | 79/100 | MEDIO | URGENTE | Crítico |
| Escalamiento por persistencia | Activa | 91/100 | BAJO | URGENTE | Alto |
| Escalamiento fallido | Activa | 91/100 | BAJO | URGENTE | Medio |
| Priorización de impacto operativo | Activa | 91/100 | BAJO | URGENTE | Medio |
| Escalamiento tras validación de intentos | Activa | 85/100 | BAJO | URGENTE | Bajo |
| Prioridad de resolución | Activa | 85/100 | BAJO | URGENTE | Medio |

#### Resolución y Conocimiento

| Pauta | Estado | Score | Riesgo | Prioridad | Impacto |
|---|---|---|---|---|---|
| Contención de espera | Activa | 82/100 | MEDIO | NORMAL | Alto (churn) |
| Uso de Base de Conocimiento | Activa | 91/100 | BAJO | ALTA | Alto |
| Resolución progresiva | Activa | 85/100 | BAJO | URGENTE | Medio |
| Resolución autónoma | Activa | 94/100 | BAJO | URGENTE | Bajo |
| Restricción de información sobre Loggro Pymes | Activa | 82/100 | MEDIO | NORMAL | Medio |

#### Legado

| Pauta | Estado | Score | Riesgo | Prioridad | Impacto |
|---|---|---|---|---|---|
| Prompt base | Inactiva | 79/100 | MEDIO | ALTA | Bajo (mantenimiento) |
| Personalidad (legado) | Inactiva | 82/100 | MEDIO | ALTA | Bajo (mantenimiento) |
| Contexto (legado) | Inactiva | 88/100 | BAJO | ALTA | Bajo (mantenimiento) |
| Calidad de respuestas (legado) | Inactiva | 79/100 | MEDIO | ALTA | Bajo (mantenimiento) |
| Ruido (legado) | Inactiva | 82/100 | MEDIO | ALTA | Bajo (mantenimiento) |
| Prevención de frustración (legado) | Inactiva | 82/100 | MEDIO | MEDIA | Bajo (mantenimiento) |

Resumen cuantitativo (medido con `score_guideline`/`classify_guideline`): score promedio 85.0/100 (35 activas: 85.5, 6 legado: 82.0); riesgo BAJO en 21, MEDIO en 20, ALTO en 0; prioridad ALTA en 23, URGENTE en 9, NORMAL en 7, MEDIA en 2.

---

### Redundancias

`detect_conflicts` solo marca "duplicado" con similitud ≥ 0.80; ejecutado sobre las 35 pautas activas, **ningún par alcanzó ese umbral** — el detector de duplicados, tal como está calibrado, no habría encontrado ninguna de las redundancias reales de este sistema. Por eso se calculó la similitud de Jaccard directamente (`decision_engine.jaccard()`) sobre las 820 combinaciones posibles entre las 41 pautas. Agrupando los resultados:

**Grupo 1 — candidatas a fusión directa (mismo objetivo, sin diferenciación de uso):**
- Claridad progresiva ↔ Claridad (variante)
- Diagnóstico previo ↔ Diagnóstico
- Optimización de preguntas ↔ Preguntas inteligentes
- Ajuste dinámico ↔ Razonamiento adaptativo
- Prioridad de resolución ↔ Resolución progresiva

**Grupo 2 — redundancia con conflicto simultáneo (requiere reescritura, no solo fusión):**
- Escalamiento humano ↔ Prioridad de resolución

**Grupo 3 — relación jerárquica general/específico (candidatas a atributo, no a fusión de texto):**
- Contexto FE ↔ Contexto documentos FE

**Grupo 4 — legado redundante con sucesora activa (candidatas a retiro):**
- Personalidad (legado) → Personalidad
- Contexto (legado) → Obtención de contexto / Activación de contexto crítico / Contexto FE / Contexto documentos FE
- Calidad de respuestas (legado) → Precisión comunicativa / Claridad progresiva
- Ruido (legado) → Eliminación de ruido / Reducción de ruido
- Prevención de frustración (legado) → Prevención de frustración
- Prompt base → sin sucesora directa

**Advertencia metodológica importante:** el par Detección emocional ↔ Prevención de frustración tiene la segunda similitud léxica más alta del conjunto activo (0.41), pero **no es redundante** — forman una secuencia funcional (primero detectar el estado emocional, luego mitigarlo), no una duplicación. Se documenta explícitamente para no fusionarlas por error basándose solo en el número de similitud.

---

### Conflictos

Al ejecutar `detect_conflicts` sobre las 35 pautas activas: **17 conflictos, severidad ALTA**, concentrados en dos patrones:

1. **"Escalar sin condición" vs. "resolver antes de escalar":** Personalidad, Diagnóstico previo, Optimización de preguntas y Escalamiento humano contienen "siempre" o "debe escalar" sin ir acompañadas de "cuando"/"si" — cruzadas contra Diagnóstico previo, Optimización de preguntas, Prioridad de resolución, Uso de Base de Conocimiento y Resolución progresiva, que sí contienen "antes"/"primero"/"intentar".
2. **Contradicción léxica "siempre" vs. "solo si":** Personalidad vs. Novedad de sincronización.

**Al aislar la categoría Escalamiento** (ejecutando `detect_conflicts` solo sobre sus 6 pautas), la herramienta redujo el ruido a **2 conflictos reales, severidad MEDIA**: Escalamiento humano vs. Prioridad de resolución, y Escalamiento tras validación de intentos vs. Prioridad de resolución. Este es el hallazgo con más peso real: **tres pautas de escalamiento están redactadas sin una condición explícita reconocible**, coincidiendo — por una vía de evidencia independiente — con el patrón de fallo de mayor severidad ya documentado en producción real (demora en escalar pese a solicitud explícita repetida, con amenaza de cancelación en un caso real).

**Cómo resolverlo:** (a) reescribir Escalamiento humano con la condición "cuando el usuario lo solicite por segunda vez", (b) fusionar Prioridad de resolución con Resolución progresiva para reducir de tres a dos las reglas que compiten en ese punto de decisión, y (c) documentar explícitamente que Priorización de impacto operativo tiene precedencia máxima (bypass del resto) cuando hay riesgo operativo activo.

El resto de los 17 conflictos brutos (los que involucran a Novedad de sincronización, Uso de Base de Conocimiento y las pautas de preguntas) son en su mayoría **falsos positivos por diseño léxico del detector**: comparan pares de palabras contrastantes sin verificar que ambas pautas compartan el mismo dominio funcional. Se confirmó ejecutando `detect_conflicts` sobre los 5 pares legado↔sucesora, donde el resultado fue **0 conflictos en los 5 pares** — la relación legado es de redundancia pura, no de contradicción.

---

### Cruces entre pautas

Pautas que controlan el mismo comportamiento, reconstruido a partir del orden real de activación documentado en las conversaciones auditadas:

- **Diagnóstico inicial:** Obtención de contexto es prerrequisito de Activación de contexto crítico, Diagnóstico previo/Diagnóstico y Uso de Base de Conocimiento — las cuatro solo funcionan bien si la intención ya fue determinada correctamente.
- **Decisión de escalar:** Escalamiento humano, Escalamiento por persistencia, Priorización de impacto operativo, Escalamiento tras validación de intentos y Prioridad de resolución controlan, cada una desde un ángulo distinto, el mismo momento de decisión (¿resolver o escalar?) — sin jerarquía de precedencia documentada entre ellas, lo cual es el origen del conflicto de la sección anterior.
- **Gestión emocional:** Detección emocional → Prevención de frustración → Contención de espera es una cadena secuencial, no un cruce redundante.
- **Contexto de facturación electrónica:** Contexto FE y Contexto documentos FE controlan la misma familia de comportamiento a distinto nivel de detalle.

---

### Cobertura funcional

**Cobertura temática real** (ejecutando `decision_engine.compute_coverage()` sobre el texto combinado de las 41 pautas contra las categorías de referencia del propio motor de decisión): cubiertas facturación, soporte técnico, configuración, escalamiento, onboarding, reportes y general; **sin cobertura documentada: cancelación, reembolso, seguridad e integraciones**.

**Vacíos de comportamiento validados con herramienta (no solo lectura manual):**
- Se ejecutó `extract_guidelines` sobre conversaciones reales con el patrón "falta de pregunta de bifurcación antes de la primera respuesta" (patrón que, según la evidencia de producción, afecta a más de una de cada cinco conversaciones). **La herramienta no reconoció ningún evento en ninguna de las conversaciones de prueba** — confirma que el catálogo de eventos de la propia herramienta no tiene ninguna señal para este patrón, no solo que falte una pauta.
- Se ejecutó `generate_guideline` sobre un caso real de bloqueo operativo con cliente activo y amenaza explícita de cancelación. La herramienta no reconoció un patrón de fallo específico y cayó en una plantilla genérica que recomienda "verificar solución documentada antes de escalar" — **la recomendación por defecto es contraria** a lo que ese tipo de caso realmente necesita (escalamiento inmediato).
- Como contraprueba, se ejecutó `simulate_fin` sobre ese mismo caso usando solo el texto de Escalamiento humano como guideline disponible: la herramienta decidió "Escalar" con 100% de confianza. Esto confirma que el contenido de la pauta, evaluado de forma aislada, sí es suficiente — el vacío está en la falta de jerarquía de precedencia y en el catálogo de eventos de las herramientas de extracción automática, no en el contenido individual de la pauta.

---

### Rendimiento esperado

| Aspecto | Calificación | Justificación |
|---|---|---|
| **Organización** | 5/10 | Sin esquema de versionado ni ciclo de vida (activa/en revisión/retirada). Las 6 pautas legado siguen documentadas semanas después de ser reemplazadas sin ningún mecanismo que las marque automáticamente. |
| **Claridad** | 7/10 | Score promedio de `score_guideline` de 85/100 con 0% de riesgo alto — a nivel de instrucción individual la redacción es sólida. `audit_guideline` marcó términos absolutos o ausencia de condición explícita en 3 pautas críticas de Escalamiento. |
| **Consistencia** | 4/10 | `detect_conflicts` encontró severidad alta en el conjunto completo y severidad media confirmada dentro de la propia categoría de Escalamiento — la de mayor impacto operativo del sistema. |
| **Escalabilidad** | 4/10 | El umbral de duplicados de `detect_conflicts` (0.80) no detectó ninguna de las redundancias reales (0.28–0.45) — sin recalibrar ese umbral, el catálogo seguirá acumulando duplicados invisibles a medida que crezca. |
| **Cobertura funcional** | 5/10 | 4 de 11 categorías temáticas de referencia sin pauta; los dos patrones de fallo más frecuentes de la evidencia de producción no son reconocibles por el catálogo de eventos actual de las herramientas de extracción. |
| **Mantenibilidad** | 3/10 | 6 pautas obsoletas nunca retiradas; al menos 7 relaciones de redundancia activa (5 fusiones + 1 conflicto + 1 jerárquica) acumuladas sin que ningún proceso automatizado las señalara antes de esta auditoría. |
| **Rendimiento esperado del LLM** | 6/10 | `simulate_fin` ejecuta correctamente una pauta evaluada de forma aislada (100% de confianza en el caso de prueba), pero la falta de jerarquía de precedencia entre las pautas de escalamiento introduce ambigüedad real cuando el modelo debe decidir entre varias reglas aplicables al mismo tiempo. |

**Promedio:** (5+7+4+4+5+3+6) / 7 = **4.86/10 → nivel de optimización actual estimado: ~49%.**

---

### Propuesta de arquitectura

**Fusionar (5 pares → 10 pautas se convierten en 5):**
Claridad progresiva + Claridad (variante) · Diagnóstico previo + Diagnóstico · Optimización de preguntas + Preguntas inteligentes · Ajuste dinámico + Razonamiento adaptativo · Prioridad de resolución + Resolución progresiva.

**Eliminar (6 — tras confirmación de que no están activas en producción):**
Prompt base · Personalidad (legado) · Contexto (legado) · Calidad de respuestas (legado) · Ruido (legado) · Prevención de frustración (legado).

**Dividir:** Ninguna pauta activa muestra evidencia suficiente para justificar una división adicional en este momento.

**Convertir en atributos (4):**
Contexto FE (atributo de producto detectado) · Contexto documentos FE (atributo subordinado, cupo de documentos) · Escalamiento tras validación de intentos (atributo booleano de intentos agotados) · Diagnóstico saludo (sub-paso de Obtención de contexto, no pauta independiente).

**Mantener sin cambios:**
Detección emocional · Continuidad de la respuesta · Adaptación comunicativa · Precisión comunicativa · Resumen · Aclara error · Activación de contexto crítico · Escalamiento fallido · Priorización de impacto operativo · Resolución autónoma · Restricción de información sobre Loggro Pymes · Uso de Base de Conocimiento (el problema documentado en esta última es de cobertura de la base de conocimiento, no de la pauta).

**Reemplazar (reescritura obligatoria, no solo fusión ni retiro):**
Escalamiento humano (condición explícita + precedencia documentada) · Escalamiento por persistencia (bajar umbral de 3 a 2 intentos) · Prevención de frustración (agregar excepción de urgencia operativa) · Contención de espera (agregar excepción para bloqueo operativo activo) · Novedad de sincronización (no repetir si ya se explicó) · Obtención de contexto (volver obligatoria antes de la primera respuesta operativa).

---

### Diagrama de funcionamiento

**8.1 — Flujo de decisión: del mensaje del usuario a la respuesta de FIN**

```mermaid
flowchart TD
    A[Mensaje del usuario] --> B[Detección de intención y emoción]
    B --> C[Determinación de prioridad]
    C --> D{¿Existe pregunta de bifurcación aplicable?}
    D -- "No reconocida — vacío funcional" --> E[FIN asume la intención ⚠️ riesgo de diagnóstico incorrecto]
    D -- Sí --> F[Pregunta de clarificación]
    E --> G[Selección de pautas aplicables]
    F --> G
    G --> H{¿Más de una pauta de Escalamiento aplica a la vez?}
    H -- "Sin jerarquía documentada ⚠️" --> I[Ambigüedad de precedencia]
    H -- No --> J[Evaluación de conflictos]
    I --> J
    J --> K{Decisión final}
    K -- Resolver --> L[Uso de Base de Conocimiento + Resolución incremental]
    K -- Escalar --> M[Contención de espera + Escalamiento humano]
    L --> N[Respuesta de FIN]
    M --> N
```

**8.2 — Arquitectura: dependencias, redundancias, conflictos y precedencia**

```mermaid
flowchart LR
    subgraph COM["Comunicación y Tono"]
        DE["Detección emocional"] -->|secuencia| PF["Prevención de frustración"]
        CP["Claridad progresiva"] -.->|redundancia| CV["Claridad (variante)"]
    end

    subgraph DIAG["Diagnóstico y Contexto"]
        OC["Obtención de contexto"] -->|prerrequisito| DP["Diagnóstico previo"]
        OC -->|prerrequisito| UBC["Uso de Base de Conocimiento"]
        DP -.->|redundancia| DG["Diagnóstico"]
        OP["Optimización de preguntas"] -.->|redundancia| PI["Preguntas inteligentes"]
    end

    subgraph ESC["Escalamiento — mayor riesgo"]
        PIO["Priorización de impacto operativo"] -->|precedencia máxima| EH["Escalamiento humano"]
        EH ==>|CONFLICTO| PR["Prioridad de resolución"]
        EPI["Escalamiento tras validación de intentos"] ==>|CONFLICTO| PR
        PR -.->|redundancia| RP["Resolución progresiva"]
    end

    subgraph LEG["Legado — retirar"]
        L1["Personalidad / Contexto / Calidad de respuestas / Ruido / Prevención de frustración (legado)"]
    end

    L1 -.->|reemplazadas por| DE
    L1 -.->|reemplazadas por| OC

    EH -->|habilita| CE["Contención de espera"]

    style EH fill:#f88,stroke:#900
    style PR fill:#f88,stroke:#900
    style EPI fill:#fc8,stroke:#960
    style L1 fill:#ddd,stroke:#888,stroke-dasharray: 5 5
```

---

### Matriz de interacción

| Nombre de la pauta | Estado | Categoría | Se relaciona con | Nivel de redundancia | Conflictos | Impacto | Recomendación |
|---|---|---|---|---|---|---|---|
| Personalidad | Activa | Comunicación y Tono | Escalamiento humano (mención incidental); sucesora de Personalidad (legado) | Media | Sí | Alto | Reescribir: quitar el absoluto 'siempre'. Mantener. |
| Detección emocional | Activa | Comunicación y Tono | Prevención de frustración (secuencia detectar→mitigar), Contención de espera | Alta | No | Alto | Mantener — 0 fallas, score 91. |
| Eliminación de ruido | Activa | Comunicación y Tono | Reducción de ruido (candidata a fusión) | Media | No | Medio | Evaluar fusión con Reducción de ruido. |
| Claridad progresiva | Activa | Comunicación y Tono | Claridad (variante) (candidata a fusión) | Media | No | Alto | Fusionar con Claridad (variante). |
| Continuidad de la respuesta | Activa | Comunicación y Tono | Obtención de contexto | Media | No | Alto | Mantener sin cambios. |
| Adaptación comunicativa | Activa | Comunicación y Tono | Razonamiento adaptativo | Media | No | Medio | Mantener; revisar solape con Razonamiento adaptativo. |
| Precisión comunicativa | Activa | Comunicación y Tono | Claridad progresiva (división de Calidad de respuestas (legado)) | Media | No | Alto | Mantener — 0 fallas, score 88. |
| Reducción de ruido | Activa | Comunicación y Tono | Eliminación de ruido (candidata a fusión) | Media | No | Medio | Evaluar fusión con Eliminación de ruido. |
| Resumen | Activa | Comunicación y Tono | Obtención de contexto, Uso de Base de Conocimiento | Alta | No | Medio | Mantener sin cambios. |
| Prevención de frustración | Activa | Comunicación y Tono | Detección emocional (secuencia); sucesora de Prevención de frustración (legado) | Alta | No | Alto (churn) | Mantener; agregar excepción de urgencia operativa. |
| Aclara error | Activa | Comunicación y Tono | Uso de Base de Conocimiento | Media | No | Bajo | Mantener — evidencia mínima, sin fallas. |
| Claridad (variante) | Activa | Comunicación y Tono | Claridad progresiva (candidata a fusión) | Media | No | Medio | Fusionar con Claridad progresiva. |
| Obtención de contexto | Activa | Diagnóstico y Contexto | Activación de contexto crítico, Uso de Base de Conocimiento, Diagnóstico previo | Media | No | Alto | Mantener; volver obligatoria antes de la 1ª respuesta. |
| Diagnóstico previo | Activa | Diagnóstico y Contexto | Diagnóstico (candidata a fusión), Uso de Base de Conocimiento | Alta | Sí | Alto | Fusionar con Diagnóstico. |
| Diagnóstico | Activa | Diagnóstico y Contexto | Diagnóstico previo (candidata a fusión) | Media | No | Medio | Fusionar con Diagnóstico previo. |
| Activación de contexto crítico | Activa | Diagnóstico y Contexto | Obtención de contexto | Media | No | Medio | Mantener sin cambios. |
| Optimización de preguntas | Activa | Diagnóstico y Contexto | Preguntas inteligentes (candidata a fusión) | Alta | Sí | Medio | Fusionar con Preguntas inteligentes. |
| Diagnóstico saludo | Activa | Diagnóstico y Contexto | Obtención de contexto, Diagnóstico | Media | No | Bajo | Convertir en sub-paso de Obtención de contexto. |
| Ajuste dinámico | Activa | Diagnóstico y Contexto | Razonamiento adaptativo (candidata a fusión) | Alta | No | Medio | Fusionar con Razonamiento adaptativo. |
| Novedad de sincronización | Activa | Diagnóstico y Contexto | Restricción de información sobre Loggro Pymes | Media | Sí | Alto | Modificar — no repetir si ya se explicó. |
| Contexto FE | Activa | Diagnóstico y Contexto | Contexto documentos FE, Obtención de contexto | Alta | No | Medio | Convertir en atributo (producto detectado = FE). |
| Contexto documentos FE | Activa | Diagnóstico y Contexto | Contexto FE | Alta | No | Bajo | Convertir en atributo, subordinado a Contexto FE. |
| Preguntas inteligentes | Activa | Diagnóstico y Contexto | Optimización de preguntas (candidata a fusión) | Alta | No | Bajo | Fusionar con Optimización de preguntas. |
| Razonamiento adaptativo | Activa | Diagnóstico y Contexto | Ajuste dinámico (candidata a fusión), Adaptación comunicativa | Alta | No | Bajo | Fusionar con Ajuste dinámico. |
| Escalamiento humano | Activa | Escalamiento | Escalamiento por persistencia, Priorización de impacto operativo, Escalamiento tras validación de intentos, Prioridad de resolución (conflicto), Contención de espera | Alta | Sí | Crítico | Reescribir con condición explícita (2ª solicitud) y precedencia documentada. |
| Escalamiento por persistencia | Activa | Escalamiento | Escalamiento fallido, Escalamiento humano | Media | No | Alto | Modificar — bajar umbral de 3 a 2 intentos. |
| Escalamiento fallido | Activa | Escalamiento | Escalamiento por persistencia, Resolución progresiva | Media | No | Medio | Mantener sin cambios. |
| Priorización de impacto operativo | Activa | Escalamiento | Escalamiento humano (bypass), Contención de espera | Media | No | Medio | Mantener — bypass de máxima precedencia. |
| Escalamiento tras validación de intentos | Activa | Escalamiento | Escalamiento humano (conflicto), Escalamiento por persistencia | Media | Sí | Bajo | Convertir en atributo (intentos agotados). |
| Prioridad de resolución | Activa | Escalamiento | Escalamiento humano (conflicto), Resolución progresiva (candidata a fusión) | Alta | Sí | Medio | Fusionar con Resolución progresiva. |
| Contención de espera | Activa | Resolución y Conocimiento | Escalamiento humano, Priorización de impacto operativo | Baja | No | Alto (churn) | Modificar — excepción para bloqueo operativo activo. |
| Uso de Base de Conocimiento | Activa | Resolución y Conocimiento | Obtención de contexto, Diagnóstico previo | Alta | Sí | Alto | Mantener — el problema es de cobertura de KB. |
| Resolución progresiva | Activa | Resolución y Conocimiento | Prioridad de resolución (candidata a fusión), Escalamiento humano (conflicto) | Alta | Sí | Medio | Fusionar con Prioridad de resolución. |
| Resolución autónoma | Activa | Resolución y Conocimiento | Uso de Base de Conocimiento | Media | No | Bajo | Mantener — evidencia mínima, sin fallas. |
| Restricción de información sobre Loggro Pymes | Activa | Resolución y Conocimiento | Novedad de sincronización | Media | No | Medio | Mantener sin cambios. |
| Prompt base | Inactiva | Legado | Genérica — sin sucesora directa | Media | No | Bajo (mantenimiento) | Eliminar tras confirmación. |
| Personalidad (legado) | Inactiva | Legado | Personalidad (reemplazada) | Media | No | Bajo (mantenimiento) | Eliminar — reemplazada por Personalidad. |
| Contexto (legado) | Inactiva | Legado | Obtención de contexto / Activación de contexto crítico / Contexto FE / Contexto documentos FE | Alta | No | Bajo (mantenimiento) | Eliminar — dividida en 4 pautas activas. |
| Calidad de respuestas (legado) | Inactiva | Legado | Precisión comunicativa / Claridad progresiva | Media | No | Bajo (mantenimiento) | Eliminar — dividida en Precisión comunicativa + Claridad progresiva. |
| Ruido (legado) | Inactiva | Legado | Eliminación de ruido / Reducción de ruido | Media | No | Bajo (mantenimiento) | Eliminar — reemplazada. |
| Prevención de frustración (legado) | Inactiva | Legado | Prevención de frustración | Media | No | Bajo (mantenimiento) | Eliminar — reemplazada por Prevención de frustración. |

---

### Informe ejecutivo

**Principales fortalezas:**
- Calidad de redacción individual alta y homogénea (85.0/100 promedio, 0% en riesgo alto medido por `score_guideline`, sobre las 41 pautas sin excepción).
- El núcleo de Comunicación y Tono es la categoría más madura: 9 de sus 12 pautas tienen 0 fallas documentadas en producción y 0 conflictos detectados por `detect_conflicts`.
- Cuando una pauta se evalúa de forma aislada, `simulate_fin` la ejecuta correctamente (100% de confianza en el caso de mayor severidad de la evidencia disponible) — el contenido individual de las pautas es, en general, ejecutable.

**Principales debilidades:**
- Conflicto real (no solo teórico) concentrado exactamente en la categoría de mayor impacto operativo: Escalamiento.
- 6 pautas obsoletas nunca retiradas, sin ningún mecanismo que las detecte automáticamente.
- Al menos 7 relaciones de redundancia entre pautas activas (5 candidatas a fusión directa, 1 con conflicto simultáneo, 1 de tipo jerárquico) invisibles al detector de duplicados actual, calibrado a un umbral demasiado alto.
- 4 categorías temáticas completas sin cobertura documentada.
- Dos de los patrones de fallo más frecuentes en la evidencia de producción son invisibles al catálogo de eventos de las propias herramientas de extracción automática, no solo a las pautas de FIN.

**Riesgos actuales:**
- Mientras no exista una jerarquía de precedencia documentada en Escalamiento, cualquier caso que combine dos o más condiciones de escalamiento al mismo tiempo queda expuesto al mismo patrón de demora y riesgo de cancelación ya documentado en un caso real.
- El catálogo seguirá acumulando redundancias no detectadas mientras el umbral de duplicados del detector de conflictos permanezca sin recalibrar.
- Los vacíos de cobertura temática representan riesgo de escalamiento reactivo el día que aparezca volumen relevante de consultas de cancelación, reembolso o seguridad.

**Oportunidades de mejora:**
- Fusionar 5 pares de pautas redundantes, reduciendo el corpus activo en aproximadamente un 14%.
- Retirar formalmente las 6 pautas legado, reduciendo el corpus total en aproximadamente un 15%.
- Recalibrar el umbral de duplicados del detector de conflictos o complementarlo con un reporte de similitud moderada como el de esta auditoría.
- Extender el catálogo de eventos y de problemas de las herramientas de extracción automática con los dos patrones confirmados ausentes — beneficia a todas las auditorías futuras, no solo a esta.

**Acciones prioritarias:**
1. Reescribir Escalamiento humano con condición explícita y documentar su precedencia frente al resto de las pautas de escalamiento.
2. Fusionar los 5 pares de pautas redundantes identificados.
3. Retirar las 6 pautas legado tras confirmación con el equipo de producto.
4. Extender los catálogos de eventos y problemas de las herramientas de extracción automática.
5. Convertir las 4 pautas candidatas en atributos.
6. Cubrir las 4 categorías temáticas faltantes si se confirma que no existe pauta real en producción para ellas.

**Nivel estimado de optimización actual:** ~49% (promedio de las 7 dimensiones evaluadas: 4.86/10).

**Nivel estimado de optimización alcanzable tras aplicar las recomendaciones:** ~79% (proyección dimensión por dimensión: Organización 5→8, Consistencia 4→8, Escalabilidad 4→7, Cobertura 5→8, Mantenibilidad 3→8, Claridad 7→8, Rendimiento esperado del LLM 6→8 → promedio 7.9/10). Es una estimación razonada a partir de la evidencia de esta auditoría, no una medición — debe confirmarse con una nueva ronda de `score_guideline`/`detect_conflicts` y una nueva muestra de conversaciones de producción una vez implementados los cambios.

---

*Todas las cifras de este informe provienen de la ejecución real de las herramientas del MCP FIN Architect (`server.py`/`decision_engine.py`) sobre el texto reconstruido de las 41 pautas, documentada en `reports/auditoria_arquitectura_pautas_fin_julio_2026.md` y `reports/auditoria_julio_2026_harness/`. Este documento reformatea esa misma evidencia sin exponer ningún identificador técnico.*
