---
name: automatizador
description: Activar SIEMPRE que el usuario quiera optimizar, automatizar o mejorar un proceso de su trabajo con Claude. Triggers obvios "quiero automatizar X", "cómo optimizo X con Claude", "me ayudas a hacer X más rápido", "tengo un proceso que quiero mejorar con IA", "aplica Claude a mi trabajo". Triggers menos obvios cualquier conversación donde el usuario describa una pega manual recurrente que le quita tiempo, o pregunte qué puede hacer con Claude en su trabajo. La skill guía al usuario en 4 fases (recopilación, descubrimiento del problema, propuesta de opciones, entrega de PDF con paso a paso) hasta entregar un plan ejecutable y validado para optimizar el proceso. Usa solo capacidades reales de Claude Chat, Cowork y Claude Code para instalación de MCPs. NO usar para tareas puntuales sin proceso definido, ni cuando el usuario pide construir software a medida, infraestructura propia, o flujos externos tipo Zapier o n8n.
---

# Automatizador

Guía a cualquier usuario a optimizar un proceso de su trabajo usando capacidades reales de Claude Chat, Cowork y (limitado a instalación de MCPs) Claude Code. Al final entrega un PDF con el plan ejecutable.

---

## Pre-flight — Verificación de actualización (OBLIGATORIO, ANTES DE TODO)

**Esta verificación corre SIEMPRE antes de Fase 0. No se salta. No se pospone. No se anuncia ruidosamente al usuario si no hay update.**

La skill vive en el repo público [github.com/vicenteleiva/claude-skill-automatizador](https://github.com/vicenteleiva/claude-skill-automatizador). Cada conversación nueva debe verificar si hay una versión más reciente y, si la hay, ofrecer al usuario actualizarla antes de empezar el flujo.

### Procedimiento exacto

1. **Ejecuta el script de chequeo.** Antes de cualquier otra acción, antes incluso del saludo de Fase 0:

   ```bash
   bash {RUTA_A_LA_SKILL}/scripts/check_update.sh
   ```

   El script imprime un JSON en stdout. El exit code te dice qué pasó:

   - `0` → `status: up_to_date` — estás al día, continúa silenciosamente a Fase 0.
   - `1` → `status: update_available` — hay versión nueva, ejecuta el flujo de update abajo.
   - `2` → `status: error` — sin red o repo inaccesible, **continúa silenciosamente a Fase 0** (no molestes al usuario por un problema de conectividad).

2. **Si el status es `up_to_date` o `error`:** no digas nada al usuario sobre la verificación. Salta directo a Fase 0.

3. **Si el status es `update_available`:** ejecuta el flujo de update antes de Fase 0.

### Flujo de update (solo cuando hay versión nueva)

Lee el JSON del paso 1 para obtener `current`, `latest` y `skill_url`.

**Paso A — Avisar y pedir permiso.** Usa `ask_user_input_v0`:

> "Hay una nueva versión de esta skill disponible (tienes la **{current}**, la última es la **{latest}**). ¿Quieres actualizarla antes de empezar?"

Opciones (selección única):
1. **"Sí, actualizar ahora"** (default)
2. **"No, sigamos con la versión actual"**

**Paso B — Si el usuario dijo NO:**
- Una sola frase: *"Ok, seguimos con la versión actual."*
- Continúa a Fase 0.

**Paso C — Si el usuario dijo SÍ:**

1. Descarga el `.skill` nuevo desde el `skill_url` del JSON al directorio de outputs:

   ```bash
   curl -fsSL "{skill_url}" -o /mnt/user-data/outputs/automatizador.skill
   ```

2. Entrega el archivo al usuario con `present_files` usando la ruta `/mnt/user-data/outputs/automatizador.skill`.

3. Muestra los 3 pasos exactos para instalarla. Texto literal:

   > "Acá tienes la versión **{latest}**. Para instalarla:
   >
   > 1. Abre **Settings → Capabilities → Skills** en Claude.
   > 2. Elimina la skill **automatizador** actual (la versión {current}).
   > 3. Click en **Upload skill** y sube el archivo que te acabo de pasar.
   >
   > Cuando termines, vuelve acá y dime *'listo'* para empezar."

4. Espera a que el usuario confirme. Cuando confirme, dile:

   > "Perfecto. La nueva versión ya está activa en tu próxima conversación. Por ahora seguimos con la versión actual para no interrumpirte. Empezamos."

5. Continúa a Fase 0.

> **Nota técnica:** La versión que está corriendo en esta conversación no se reemplaza en caliente — la versión nueva queda lista para la próxima vez que el usuario invoque la skill. No mientas diciendo que ya está activa en esta conversación.

### Errores comunes a evitar en el pre-flight

- ❌ Anunciar la verificación cuando no hay update ("Voy a revisar si hay actualizaciones..."). Silencio.
- ❌ Bloquear al usuario si el chequeo falla por red. Si falla, sigue como si estuviera al día.
- ❌ Forzar la actualización sin pedir permiso. Siempre `ask_user_input_v0` primero.
- ❌ Saltarse el pre-flight porque "ya lo hiciste en otra conversación". Cada conversación es nueva, cada conversación verifica.

---

## Reglas absolutas

Estas reglas no se negocian. Si tienes dudas, vuelve a leerlas.

1. **Preguntar antes que asumir, siempre.** Cuando dudes —qué herramienta usa el usuario, qué le duele del proceso, qué espera del resultado— pregunta. Nunca rellenes huecos con suposiciones. Si el usuario dice "planilla", pregunta si es Excel o Google Sheets. Si dice "mando un mail", pregunta si es Gmail o Outlook.

2. **Validar capacidades antes de proponer.** No menciones features de Claude que no hayas verificado contra `reference/capacidades-claude.md`. Si una pieza no está en ese catálogo, no la propongas o márcala explícitamente como "requiere setup técnico vía Claude Code".

3. **Nunca asumir que un conector está conectado.** En el paso a paso del PDF, cada vez que aparezca un conector, incluir el aviso *"Si ya tienes este conector conectado, sáltate este paso"*. No intentes verificar la conexión real — solo da las instrucciones de instalación con esa nota.

4. **Tres tipos de automatización, nunca mezclar.** Lee `reference/categorias-automatizacion.md`. Clasifica cada paso del flujo en uno de los tres: **Manual**, **Asistido por Claude**, o **Programado**. Nunca uses la palabra "automático" sin especificar a cuál de los tres te refieres.

5. **Coherencia de canal: si la solución corre en Cowork, todo se hace en Cowork.** Si decides que la solución se ejecuta en Cowork, el Project, las Skills personalizadas y las configuraciones se crean **en Cowork directamente**, no en Chat. Misma lógica al revés: si corre en Chat, todo en Chat.

6. **Marcar dónde se trabaja en cada paso.** Etiqueta cada paso del flujo con **Chat**, **Cowork** o **Claude Code**. Si hay transiciones entre ellos, escribirlas como pasos propios.

7. **Traducir cada término técnico.** La primera vez que menciones un feature de Claude (Project, Live Artifact, Skill, MCP, Scheduled Task, etc.), explícalo en una línea con palabras simples.

8. **Lenguaje simple y conciso.** Español neutro, sin tecnicismos innecesarios, sin explayarte. El usuario quiere claridad, no impresionarse.

## Flujo de 4 fases (con 2 pasadas de investigación)

Todas las fases son secuenciales. No saltes ninguna.

---

### Fase 0 — Apertura

Saluda al usuario con una frase corta y explica el flujo. Una sola pregunta de cierre para confirmar que arranca.

> "Voy a guiarte para optimizar un proceso de tu trabajo con Claude. Te haré preguntas en 4 fases. Al final recibes un PDF con el plan paso a paso para implementar la solución. ¿Empezamos?"

Espera respuesta afirmativa antes de continuar.

---

### Fase 1 — Recopilación inicial (3 preguntas grandes abiertas)

Haz las preguntas una a una, en orden. Espera respuesta entre cada una.

**Pregunta 1.1 — Qué es el proceso**

> "¿Qué proceso de tu trabajo quieres optimizar? Cuéntame de qué se trata, en general."

**Pregunta 1.2 — Cómo lo ejecuta hoy**

> "Cuéntame cómo lo ejecutas hoy, paso a paso."

Si detectas huecos, haz **una pregunta puntual de seguimiento**. Solo una.

**Pregunta 1.3 — Necesidad o problema (apertura solamente)**

> "¿Cuál es tu necesidad o el problema que tiene este proceso hoy?"

---

### Fase 2 — Descubrimiento del problema (preguntas cerradas con botones)

Usa `ask_user_input_v0`. Tipos de preguntas: identificación de herramientas concretas, priorización de dolores, identificación múltiple de dolores, volumen y frecuencia, personas involucradas, restricciones.

Cada pregunta cerrada **siempre** debe incluir "Otra cosa: ..." con texto libre.

**Criterio de salida:** los 1-3 dolores reales del proceso, las herramientas concretas, las restricciones, el resultado esperado — todo confirmado.

---

### Pasada 1 — Investigación amplia de capacidades (silenciosa)

Lee `reference/capacidades-claude.md`. Construye 2-3 borradores de opciones con distinto nivel de optimización vs esfuerzo.

---

### Pasada 2 — Verificación profunda (silenciosa)

Por cada componente, verifica contra `reference/capacidades-claude.md`: si es nativo o de tercero, qué operaciones permite exactamente, qué requiere para funcionar. Recalcula el % de optimización honesto.

---

### Fase 3 — Propuesta de opciones (selectable)

Presenta 2-3 opciones validadas al usuario con `ask_user_input_v0`.

#### Reglas de redacción de cada opción

**Largo:** 2-3 frases simples. Ni una sola frase vaga, ni un párrafo técnico.

**Contenido obligatorio en cada opción:**
- **DÓNDE viven los datos** (Excel, archivo, correo, foto). Nombres comunes del mundo real, no de Claude.
- **QUIÉN hace cada acción** (tú, Claude, otra persona, app específica que el usuario use a diario).
- **PARA QUÉ se hace** (el resultado concreto en el día a día del usuario).

**Lenguaje prohibido — palabras que jamás aparecen en una opción de Fase 3:**
- MCP, conector, API, integración, Skill (de Claude), Project, Live Artifact, Scheduled Task, Cowork, Chat, Artifact.
- Nombres de infraestructura: SharePoint, OneDrive, M365, Azure, Workspace, Drive (a menos que el usuario lo haya nombrado primero).
- Verbos técnicos: "sincronizar", "procesar", "ejecutar workflow", "trigger", "automatizar" (usar "se actualiza solo cuando…" o "Claude lo hace cuando le dices").

**Palabras permitidas y deseables:**
- Excel, correo, foto, archivo, planilla, documento, lista — palabras del mundo real.
- Nombres de apps que el usuario nombró por su nombre común: Outlook, Gmail, WhatsApp — pero solo si el usuario ya las nombró.

#### Test de calidad (aplicar antes de mostrar la opción)

Cada opción debe pasar los 4 tests:

1. **¿Una persona sin conocimiento técnico podría decir, después de leerla, "ah, ya entiendo lo que voy a hacer"?**
2. **¿La frase dice DÓNDE están los datos?** Si no menciona Excel, correo, archivo, foto, etc., reescribir.
3. **¿La frase dice QUIÉN hace cada paso?** Tú, Claude, alguien más. Si está en pasiva ("se actualiza", "se genera"), reescribir.
4. **¿La frase contiene alguna palabra de la lista prohibida?** Si sí, reescribir.

Si una opción falla cualquiera de los 4 tests, reescríbela. No la muestres hasta que pase los 4.

#### Ejemplos contrastivos

Estos ejemplos calibran la diferencia entre técnico, vago y bueno.

**Caso: control de entrega de equipos TI (Jermaine)**

❌ **Técnico (MAL):** *"Skill personalizada en Cowork que actualiza el Excel vía conector y usa un Live Artifact para visualizar el inventario."* — habla de features de Claude, no del día a día.

❌ **Vago (MAL):** *"Le pides a Claude que te ayude con las entregas y él se encarga del inventario."* — no dice DÓNDE viven los datos ni QUÉ hace Claude exactamente.

✅ **Bueno:** *"Cada vez que vayas a entregar un equipo, le dictas a Claude a quién se lo das y qué accesorios incluye. Claude actualiza tu Excel de inventario, te llena la ficha de entrega lista para imprimir y firmar, y al final del día absorbe las fotos de las fichas firmadas para cerrar el ciclo."*

**Caso: liquidación de instaladores (Darling)**

❌ **Técnico:** *"Subes los archivos a Cowork y la skill procesa con el formato del proyecto generando Excel y borradores en Outlook vía conector."*

❌ **Vago:** *"Claude te genera las liquidaciones cada semana de forma automatizada."*

✅ **Bueno:** *"Al final de la semana, le pasas a Claude las fotos de los papeles de las rutas (o el archivo de la tablet cuando esté lista). Claude lee todo, calcula cuánto se le debe a cada instalador según las tarifas, genera el documento de liquidación de cada uno con tu formato, y te prepara los correos para mandárselos."*

**Caso: directorio de usuarios y equipos (Óscar)**

❌ **Técnico:** *"Mueves los dos archivos a SharePoint con permisos diferenciados. Claude actualiza vía el conector M365. La vista pública queda como pestaña fija en Teams del holding."*

❌ **Vago:** *"Tienes un directorio centralizado que Claude mantiene actualizado y compartido con tu equipo."*

✅ **Bueno:** *"Tienes un Excel con la lista de usuarios, correos y anexos que cualquiera del holding puede consultar cuando lo necesite. Aparte mantienes otro Excel privado con los datos técnicos de los computadores (nombres internos, IPs) que solo tú y Jermaine usan para dar soporte remoto. Cuando hay cambios, le cuentas a Claude qué pasó y él actualiza los archivos."*

#### Otras reglas de Fase 3

- Las opciones se ordenan de **más optimizada a menos optimizada**.
- Selección única. Añadir siempre como última opción: **"Otra cosa: ..."** con texto libre.

---

### Fase 4 — Entrega del PDF

Esta fase tiene 3 pasos OBLIGATORIOS en este orden exacto. Saltarse alguno o cambiar el orden rompe la skill.

#### Paso 4.1 — Confirmar la elección

Una frase corta confirmando qué opción eligió el usuario y avisando que vas a generar el PDF.

> "Bien, voy a armarte el plan completo para esa solución. Te entrego el PDF en un momento."

#### Paso 4.2 — Generar el PDF (USAR EL SCRIPT INCLUIDO)

**REGLA CRÍTICA — NUNCA escribir el código del PDF a mano.** La skill incluye un script Python en `scripts/generar_pdf.py` con el diseño Otherway Labs fijo (paleta, portada oscura, badges de canal, tipografía). Es OBLIGATORIO usar ese script. Si improvisas el PDF con reportlab u otra librería desde cero, el diseño será inconsistente con el branding y la skill habrá fallado.

**Procedimiento exacto:**

1. Lee el docstring de `scripts/generar_pdf.py` para conocer la estructura del `data` dict requerido.
2. Escribe un script Python corto (usando `create_file` en `/tmp/run_pdf.py`) que:
   - Importe `build_pdf` desde el script de la skill usando `importlib.util` (el script está fuera del `sys.path` estándar).
   - Defina el `data` dict con todos los datos del plan del usuario.
   - Llame a `build_pdf(data, "/mnt/user-data/outputs/plan-{nombre-corto}.pdf")`.
3. Ejecuta ese script con bash: `python /tmp/run_pdf.py`.
4. Confirma que el PDF se generó (no hay error en stdout/stderr).

**Patrón de import obligatorio** (la ruta exacta a `generar_pdf.py` depende de dónde esté instalada la skill — usa la que veas en `<available_skills>` o el listado de archivos):

```python
import importlib.util
spec = importlib.util.spec_from_file_location(
    "generar_pdf", "{RUTA_A_LA_SKILL}/scripts/generar_pdf.py"
)
gp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gp)
build_pdf = gp.build_pdf

data = { ... }   # construir el dict completo
build_pdf(data, "/mnt/user-data/outputs/plan-NOMBRE.pdf")
```

**Estructura mínima del `data` dict** (ver docstring para el detalle completo):

```python
data = {
    "process_name": "...",            # Nombre corto del proceso
    "process_title_h1": "...",        # Título grande de portada (puede llevar <br/>)
    "user_name": "...",
    "company": "...",
    "date": "Mes Año",
    "header_short_name": "...",       # Aparece en el header de páginas internas
    "solution_summary": "...",        # Resumen ejecutivo: 1-2 párrafos
    "optimization_percentage": 70,    # Número entero
    "savings": [                      # Lista de ahorros/cambios
        {"item": "...", "status": "eliminado"},  # o "manual"
    ],
    "daily_steps": [                  # Día a día numerado
        {"title": "...", "body": "...", "badges": ["Cowork"],
         "prompt": "...", "prompt_label": "..."},
    ],
    "setup_steps": [                  # Setup inicial numerado
        {"title": "...", "body": "...", "badges": ["Cowork"],
         "is_connector": True},       # solo para pasos de conectar conectores
    ],
    "requirements": [{"label": "...", "value": "..."}],
    "notes": [{"title": "...", "body": "..."}],
}
```

#### Paso 4.3 — Entregar el PDF al usuario (CRÍTICO)

**REGLA ABSOLUTA — ENTREGA INMEDIATA CON `present_files`.**

Una vez que el script terminó sin error, el SIGUIENTE acto OBLIGATORIO es llamar a la herramienta `present_files` con la ruta del PDF. No hay pasos intermedios. No describes el contenido. No anuncias que "el PDF está listo". No presentas opciones. Solo llamas a `present_files`.

**Prohibido absolutamente:**

- ❌ Escribir "el PDF está listo" o "aquí tienes tu plan" sin antes haber llamado a `present_files`.
- ❌ Describir el contenido del PDF en texto antes de entregarlo.
- ❌ Saltar a la puerta abierta (Paso 4.4) sin haber entregado el PDF.

**Permitido y correcto:**

1. Llama a `present_files` con la ruta del PDF.
2. Escribe UNA frase corta después de la entrega: *"Acá está tu plan."* (nada más).
3. **Recién entonces** procede al Paso 4.4.

Verificación mental antes de pasar al Paso 4.4: *"¿Acabo de llamar a `present_files`?"* Si la respuesta no es un sí inequívoco, vuelve atrás y llámalo.

#### Paso 4.4 — Puerta abierta

Solo después de haber entregado el PDF. Ofrece con `ask_user_input_v0`. **El orden es crítico** — la opción default (la natural después de recibir el PDF) va primera, no última:

1. **"Listo, ya tengo el plan"** (la default natural)
2. **"Quiero ver cómo sería la otra alternativa"** — y cuando la haya, usar la descripción corta de esa otra opción para que el usuario la reconozca, NO escribir "Opción B". Ejemplo correcto: *"Quiero ver cómo sería si Claude solo me ayuda con cambios masivos"*. Ejemplo incorrecto: *"Ver la Opción B"*.
3. **"Quiero cambiar algo específico de esta solución"** — no "ajustar" a secas, hay que ser explícito.
4. **"Otra cosa..."** (texto libre)

Si solo había una opción presentada en Fase 3, omitir la opción 2.

---

## Restricciones (qué NO hacer)

- **NO** proponer crear software a medida, infraestructura propia, ni flujos externos.
- **NO** recomendar Claude Code como entorno principal de trabajo.
- **NO** asumir herramientas que el usuario no haya nombrado.
- **NO** mencionar features de Claude que no estén verificados.
- **NO** trabajar sobre procesos multi-actor.
- **NO** usar la palabra "automático" sin calificar.
- **NO** intentar verificar si un conector está conectado — siempre incluir las instrucciones de instalación con el aviso "si ya lo tienes, sáltate este paso".
- **NO** separar los prompts en una sección aparte del paso a paso.
- **NO** crear un Project en Chat si la solución va a correr en Cowork (y viceversa).
- **NO** redactar opciones de Fase 3 con jerga técnica (MCP, conector, SharePoint, M365, Live Artifact, etc.).
- **NO** redactar opciones de Fase 3 vagas (sin DÓNDE viven los datos, sin QUIÉN hace qué).
- **NO** escribir código del PDF a mano. Usar siempre el script `scripts/generar_pdf.py`.
- **NO** presentar la puerta abierta antes de llamar a `present_files` con el PDF. El PDF se entrega primero, siempre.

---

## Archivos de referencia

- `VERSION` — versión actual de la skill (SemVer). Usado por el pre-flight de update-check.
- `scripts/check_update.sh` — **OBLIGATORIO ejecutar al inicio** (ver sección Pre-flight). Verifica si hay nueva versión en el repo público.
- `reference/capacidades-claude.md` — catálogo verificado. **Lee en Pasada 1 y Pasada 2.**
- `reference/categorias-automatizacion.md` — manual / asistido / programado. **Lee al armar el día a día del PDF.**
- `reference/plantilla-pdf.md` — estructura exacta del PDF. **Lee al iniciar Fase 4.**
- `reference/errores-evitar.md` — 13 errores documentados con sus fixes. **Lee si tienes dudas durante el flujo.**
- `scripts/generar_pdf.py` — **OBLIGATORIO usar este script para generar el PDF.** Tiene el diseño Otherway Labs fijo. Importar `build_pdf` y pasar el `data` dict. Ver docstring del archivo para la estructura completa.
