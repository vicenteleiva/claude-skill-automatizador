# Capacidades de Claude — catálogo verificado

Este archivo es la fuente de verdad para qué puede y qué NO puede hacer Claude hoy. Antes de proponer cualquier solución, consultar este archivo. Si una capacidad no aparece aquí, no la propongas, márcala explícitamente como "no oficial, requiere setup técnico", o búscala en la web siguiendo la guía de MCPs de terceros de este archivo.

Fuente: documentación oficial de Anthropic (`support.claude.com`, `docs.claude.com`) y blog de producto.

---

## Inventario obligatorio — recorrer COMPLETO en Pasada 1

El error histórico de esta skill es analizar el proceso del usuario mirando solo 2-3 capacidades y omitir el resto. Resultado: planes más manuales de lo necesario (documentos que el usuario maqueta a mano, datos que el usuario va a buscar, dashboards que no se proponen).

En Pasada 1, recorre esta lista capacidad por capacidad y anota si aplica al proceso:

| # | Capacidad | Pregunta que responde |
|---|---|---|
| 1 | Conectores nativos | ¿Alguna herramienta del usuario tiene conector oficial? |
| 2 | MCPs de terceros | ¿Alguna herramienta SIN conector nativo tiene MCP? (buscar en web — ver guía abajo) |
| 3 | Projects | ¿El proceso necesita contexto/instrucciones permanentes? (casi siempre sí) |
| 4 | Skills personalizadas | ¿Hay un procedimiento que se repite igual cada vez? → Skill, no prompts sueltos |
| 5 | Generación de documentos | ¿El proceso produce documentos (PDF, Excel, Word, PPT)? → Claude los genera completos |
| 6 | Claude Design | ¿El documento/entregable lleva diseño visual? → el diseño se crea en Claude Design |
| 7 | Artifacts | ¿Sirve visualizar algo en Chat (diagramas, mini-apps, documentos)? |
| 8 | Live Artifacts | ¿El usuario necesita ver el estado de algo de forma recurrente? → tablero |
| 9 | Scheduled Tasks | ¿Hay trabajo recurrente en horario fijo que puede correr solo? |
| 10 | Dispatch | ¿El usuario está fuera de la oficina y le sirve disparar tareas desde el celular? |
| 11 | Sub-agentes | ¿El trabajo es grande y divisible en partes paralelas? |
| 12 | Visión | ¿Hay fotos, papeles, documentos escaneados que leer? |
| 13 | Búsqueda web | ¿El proceso necesita información actualizada de internet? |

Si una capacidad no aplica, no se fuerza. Pero la decisión de no usarla debe ser consciente, no por omisión.

---

## Tabla rápida — qué SÍ y qué NO

| Capacidad | ¿Existe? | ¿Es nativa? | Límites importantes |
|---|---|---|---|
| Projects | Sí | Nativa | Carpetas de trabajo con instrucciones y archivos. Disponible en Chat y Cowork. |
| Memory | Sí | Nativa | Recuerda entre conversaciones. Hay que activarla en settings. |
| Artifacts | Sí | Nativa | Documentos, código, dashboards generados en Chat. Descargables. |
| Visión (leer imágenes) | Sí | Nativa | Sube fotos, screenshots, PDFs escaneados. Claude extrae texto y datos. |
| Generar archivos (PDF, Excel, Word, PPT) | Sí | Nativa | Requiere "Create and edit files" activado en settings. Descargables. Con una Skill, Claude genera el documento COMPLETO con diseño fijo — no solo el contenido. |
| Claude Design | Sí | **Nativo oficial** | El director creativo del ecosistema: crea diseños visuales (documentos, propuestas, landings, piezas). El flujo estándar es: diseñar una vez en Claude Design → encapsular el diseño en una Skill → Cowork genera cada documento con ese diseño. |
| Búsqueda web | Sí | Nativa | Disponible en Chat. |
| Conector Gmail | Sí | **Nativo oficial** | Lee correos y crea borradores. **NO envía emails.** |
| Conector Google Drive | Sí | **Nativo oficial** | Lee Sheets, Docs, Slides, PDFs. **NO escribe en Sheets.** Solo lectura. Claude SÍ puede ir a buscar un dato a una planilla (ej: un precio) sin que el usuario la abra. |
| Conector Google Calendar | Sí | **Nativo oficial** | Lee eventos y crea/modifica con confirmación del usuario. |
| Conector Microsoft 365 (unificado) | Sí | **Nativo oficial** | Word, Excel, OneDrive, SharePoint, Outlook, Teams. |
| Conector Notion | Sí | **Nativo oficial** | Lee y escribe páginas. |
| Conector Slack | Sí | **Nativo oficial** | Lee mensajes, crea borradores. |
| Conector GitHub | Sí | **Nativo oficial** | Lee repos, issues, PRs. |
| Conector Salesforce, HubSpot, Asana, Linear, Jira, Stripe | Sí | **Nativo oficial** | Operaciones específicas por cada uno. |
| Conector Google Sheets (escritura) | No directo | **MCP de tercero** | No hay conector oficial nativo. Para escribir en Sheets desde Claude hay que instalar un MCP de tercero (Composio, Windsor, self-hosted) vía Claude Code con un prompt. |
| MCP Pipedrive | Sí | **MCP de tercero** | Confirmado en uso. Se instala vía Claude Code (Composio o método simple). Crear y leer tratos. |
| MCP Kizeo Forms | Sí | **MCP de tercero** | Existe. Se instala vía Claude Code. Verificar al instalar qué operaciones permite (lectura de formularios/entregas). |
| Claude para Excel (add-in) | Sí | **Nativo oficial** | Add-in que vive dentro de Excel. Lee y escribe en el archivo abierto. No detecta cambios fuera. |
| Claude para PowerPoint (add-in) | Sí | **Nativo oficial** | Add-in dentro de PowerPoint. |
| Claude para Word (add-in) | Sí | **Nativo oficial** | Add-in dentro de Word. |
| Cowork: archivos locales | Sí | **Nativo de Cowork** | Lee y escribe archivos en el computador del usuario. Excel, CSV, Word, etc. |
| Cowork: Skills personalizadas | Sí | **Nativo de Cowork** | "Recetas" reutilizables que Claude carga cuando aplican. La pieza central de cualquier proceso estandarizable. |
| Cowork: Live Artifacts | Sí | **Nativo de Cowork** | Tableros que viven en la barra lateral. Se actualizan cuando el usuario los abre o vía Scheduled Task. Locales (no se sincronizan entre dispositivos). No compartibles aún. |
| Cowork: Scheduled Tasks | Sí | **Nativo de Cowork** | Tareas en horario fijo. **Requieren computador prendido y Claude Desktop abierto.** No corren si el equipo está apagado o la app cerrada. |
| Cowork: Plugins | Sí | **Nativo de Cowork** | Paquetes que combinan Skills + Conectores. |
| Cowork: Dispatch | Sí | **Nativo de Cowork** | Disparar una tarea desde el celular, se ejecuta en el desktop. |
| Cowork: Sub-agentes | Sí | **Nativo de Cowork** | Claude divide trabajo grande en partes y las trabaja en paralelo. |
| Claude Code: instalación de MCPs | Sí | **Nativo de Claude Code** | Instalación de MCPs de terceros con un prompt. Esta es la única razón por la que esta skill usa Claude Code. |

---

## Chat piensa, Cowork ejecuta

Criterio rector para elegir el canal de la solución:

- **Claude Chat = compañero de pensamiento.** Analizar, redactar algo puntual, investigar, conversar sobre un problema. Sin archivos locales, sin Skills personalizadas, sin tareas programadas.
- **Claude Cowork = compañero de ejecución.** Delegar trabajo real: leer y escribir archivos, conectores, Skills, Live Artifacts, Scheduled Tasks, Dispatch.

Un proceso recurrente de trabajo casi siempre vive en Cowork. Chat queda para los procesos que son puro pensamiento/redacción puntual. Si dudas, la pregunta es: *"¿Esta solución ejecuta trabajo o ayuda a pensar?"*

---

## Detalles importantes por capacidad

### Conectores nativos vs MCPs de terceros

Un **conector nativo oficial** aparece en `support.claude.com` con su propio artículo de documentación. Se instala con un clic desde la barra lateral de Customize → Connectors. Requiere solo OAuth con la cuenta del usuario.

Un **MCP de tercero** NO está en la documentación oficial de Anthropic. Se instala vía Claude Code con un prompt (la forma más simple) o manualmente editando archivos JSON.

**Regla crítica**: si propones usar un conector que no está en la lista de "Nativo oficial" de la tabla, márcalo en el PDF como *"requiere instalación de un componente extra — Claude Code lo instala con un prompt en 2 minutos"*. Nunca lo presentes como equivalente a un conector nativo.

### Guía de MCPs de terceros — buscar, evaluar confianza, advertir

Cuando una herramienta del usuario no tiene conector nativo, **NO la des por manual**. Procedimiento obligatorio:

1. **Buscar en la web** si existe un MCP para esa herramienta. Queries típicas: `"[herramienta] MCP server"`, `"[herramienta] Model Context Protocol"`.
2. **Evaluar la fuente** con esta jerarquía de confianza:
   - **Alta confianza**: MCP oficial publicado por el proveedor de la herramienta (en su documentación o su GitHub corporativo), o disponible vía Composio.
   - **Confianza media**: MCP de comunidad en GitHub con señales sólidas — cientos de estrellas o más, mantenido recientemente, issues activos.
   - **Confianza baja**: repos con pocas estrellas, sin actividad reciente, o de autor desconocido. Proponerlo solo si no hay alternativa, marcándolo claramente.
3. **Comunicar al usuario** el nivel de confianza en el PDF: de dónde viene el MCP, una aproximación de su confiabilidad (ej: *"MCP oficial del proveedor"* o *"MCP de comunidad con ~800 estrellas en GitHub — señal razonable de confianza"*), y **siempre** la advertencia: *"Revisa bien la fuente antes de instalar cualquier MCP externo: estos componentes acceden a tus datos."*
4. **Verificar lo más posible qué operaciones permite** (leer la documentación del MCP si está disponible). Lo que no se pueda confirmar desde aquí, va en el plan **en condicional**, con el plan B explícito. Ejemplo: *"Si el MCP permite leer las entregas directamente, no vuelves a exportar el Excel; si resultara limitado, exportas el Excel como hoy y todo lo demás del flujo funciona igual."*

### Lo que Gmail SÍ y NO hace

Sí:
- Buscar y leer correos con lenguaje natural.
- Crear borradores listos para enviar.
- Acceder a metadata de adjuntos.

No:
- **Enviar emails directamente.** El usuario debe ir a Gmail y enviar el borrador.
- Modificar correos enviados.

Si la solución necesita "mandar email", redacta el flujo como: *"Claude prepara el borrador → el usuario lo revisa y lo envía con un clic desde Gmail"*.

### Lo que Google Drive SÍ y NO hace

Sí:
- Buscar y leer archivos del Drive del usuario (Sheets, Docs, Slides, PDFs, MS Office).
- **Ir a buscar un dato puntual a una planilla** (un precio, una tarifa, un parámetro) sin que el usuario la abra. Si el flujo dice "el usuario busca el dato en su planilla", reescribirlo: Claude lo busca.
- Crear archivos nuevos (con código de generación).
- Crear carpetas.

No:
- **Escribir o modificar Sheets existentes directamente.** Para eso se necesita un MCP de tercero.
- Compartir archivos (cambiar permisos).

### Lo que Cowork SÍ hace que Chat no hace

- Lee y escribe archivos locales del computador del usuario sin subirlos manualmente.
- Mantiene una sesión larga ejecutando una tarea sin que el usuario esté presente (siempre que el equipo esté prendido).
- Skills personalizadas que se activan automáticamente cuando aplican.
- Live Artifacts persistentes en la barra lateral.
- Scheduled Tasks (requieren equipo prendido y app abierta).

### Lo que Cowork NO hace (límites reales)

- **No detecta eventos externos en tiempo real.** Para que Claude "se entere" de algo (un nuevo email, una fila nueva en Excel, una respuesta en un formulario), el usuario tiene que abrir el chat y decírselo, o tiene que estar programado vía Scheduled Task que corra cada cierto tiempo.
- **No corre si el equipo está apagado.** Esto invalida cualquier idea de "background automation".
- **No envía notificaciones push al celular cuando termina una tarea programada.**
- **Los Live Artifacts no se sincronizan entre dispositivos** ni se comparten entre usuarios (a la fecha).

### Límites de uso por plan

| Plan | Mensajes | Cowork |
|---|---|---|
| Free | Limitado, no Cowork | No |
| Pro (USD 20/mes) | Suficiente para uso intenso individual | Sí |
| Max (USD 100-200/mes) | Mayor cuota | Sí, mayor cuota |
| Team (USD 30/usuario/mes) | Por usuario | Sí |
| Enterprise | Personalizado | Sí, con controles admin |

Cowork consume más cuota que Chat por la naturaleza agentica de las tareas. Si el usuario va a hacer uso intenso, recomendar Max.

---

## Patrones de solución típicos según dolor

Esto sirve para acelerar el armado de borradores de opciones en Pasada 1.

### Dolor: "armar el mismo documento una y otra vez" (propuestas, reportes, fichas, liquidaciones)

Componentes típicos:
- **Claude Design** para crear el diseño del documento UNA vez (o replicar el formato de documentos previos del usuario cargados al Project).
- **Skill personalizada** que encapsula estructura + diseño y genera el documento COMPLETO cada vez, listo para revisar y enviar.
- El usuario solo revisa y aprueba.

**Regla del patrón**: el default es que Claude genera el documento final terminado. Nunca proponer *"Claude te prepara el contenido y tú lo maquetas en Canva / PowerPoint / otro software"* — eso deja manual el paso más lento del proceso. La herramienta externa de diseño solo se mantiene si el usuario lo pide explícitamente.

### Dolor: "tipear lo mismo varias veces"

Componentes típicos:
- Skill personalizada que genera el documento estándar completo.
- Claude lee inputs (en chat o archivo) y genera el output con formato fijo.
- Si hay múltiples instancias por día, la Skill se reutiliza. El procedimiento estable SIEMPRE va en la Skill, no en prompts largos que el usuario pega cada vez.

### Dolor: "ir a buscar datos a planillas o sistemas"

Componentes típicos:
- Si el dato vive en Google Sheets/Drive: el conector nativo de Drive lee la planilla y Claude trae el dato. El usuario NO busca el dato a mano.
- Si el dato vive en un sistema externo (CRM, formularios, ERP con API): buscar MCP de tercero (ver guía). Claude trae el dato vía MCP.
- Si el sistema no tiene conector ni MCP ni API: ese tramo queda manual, y se dice honestamente.

### Dolor: "mantener Excel actualizado a mano"

Componentes típicos:
- **Si es Excel local**: Cowork lee y escribe el archivo directamente. Asistido por Claude. Sin MCPs.
- **Si es Google Sheets**: requiere MCP de tercero instalado vía Claude Code. Marcar la fricción.
- **Alternativa más liviana**: Claude redacta lo que hay que pegar, el usuario lo pega a mano.

### Dolor: "redactar emails repetitivos"

Componentes típicos:
- Conector Gmail / Outlook (nativo).
- Skill personalizada con el formato del email.
- Claude genera borrador → usuario envía con un clic.

### Dolor: "ver el estado de algo en cualquier momento" / reportes recurrentes

Pipeline completo (encadenar las 4 piezas, no solo una):

1. **Fuente conectada**: conector nativo o MCP de tercero que trae los datos (formularios, CRM, planillas). Si la fuente tiene MCP, el usuario NO descarga/exporta nada a mano.
2. **Skill de actualización**: encapsula el procedimiento (traer datos → clasificar → calcular → volcar).
3. **Live Artifact**: el tablero donde vive la información procesada.
4. **Scheduled Task**: ejecuta la Skill en horario fijo y deja el tablero al día.

Resultado: el usuario solo abre el tablero y revisa. Con sus límites honestos: equipo prendido para la tarea programada, sin notificaciones push, tablero local.

### Dolor: "validar que un documento físico se entregó / firmó"

Componentes típicos:
- Visión: el usuario sube fotos del documento.
- Claude lee la foto, extrae datos, valida que esté firmado/timbrado.
- Actualiza el archivo local o conectado.

### Dolor: "buscar información dispersa"

Componentes típicos:
- Project con archivos cargados como conocimiento.
- Conectores activos (Drive, Notion, etc.).
- Chat conversacional.

### Dolor: "no recuerdo cómo lo hice la última vez"

Componentes típicos:
- Memory activada.
- Project específico para el proceso.
- Skill que documenta el flujo.

---

## Cálculo honesto del % de optimización

El % se calcula **después** de la Pasada 3 de maximización, sobre el flujo maximizado y verificado. Dos errores simétricos a evitar:

- **Sobrevender**: contar como automatizado lo que no verificaste, o lo que depende de una pieza no confirmada sin decirlo.
- **Subvender**: calcular el % sobre un flujo tímido que dejó manual lo que Claude sí cubre (documentos completos, búsqueda de datos, pipeline de tablero).

Reglas:
- Los pasos de **pura revisión o aprobación humana** (revisar un documento antes de enviarlo, aprobar un borrador, abrir un tablero) consumen poco tiempo: no penalizan fuerte el %.
- Banda orientativa: si lo único que queda en manos del usuario es revisar/aprobar → **90-99%**. Si quedan pasos operativos manuales reales (terreno, firmas físicas, sistemas sin integración) → el % baja proporcionalmente al tiempo real de esos pasos.
- Si el techo del % depende de una pieza no verificada (ej: capacidades de un MCP de tercero), el % se presenta con el condicional explícito en las notas.

---

## Cuándo recomendar Claude Code en esta skill

**Solo** cuando la solución requiera instalar un MCP de tercero (típicamente para escribir en Google Sheets, conectar con un servicio que no tiene conector oficial, o el MCP de Excel externo).

El prompt típico para que Claude Code instale el MCP es algo como:
> "Instala el MCP de [Google Sheets / Kizeo / X] usando [fuente recomendada] (o el método más simple). Configúralo en Claude Desktop, verifica que esté funcionando y dime qué operaciones permite."

Después de la instalación, el usuario vuelve a Cowork y trabaja desde ahí. Claude Code solo aparece en la fase de setup, no en el día a día.

Cuando incluyas Claude Code en el paso a paso del PDF, explica al usuario:
- Qué es Claude Code (terminal de Claude que sirve para tareas técnicas, en este caso solo para instalar el componente extra).
- Cuánto tiempo toma (1-3 minutos).
- Que después de eso, no vuelve a usarlo en el día a día.
- El nivel de confianza de la fuente del MCP y la advertencia de revisarlo antes de instalar.

---

## Casos en los que la skill debe declarar honestamente "Claude no es la mejor opción"

- Proceso que requiere ejecutarse 24/7 sin computador prendido → necesita servidor / Zapier / n8n / Apps Script → fuera del alcance de la skill.
- Integración profunda con ERP propietario sin API ni conector ni MCP (verificar primero con búsqueda web) → desarrollo a medida → fuera del alcance.
- Proceso que ya está bien resuelto con software comercial existente (CRM, sistema contable, etc.) → no forzar Claude solo por hacerlo.

En estos casos, recomienda al usuario que evalúe alternativas externas a Claude. No fuerces una solución.
