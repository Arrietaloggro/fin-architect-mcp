# Auditoría de Arquitectura de Conocimiento — Base de Conocimiento RESTOBAR (Intercom)

**Fecha:** 23 de julio de 2026
**Alcance:** Producto Restobar únicamente — 247 artículos, 27 colecciones (incluye "Sin categoría")
**Método:** Lectura completa del contenido real de los 247 artículos vía `get_article` (MCP Intercom), en 8 lotes ejecutados por subagentes independientes. Ningún hallazgo de este informe está basado en títulos o suposiciones — todos provienen del cuerpo HTML íntegro de cada artículo.

---

## Paso 1 — Inventario y cobertura real

- **Total de artículos Restobar identificados:** 247 (243 publicados vía coincidencia de subdominio `universidad-restobar.loggro.com` + 4 borradores confirmados por `parent_id` compartido o mención explícita de "Restobar" en el título).
- **Cobertura de lectura de contenido:** 247/247 (100%) — se descarta expresamente un primer lote (agente huérfano, ID `ad815693c876ad976`) que fue lanzado por error con IDs inventados; ese resultado **no se usa** en este informe, aunque el propio agente terminó auto-corrigiéndose y leyendo artículos reales, para mantener trazabilidad limpia del lote se excluye por completo y su cobertura queda re-confirmada por los lotes 2 (corregido), 3 y 5, que cubren los mismos artículos.
- **Distribución por estado:** 243 `published`, 4 `draft` (12880772, 12880933, 12880950, 15362978 — ninguno debería ser fuente de respuestas de Fin hasta publicarse).
- **8 lotes de auditoría real**, agrupados por colección: Lote 1 (41 art.), Lote 2 corregido (28), Lote 3 (28), Lote 4 (31), Lote 5 (30), Lote 6 (30), Lote 7 (30), Lote 8 (29).

No se incluye aquí la tabla de 247 filas (una por artículo) por volumen; el detalle artículo-por-artículo con tema, longitud y señales de calidad está documentado íntegramente en las 8 salidas de auditoría de lote, y cada hallazgo de las secciones siguientes cita el ID real y el título real del artículo.

---

## Paso 2 — Redundancias encontradas

| Artículo | Redundancia con | Nivel | Recomendación |
|---|---|---|---|
| 14329651 (Comanda no imprime) | 12922196 (Factura no imprime) | Media (~40%, procedimental) | Mantener ambos, extraer el diagnóstico común de impresora a un artículo base y enlazar desde ambos |
| 13906052 (Comanda automática Windows) | 14062149 (Comanda automática Mac) | Alta (~70%, procedimental) | Reestructurar: un solo artículo "Comanda Automática" con dos secciones SO-específicas, resto común |
| 15351544 (Lo Nuevo Mar-2025) | 13906052 + 14062149 | Media (~30%, resumen) | Mantener ambos — la nota de versión debe enlazar a las guías, no resumirlas |
| 15351936 (Lo Nuevo May-2026) | 15214506 (Foto menú con IA) | Media (~35%, resumen) | Mantener ambos, recortar el resumen de la nota de versión a un enlace |
| 15351936 (Lo Nuevo May-2026) | 15032802 (Carga masiva inventario) | Media (~30%, resumen) | Igual que el anterior |
| 12921607 (Crear producto con ingredientes) | 12922217 (Crear producto sin receta) | Alta (~60%, procedimental) | Fusionar en un solo artículo "Crear producto" con rama condicional con/sin receta |
| 12921607 | 12922137 (Variantes de producto) | Media (~50%) | Reestructurar — extraer campos base comunes a un artículo "Ficha de producto" reutilizable |
| 12921607 | 12921689 (Producto tipo producción) | Media (~40%) | Reestructurar, mismo motivo |
| 14711672 (Alcance integración Costo de lo vendido) | 14724966 (Flujo completo Pymes↔Restobar) | Media (~35%, mismo ejemplo hamburguesa) | Mantener ambos, pero centralizar el ejemplo en un solo artículo referenciado |
| 14712919 (Config. Pymes integración) | 14724966 | Baja (~20%, mismo ejemplo) | Mantener ambos |
| 14724849 (Reglas operativas integración) | 14713263 (Config. Restobar integración) | Alta (~50%, procedimental/conceptual) | Fusionar — son el mismo procedimiento narrado dos veces |
| 14724924 (Beneficios integración) | 14711672 / 14724849 | Media (~40%, conceptual) | Fusionar 14724924 dentro de 14711672 como sección "Beneficios" |
| 14711638 (Guía rápida Costo de lo vendido) | Todo el clúster de 6 artículos anteriores | Total (es solo un índice) | Eliminar o convertir explícitamente en página-índice de colección, no en "guía" |
| 12880834 (Producción general) | 12880821 (Producción porcionada) | Alta (~65-70%) | Fusionar — nunca se explica una diferencia funcional real entre ambos |
| 12880764 (Órdenes de producción panadería) | 12880834 + 12880821 + 12880770 | Alta (~50-55%) | Reestructurar como caso de uso que enlaza al procedimiento base, no lo repite |
| "Agregar ingrediente" (micro-procedimiento) | Repetido en 12880725, 12880919, 12880834, 12880821, 12880764, 12880770 | Alta (6 artículos) | Extraer a un único procedimiento reutilizable enlazado desde los 6 |
| 12881164 (Crear producto para Rappi) | 12880766 (Habilitar producto existente para Rappi) | Media (~30%) | Mantener ambos, reforzar cross-link |
| 12880780 (Factura con proveedor de domicilio) | 12880690 (Factura a domicilio general) | Alta (~65-70%) | Fusionar — 690 es superset de 780 |
| 12880666 (Suscribir negocio con herencia) | 12880617 (Suscribir negocio sin herencia) | Alta (~85%, texto casi idéntico) | Fusionar en un solo artículo con una nota condicional sobre la casilla de herencia |
| "Asociar cliente a factura" (micro-procedimiento) | Repetido en 12880655, 12880716, 12880827, 12880780, 12880690 | Alta (5 artículos) | Extraer a procedimiento único referenciado |
| 12881051 / 12880742 / 12880721 (cursos en video por rol) | Mismos videos de YouTube para temas iguales | Media (conceptual) | Mantener, pero declarar jerarquía clara de cuál "curso" es la fuente autorizada por tema |
| 12880640 (Crear/editar/eliminar caja) | 12880899 (Manejo de multicajas) | Alta (~70%) | Reestructurar — 899 debe enlazar a 640 para creación, no repetirla |
| 12880899 | 12880618 (Apertura de caja) | Media (~40%) | Igual, extraer a enlace |
| 12881334 (QR + link menú digital) | 12880687 (Configurar carta/menú digital) | Media (~50%) | Fusionar la sección de obtención de QR/link dentro de 12880687 |
| 12880738 (Config. integral factura) | 12880672 (Prefijo y número inicial) | Alta (~60%) | Reestructurar — 738 debe enlazar a 672, no duplicar la explicación |
| 12880738 | 12880668 (Propina) | Media (~50%) | Igual |
| 12880738 | 12881188 (Notas de factura) | Alta (~80%, casi total) | Fusionar 12881188 dentro de 12880738 como sección, o eliminarlo |
| 12880799 (Acceso usuarios a mesas) | 12880769 (Acceso productos a mesas) | Media (~60%, plantilla UI compartida) | Mantener ambos — son entidades distintas, pero documentar la plantilla común una sola vez |
| 12922103 (Impresora deja de funcionar) | 12880985 (Instalar POS USB) | Baja (~30%) | Mantener ambos |
| 12880801 (Integrar Rappi) | 12881301 (Integración Rappi guía rápida) | Media (~50%, además ver conflicto) | Reestructurar — 12881301 no aporta procedimiento propio, debería fusionarse en 12880801 |
| 12881080 (Informe Pedidos Internos) | 12880660 (Informe Pedidos de Cortesía) | Alta (~70-80%, con error de copy-paste confirmado) | Fusionar plantilla común, corregir el texto cruzado en 12880660 |
| 12880642 / 12881500 / 12880647 (config. integración Pymes) | Entre sí | Media (~40-50%) | Reestructurar en un solo flujo canónico de configuración (ver además conflicto de prerrequisitos) |
| Los 12 artículos "Informe de X" (Lote 6) | Plantilla estructural compartida | Estructural (esperada, bajo riesgo) | Mantener — documentar la plantilla una vez como estándar editorial, no como duplicación a resolver |
| Los 11 artículos "Estadísticas de X" (Lote 8) | Plantilla estructural compartida | Estructural (esperada, bajo riesgo) | Igual que el anterior |
| 12880730 (Habilitación FE) | 12880992 (Configuraciones clave FE) | Alta (~70%) | Fusionar la sección final de 730 dentro de 992, enlazar en vez de repetir |
| 12880792 (Guía completa FE) | Todo el clúster de Facturación Electrónica (Lote 7) | Media (~40-50%, conceptual) | Mantener como resumen ejecutivo, pero auditar consistencia de detalle contra los artículos fuente |
| 12880879 (Recetas generales) | 12880637 (Recetas porcionadas) | Alta (~90%, estructuralmente casi idéntico) | Fusionar — mismo patrón "general/porcionada" que 12880834/12880821, sin diferencia funcional documentada en ninguno de los dos pares |
| 12880998 (Consumo interno) | 12880767 (Cortesía) | Media (~60%) | Mantener ambos, pero igualar la sección de impacto en inventario (ver vacío) |
| 12880902 (Factura incompleta al imprimir) | 12880720 (Facturas largas al imprimir) | Media (~40%, con mismo video incrustado) | Mantener ambos, diferenciar el video de soporte por artículo |

**Patrón sistémico detectado (cruza 3 lotes):** el par de nombres editoriales **"general" vs. "porcionada"** aparece de forma independiente dos veces en la KB (12880834/12880821 en el Lote 2 corregido, y 12880879/12880637 en el Lote 7) sin que ningún artículo defina jamás la diferencia conceptual real entre ambos términos. Esto sugiere que la distinción podría ser puramente editorial y no funcional en el sistema — alto riesgo de que Fin invente una diferencia que no existe si un usuario pregunta directamente "¿cuál es la diferencia entre producción general y porcionada?".

---

## Paso 3 — Conflictos encontrados

| Artículo A | Artículo B | Conflicto | Severidad | Impacto |
|---|---|---|---|---|
| 12880770 (Crear producto) | 12881100 (Listado de recetas) | "Precio de venta" declarado como "incluye impuestos" en uno y "sin impuestos" en el otro, para el mismo campo del sistema | **Crítica** | Un agente de IA daría respuestas fiscalmente contradictorias sobre si el IVA está incluido en el precio ingresado |
| 12881206 (Pagar suscripción vía Loggro Admin) | 12880650 (Pagar suscripción vía PayU directo) | Describen flujos de pago de suscripción incompatibles entre sí (Loggro Admin vs. ventana en Restobar + PayU); ninguno menciona al otro | **Crítica** | Impacto financiero directo: el agente podría dirigir al cliente al flujo de pago equivocado |
| 12919458 (Crear combo) | 12922113 (Crear combo para Rappi) | Uno indica usar Tipo=Combo; el otro indica explícitamente que Rappi solo permite Tipo=Normal para combos | **Alta** | Instrucciones opuestas ante la misma pregunta "¿cómo creo un combo?" |
| 12880801 (Integrar Rappi) | 12881301 (Integración Rappi guía rápida) | 12880801 describe activación vía Add-on + formulario administrado por Loggro; 12881301 asume autoservicio con credenciales propias | **Alta** | El agente podría decir "reingresa tus credenciales" cuando el proceso real requiere gestión manual de Loggro |
| 12881174 (Crear negocio con plan/pago) | 12880666 + 12880617 (Suscribir negocio sin pago) | Documentan procesos de alta de negocio adicional con y sin paso de pago/plan, sin indicar cuál es el vigente | **Alta** | Confusión sobre si crear un negocio adicional tiene costo inmediato o no |
| 12881578 (Hub errores DIAN) | 12880753 (Error de impuestos DIAN) | El hub enlaza la sección "Error en la asociación de impuestos" al artículo equivocado (dígito de verificación), dejando 12880753 sin ruta de acceso desde el índice | **Alta** | Un usuario que siga el hub para el error de impuestos llega a la solución incorrecta |
| 12880621 (Créditos con integración Pymes) | 12880857 / 12880623 (Verificar sincronización / anulación) | 12880621 no distingue crédito POS de crédito electrónico al indicar dónde verificar en Pymes; los otros dos sí exigen menús distintos según el tipo | **Alta** | El agente enviaría al usuario al menú equivocado de Pymes para verificar una factura electrónica a crédito |
| 12880703 (Estadísticas de Ventas, filtro "Negocio") | 12880681 / 12880837 / 12880841 / 12880816 (otros reportes de Estadísticas) | 703 afirma que solo se puede consultar un negocio a la vez; los otros cuatro afirman que sí existe la opción "todos los negocios" | **Alta** | Respuesta contradictoria y verificable en 4 contra 1 sobre una función multi-sede real |
| 12922196 (Factura no imprime → soporte remoto) | 14330272 (RustDesk) / 12880760 (Chrome Remote Desktop, Lote 8) | Tres artículos recomiendan herramientas de soporte remoto distintas (Chrome Remote Desktop en dos de ellos, RustDesk en el tercero, más reciente) sin nota de reemplazo cruzada | **Media** | Riesgo de recomendar una herramienta de soporte obsoleta o descontinuada |
| 12988394 (Consulta cliente DIAN) | 13921416 (Restricción de permisos al crear cliente) | 13921416 (posterior) introduce una restricción de permisos que 12988394 no refleja | **Media** | Respuesta incompleta sobre por qué un usuario sin permiso no puede completar el flujo descrito en 12988394 |
| 12880642 (Prerrequisitos integración Pymes) | 12881500 (Configurar integración, 8 pasos) | 642 exige el permiso de rol "Integrar con Loggro" como prerrequisito; 1500 nunca lo menciona en sus 8 pasos | **Media** | Un usuario que siga solo 1500 puede fallar por falta de permiso no advertido |
| 12880626 (Corregir error impuestos Pymes) | 12881500 (Paso 6: mapeo de impuestos) | Describen el mismo paso del sistema como "seleccionar tarifa" vs. "mapear impuesto Restobar↔Pymes" | **Media** | Terminología distinta para la misma pantalla, riesgo de instrucción imprecisa |
| 12880687 (Activar menú digital) | 12881368 (Activar menú digital en mesa) | Dos "activaciones" del menú digital descritas por separado, sin aclarar si son secuenciales u opcionales | **Media** | El agente no puede confirmar si ambos pasos son obligatorios para operar |
| 12880998 (Consumo interno, afecta inventario: sí) | 12880767 (Cortesía, no lo aclara) | Mismo tipo de flujo (pedido sin cobro) documentado de forma asimétrica | **Media** | El agente no tiene fuente para confirmar si una cortesía descuenta inventario |
| 12880684 (Producto para Rappi: Inactivo en Restobar) | 12881164 / 12880766 (Producto activo en ambos canales) | No aclara si la regla de "Inactivo en Restobar" aplica solo a toppings o a cualquier producto para Rappi | **Media** | Ambigüedad que puede leerse como instrucción contradictoria sobre el estado del producto |
| 12880899 (Multicajas: add-on con costo) | 12880640 (Crear caja: no menciona costo) | Falta de advertencia consistente sobre el costo de cajas adicionales | **Baja** | Expectativa de costo no comunicada de forma pareja |
| 12880702 (Eliminar cuadres: solo usuario principal) | 12881567 (Reabrir caja: permiso configurable por rol) | Modelos de autorización distintos para dos acciones sensibles sobre cuadres de caja | **Baja/Media** | Generalización incorrecta de "quién puede tocar los cuadres de caja" |
| 12881279 / 12880792 (¿2 horas de espera exacta?) | 12880730 (misma espera, distinta redacción) | Sin conflicto de fondo, pero redacción de "Buscar Resolución" vs. "Buscar resolución3" (typo residual) | **Baja** | Citar el nombre exacto de un botón inexistente en la UI real |
| 12880792 (Certificado digital gestionado automáticamente) | 12880730 (Habilitación FE, no lo menciona) | La guía "oficial" de habilitación nunca confirma ni contradice la afirmación de 792 sobre el certificado | **Baja** | Afirmación sin respaldo verificable dentro de la propia KB |
| 12880992 / 12880730 / 12880790 (rutas de menú de Configuración para FE) | Entre sí | Nombres de ruta ligeramente distintos ("Facturación Electrónica" vs. "Factura Electrónica" vs. "Información del negocio") | **Baja** | Un agente no puede confirmar si son la misma pantalla o pantallas distintas |

---

## Paso 4 — Ambigüedades

| Artículo | Problema | Riesgo | Recomendación |
|---|---|---|---|
| 12921705 (Configuración integral) | El índice dice "Suscribir Herencia"; la sección real dice "Solicitar Herencia" | Fin no vincula la búsqueda de "suscribir herencia" con la función real | Unificar el nombre de la función en todo el artículo |
| 15070483 (Módulo de Reservas) | El permiso "Configurar Reservas:" queda sin descripción, a diferencia de todos los demás permisos listados | Fin no puede explicar qué controla ese permiso específico | Completar la descripción faltante |
| 14628580 / 14628918 | "Arqueo de caja" y "cuadre de caja" se usan como sinónimos entre artículos que tratan aspectos distintos | Confusión sobre cuál artículo responde una pregunta de caja | Unificar terminología o aclarar explícitamente que son conceptos distintos |
| 14712919 (Integración Pymes) | Cuenta contable de ejemplo "14350510" repetida varias veces de forma muy concreta pese a aclarar que "debe ser definida por el contador" | Riesgo de que Fin cite el número como valor por defecto correcto | Sustituir por un placeholder claramente no numérico (`[código de cuenta]`) |
| 12880821 (Producción porcionada) | El paso "crear el producto final" no da instrucciones concretas ("proceso adicional dentro del sistema") | Fin no puede completar la respuesta a la pregunta obvia de siguiente paso | Documentar el paso faltante |
| 12880770 (Crear producto) | Enlace roto `href="https://cómo crear un producto"` | Navegación rota para el usuario y para cualquier crawler de contenido | Corregir el enlace |
| 12880684 (Producto Rappi) | Enlace con slug incorrecto hacia el artículo de envío de menú | Enlace muerto (probable 404) | Corregir slug |
| 12880741 (Permiso editar cantidad en pedidos) | Usa "suele encontrarse deshabilitado" en vez de una afirmación categórica | Fin no puede responder con certeza el estado por defecto | Reemplazar por afirmación categórica verificada |
| 12881213 / 12880985 (Impresoras Android/Windows) | Ambos enlazan al mismo artículo de instalación en Mac como "siguiente paso" | Fin podría recomendar instrucciones de Mac a un usuario de Android o Windows | Corregir referencias cruzadas |
| 12881301 (Integración Rappi rápida) | Slug de enlace a 12880801 no coincide con el slug real | Enlace roto | Corregir slug |
| 12880655 (Asociar cliente a factura) | Menciona "campos requeridos para facturación" sin especificarlos ni enlazarlos | Fin no puede responder qué datos son obligatorios | Enlazar o completar la lista de campos |
| 12880755 (Pagar factura a crédito por proveedor de domicilio) | No aclara si el pago es del negocio al proveedor o del cliente al negocio | Fin podría confundir la dirección del pago con 12880778 (cobro a crédito de clientes) | Reescribir el título/introducción para eliminar la ambigüedad de dirección |
| Terminología "usuario principal" / "administrador principal" | Usados indistintamente en distintos artículos de permisos (12880701, 12880620, 12880636, 12881206) | Riesgo de que Fin trate estos términos como roles distintos | Definir el rol una sola vez y enlazarlo desde cada artículo |
| 12880837 / (varios) | "Proveedor" se usa para proveedor de domicilio (plataforma externa) y para proveedor de inventario/compras sin distinción explícita entre colecciones | Fin puede confundir "cómo creo un proveedor" con gestión de plataformas de delivery | Diferenciar terminológicamente ("proveedor de domicilio" vs. "proveedor de inventario") en todos los artículos |
| 12880671 (Ventas por Vendedor) | La misma función se nombra "Ventas por Vendedor", "Ventas por usuario" y "Ventas por Usuario" dentro del mismo artículo | Fin puede no vincular una pregunta sobre "vendedores" con este reporte si busca por "usuario" | Unificar el nombre en todo el artículo |
| 12880703 (Estadísticas de Ventas) | FAQ "¿incluye facturas anuladas?" responde "depende de tu configuración, consulta con tu administrador" | Respuesta no resuelta, inútil para un agente automatizado | Documentar explícitamente el comportamiento por defecto |
| 12880950 (draft, no imprime comanda) | Usa "PirPosPrint"/"PirPos Server" sin definir ninguno de los dos términos | Fin no puede explicar qué es cada componente | Definir los términos o enlazar a un glosario |
| 12881538 (Factura electrónica) | El cuerpo dice que el correo del cliente "es requerido"; el FAQ del mismo artículo dice que "puede no ser obligatorio" | Inconsistencia interna en el mismo artículo sobre si el dato es obligatorio | Unificar la respuesta dentro del propio artículo |
| 12880744 / 12880833 (impresión de facturas largas/cortas — Lote 8) | El artículo de "factura incompleta" y el de "factura larga" comparten el mismo video de YouTube pese a tratar síntomas distintos | Confusión sobre cuál video corresponde a cuál problema | Usar videos diferenciados por síntoma |
| 12880844 (No puedo abrir caja, Caso 3) | Atribuye el bloqueo a "poco espacio de almacenamiento" sin explicar el mecanismo causal | Fin repetiría una explicación técnica que no puede justificar ante el usuario | Documentar la causa real o eliminar la hipótesis no verificada |

---

## Paso 5 — Vacíos de información (priorizados)

| Tema | Prioridad | Impacto |
|---|---|---|
| Certificado digital DIAN — gestión, generación y solicitud | **Alta** | Cubierto solo por un artículo vacío en borrador (12880772) y uno muy escueto (12880719); ningún artículo publicado explica cómo solicitar/generar un certificado digital nuevo — tema fiscal de alta sensibilidad |
| Diferencia conceptual real entre "producción general" y "producción porcionada" | **Alta** | Patrón repetido en 2 pares de artículos (Lote 2 y Lote 7) sin definición en ningún lado; alto riesgo de que Fin invente una diferencia inexistente |
| Editar un medio de pago existente | **Media** | 12880884 solo cubre crear/eliminar; no hay procedimiento de edición documentado |
| Ingreso/configuración de credenciales de Rappi Aliados dentro de Restobar | **Alta** | 12881301 asume que el usuario ya tiene credenciales ingresadas, pero ningún artículo explica cómo/dónde se ingresan |
| Cancelar/anular un pedido sin usar mesas (mostrador) | **Media** | Solo existe el procedimiento para pedidos en mesa (12880797); no hay equivalente documentado para negocios sin mesas, pese a que sí existen artículos duales para otros flujos (consumo interno, cortesía) |
| Reconciliación en Pymes cuando se elimina un movimiento en Restobar sin notificación | **Media** | 14724849 reconoce el problema pero no ofrece ninguna acción concreta de corrección |
| Impacto en inventario de un pedido de cortesía | **Media** | 12880998 (consumo interno) sí lo aclara explícitamente; su artículo gemelo 12880767 (cortesía) no, dejando el caso sin fuente |
| Anulación de factura electrónica sin integración contable (Siigo/Pymes) | **Media** | Los artículos de anulación (12880700, 12880623) asumen una integración activa; no existe una guía base para un negocio sin ninguna integración contable |
| Causas reales de fallo al habilitar Facturación Electrónica | **Baja/Media** | 12880792 admite que "no siempre es exitosa" pero no enumera causas concretas de fallo |
| Multi-sede en informes de Facturación Electrónica (resoluciones distintas por sede) | **Baja/Media** | Mencionado superficialmente en 12880792 sin procedimiento asociado |
| Transcripción textual de contenido en video puro | **Media** | 12881586 ("Videos Cortos") delega el 100% del contenido instructivo a 3 videos de YouTube sin ninguna transcripción textual — Fin, como agente de texto, no puede citar ni parafrasear esos pasos |
| Seguridad real de la pasarela de pagos (PayU) | **Baja** | 12880933 (borrador) no menciona ninguna medida de seguridad concreta (PCI-DSS, cifrado) más allá de nombrar al proveedor |
| Duración real del período de prueba gratuita | **Baja/Media** | 12881582 nunca declara un número de días; el único dato numérico ("7 días") aparece como ejemplo ilustrativo en un artículo distinto (12880814), con riesgo de citarse como política oficial |
| "Categorías de adicionales", límites mínimos/máximos y obligatoriedad de adicionales de producto | **Media** | Solo existe un artículo (12881195) sobre vincular adicionales a un producto; no hay contenido sobre reglas de negocio más finas del mismo módulo |
| Editar/eliminar un proveedor de domicilio desde escritorio/web | **Baja/Media** | Solo documentado dentro de la guía de app móvil (12922171); no hay equivalente para el flujo de escritorio |

---

## Paso 6 — Evaluación de la arquitectura de conocimiento

**Organización y segmentación.** La KB de Restobar está dividida en 27 colecciones temáticas razonables (Productos, Facturación, Caja, Integraciones, Estadísticas, etc.), pero **41 artículos (~17% del corpus) viven sin colección** (`parent_id: null`), lo que reduce la capacidad de un sistema de recuperación por categoría y obliga a depender casi enteramente de similitud semántica de texto libre.

**Especificidad y plantillas repetidas.** Dos familias completas de artículos — los 12 "Informe de X" (Contabilidad/Estadísticas) y los 11 "Estadísticas de X" — comparten una plantilla estructural casi idéntica (acceso al módulo → filtros → tabla de campos → exportar → troubleshooting). Esto **no es negativo en sí mismo** (cada uno resuelve una necesidad de reporte distinta y real), pero sí crea un riesgo de que Fin generalice detalles de un reporte a otro si no distingue con precisión de cuál pregunta el usuario — confirmado como riesgo real por el conflicto encontrado sobre el filtro "todos los negocios" (Paso 3).

**Duplicación innecesaria — el problema más extendido.** El hallazgo más consistente a lo largo de los 8 lotes es la **duplicación procedimental parcial**: micro-procedimientos idénticos (agregar ingrediente, asociar cliente, crear caja, configurar prefijo de factura, obtener QR de menú digital) re-explicados palabra por palabra en 3 a 6 artículos distintos en vez de vivir en un único lugar canónico y enlazado. Esto no solo es redundancia de contenido: es una **carga de mantenimiento estructural** — cualquier cambio de UI obliga a editar simultáneamente todos los artículos que repiten el procedimiento, y el historial real (enlaces rotos por renombres, secciones desactualizadas en un artículo pero no en su gemelo) confirma que ese mantenimiento sincronizado **no está ocurriendo hoy**.

**Preparación para RAG / Fin AI.** Tres factores concretos reducen la confiabilidad de una recuperación semántica pura sobre este corpus:
1. **Conflictos de dato verificados** (precio con/sin impuestos, dos flujos de pago de suscripción, filtro multi-negocio) significan que la recuperación por similitud puede traer con la misma probabilidad la versión correcta o la incorrecta de una respuesta.
2. **Enlaces internos rotos o mal dirigidos** (hub de errores DIAN, slugs desactualizados tras renombres) rompen la navegación que un agente podría usar para verificar o ampliar una respuesta.
3. **Contenido en video sin transcripción** (12881586 y, parcialmente, los 4 artículos "Curso para...") es contenido invisible para un agente de texto — representa una fracción no trivial de "cobertura aparente" que en la práctica no es utilizable por Fin.

**Aspectos positivos a preservar.** La mayoría de artículos leídos son claros, están bien estructurados (pasos numerados, FAQ, troubleshooting) y con fechas de actualización recientes (2025-2026); las colecciones de Facturación Electrónica, Integración Siigo e Integración Pymes muestran, en general, buen nivel de detalle técnico y normativo. El patrón de "hub" (por ejemplo, el índice de errores DIAN) es un buen diseño cuando los enlaces están correctos.

---

## Conclusión ejecutiva

**¿Está la Base de Conocimiento de RESTOBAR preparada para que Fin AI genere respuestas consistentes?**
**No de forma plena.** El contenido individual es en general de buena calidad, pero se confirmaron **al menos 3 conflictos de severidad crítica/alta con impacto financiero o fiscal directo** (impuestos incluidos o no en el precio de venta, dos flujos de pago de suscripción incompatibles, y el conflicto Rappi de tipo de producto para combos), más un patrón sistémico de duplicación procedimental sin fuente única de verdad. Un agente de Fin que recupere por similitud semántica pura tiene una probabilidad real de traer la versión desactualizada o contradictoria de una respuesta en estos temas específicos. Fuera de esos puntos concretos, la mayoría del corpus (troubleshooting operativo, guías de uso, informes) es confiable como fuente.

**¿Qué artículos deberían fusionarse?**
Los pares/clústeres de mayor solapamiento confirmado: (12880834+12880821), (12880879+12880637) — mismo patrón "general/porcionada" sin diferencia documentada en ninguno de los dos casos; (12880666+12880617); (12880780→12880690); (14724849+14713263); (12880738 absorbiendo a 12881188, y parcialmente a 12880672/12880668); (12880730+12880992); (12881080+12880660, corrigiendo antes el error de copy-paste); (12880801+12881301).

**¿Qué artículos deberían dividirse?**
12921705 (mezcla 8 subsecciones de configuración distintas bajo un solo artículo extenso); 12881324 (mezcla 3 subtemas de selección de productos); 12880738 (es un "todo en uno" de configuración de factura que ya duplica 3 artículos dedicados — dividir en secciones enlazadas en vez de repetir contenido); 14711638 (convertir de "guía" a página-índice explícita de colección, no pretender ser contenido propio).

**¿Qué conflictos deberían resolverse primero?**
1. Precio de venta con/sin impuestos (12880770 vs. 12881100) — impacto fiscal directo.
2. Flujo de pago de suscripción (12881206 vs. 12880650) — impacto financiero directo y de mayor frecuencia de consulta.
3. Enlace roto en el hub de errores DIAN que desvía el error de impuestos al artículo equivocado (12881578).
4. Filtro "todos los negocios" en Estadísticas (12880703 vs. el resto) — contradicción confirmada en 4 artículos contra 1.
5. Proceso real de integración con Rappi (12880801 vs. 12881301) — dos mecanismos de activación incompatibles.

**¿Cuáles son los tres problemas que más afectan la calidad de las respuestas de Fin AI?**
1. **Conflictos de dato verificados en temas financieros/fiscales de alta frecuencia** (impuestos en el precio, pago de suscripción, verificación de crédito electrónico vs. POS) — el riesgo más grave porque no es ambigüedad de redacción sino información objetivamente contradictoria entre dos fuentes igualmente "oficiales".
2. **Duplicación procedimental sin fuente canónica única**, que multiplica por 3-6 el número de lugares donde un mismo micro-procedimiento puede quedar desactualizado de forma asimétrica (ya confirmado en varios pares: uno actualizado, su gemelo no).
3. **Navegabilidad rota** (enlaces internos con slugs desactualizados, hub de errores mal dirigido, referencias cruzadas a la guía equivocada de instalación de impresora) — reduce la capacidad de un agente de ampliar o verificar una respuesta más allá del artículo recuperado inicialmente.

Todas las conclusiones anteriores están fundamentadas en el contenido real leído de los 247 artículos de Restobar vía el MCP de Intercom; no se ha inferido ni asumido ningún dato no verificado directamente en el cuerpo de un artículo.
