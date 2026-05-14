# Capacidades de Claude — catálogo verificado

Este archivo es la fuente de verdad para qué puede y qué NO puede hacer Claude hoy. Antes de proponer cualquier solución, consultar este archivo. Si una capacidad no aparece aquí, no la propongas o márcala explícitamente como "no oficial, requiere setup técnico".

Fuente: documentación oficial de Anthropic (`support.claude.com`, `docs.claude.com`) y blog de producto.

---

## Tabla rápida — qué SÍ y qué NO

| Capacidad | ¿Existe? | ¿Es nativa? | Límites importantes |
|---|---|---|---|
| Projects | Sí | Nativa | Carpetas de trabajo con instrucciones y archivos. Disponible en Chat y Cowork. |
| Memory | Sí | Nativa | Recuerda entre conversaciones. Hay que activarla en settings. |
| Artifacts | Sí | Nativa | Documentos, código, dashboards generados en Chat. Descargables. |
| Visión (leer imágenes) | Sí | Nativa | Sube fotos, screenshots, PDFs escaneados. Claude extrae texto y datos. |
| Generar archivos (PDF, Excel, Word, PPT) | Sí | Nativa | Requiere "Create and edit files" activado en settings. Descargables. |
| Búsqueda web | Sí | Nativa | Disponible en Chat. |
| Conector Gmail | Sí | **Nativo oficial** | Lee correos y crea borradores. **NO envía emails.** |
| Conector Google Drive | Sí | **Nativo oficial** | Lee Sheets, Docs, Slides, PDFs. **NO escribe en Sheets.** Solo lectura. |
| Conector Google Calendar | Sí | **Nativo oficial** | Lee eventos y crea/modifica con confirmación del usuario. |
| Conector Microsoft 365 (unificado) | Sí | **Nativo oficial** | Word, Excel, OneDrive, SharePoint, Outlook, Teams. |
| Conector Notion | Sí | **Nativo oficial** | Lee y escribe páginas. |
| Conector Slack | Sí | **Nativo oficial** | Lee mensajes, crea borradores. |
| Conector GitHub | Sí | **Nativo oficial** | Lee repos, issues, PRs. |
| Conector Salesforce, HubSpot, Asana, Linear, Jira, Stripe | Sí | **Nativo oficial** | Operaciones específicas por cada uno. |
| Conector Google Sheets (escritura) | No directo | **MCP de tercero** | No hay conector oficial nativo. Para escribir en Sheets desde Claude hay que instalar un MCP de tercero (Composio, Windsor, self-hosted) vía Claude Code con un prompt. |
| Claude para Excel (add-in) | Sí | **Nativo oficial** | Add-in que vive dentro de Excel. Lee y escribe en el archivo abierto. No detecta cambios fuera. |
| Claude para PowerPoint (add-in) | Sí | **Nativo oficial** | Add-in dentro de PowerPoint. |
| Claude para Word (add-in) | Sí | **Nativo oficial** | Add-in dentro de Word. |
| Cowork: archivos locales | Sí | **Nativo de Cowork** | Lee y escribe archivos en el computador del usuario. Excel, CSV, Word, etc. |
| Cowork: Skills personalizadas | Sí | **Nativo de Cowork** | "Recetas" reutilizables que Claude carga cuando aplican. |
| Cowork: Live Artifacts | Sí | **Nativo de Cowork** | Tableros que viven en la barra lateral. Se actualizan cuando el usuario los abre. Locales (no se sincronizan entre dispositivos). No compartibles aún. |
| Cowork: Scheduled Tasks | Sí | **Nativo de Cowork** | Tareas en horario fijo. **Requieren computador prendido y Claude Desktop abierto.** No corren si el equipo está apagado o la app cerrada. |
| Cowork: Plugins | Sí | **Nativo de Cowork** | Paquetes que combinan Skills + Conectores. |
| Cowork: Dispatch | Sí | **Nativo de Cowork** | Disparar una tarea desde el celular, se ejecuta en el desktop. |
| Cowork: Sub-agentes | Sí | **Nativo de Cowork** | Claude divide trabajo grande en partes y las trabaja en paralelo. |
| Claude Code: instalación de MCPs | Sí | **Nativo de Claude Code** | Instalación de MCPs de terceros con un prompt. Esta es la única razón por la que esta skill usa Claude Code. |

---

## Detalles importantes por capacidad

### Conectores nativos vs MCPs de terceros

Un **conector nativo oficial** aparece en `support.claude.com` con su propio artículo de documentación. Se instala con un clic desde la barra lateral de Customize → Connectors. Requiere solo OAuth con la cuenta del usuario.

Un **MCP de tercero** NO está en la documentación oficial de Anthropic. Se instala vía Claude Code con un prompt (la forma más simple) o manualmente editando archivos JSON. Ejemplos: el MCP de Google Sheets, el MCP de Excel externo, MCPs creados por la comunidad.

**Regla crítica**: si propones usar un conector que no está en la lista de "Nativo oficial" de la tabla, márcalo en el PDF como *"requiere instalación de un componente extra — Claude Code lo instala con un prompt en 2 minutos"*. Nunca lo presentes como equivalente a un conector nativo.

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

### Dolor: "tipear lo mismo varias veces"

Componentes típicos:
- Skill personalizada que genera el documento estándar.
- Claude lee inputs (en chat o archivo) y genera el output con formato fijo.
- Si hay múltiples instancias por día, Skill se reutiliza.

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

### Dolor: "ver el estado de algo en cualquier momento"

Componentes típicos:
- Live Artifact que lee de los conectores y muestra dashboard.
- Se actualiza cuando el usuario lo abre.
- Asistido o programado vía Scheduled Task.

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

## Cuándo recomendar Claude Code en esta skill

**Solo** cuando la solución requiera instalar un MCP de tercero (típicamente para escribir en Google Sheets, conectar con un servicio que no tiene conector oficial, o el MCP de Excel externo).

El prompt típico para que Claude Code instale el MCP es algo como:
> "Instala el MCP de [Google Sheets / Excel / X] usando Composio (o el método más simple). Configúralo en Claude Desktop y verifica que esté funcionando."

Después de la instalación, el usuario vuelve a Cowork y trabaja desde ahí. Claude Code solo aparece en la fase de setup, no en el día a día.

Cuando incluyas Claude Code en el paso a paso del PDF, explica al usuario:
- Qué es Claude Code (terminal de Claude que sirve para tareas técnicas, en este caso solo para instalar el componente extra).
- Cuánto tiempo toma (1-3 minutos).
- Que después de eso, no vuelve a usarlo en el día a día.

---

## Casos en los que la skill debe declarar honestamente "Claude no es la mejor opción"

- Proceso que requiere ejecutarse 24/7 sin computador prendido → necesita servidor / Zapier / n8n / Apps Script → fuera del alcance de la skill.
- Integración profunda con ERP propietario sin API ni conector → desarrollo a medida → fuera del alcance.
- Proceso que ya está bien resuelto con software comercial existente (CRM, sistema contable, etc.) → no forzar Claude solo por hacerlo.

En estos casos, recomienda al usuario que evalúe alternativas externas a Claude. No fuerces una solución.
