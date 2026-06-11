# Plantilla del PDF

## Diseño: NO LO TOQUES — USA EL SCRIPT

**El diseño visual del PDF está hardcodeado en `scripts/generar_pdf.py`.** Paleta Otherway Labs (crema #F4EFE5, oscuro #1A1D26, accent coral #D85A30), portada oscura, badges de canal por color, tipografía Helvetica, layout de páginas internas.

**Nunca intentes "mejorar" el diseño, cambiar los colores, o reimplementar el PDF con código propio.** El branding tiene que ser consistente entre todos los planes generados. Si improvisas, el plan no parece Otherway Labs y la skill falla.

Solo construyes el `data` dict y llamas a `build_pdf(data, output_path)`.

---

## Estructura del PDF (orden fijo)

El script arma el PDF en este orden. Tu trabajo es llenar el contenido de cada sección:

1. **Portada** — título, usuario, empresa, fecha.
2. **Tu proceso actual** (`current_process`) — cómo es el proceso manual hoy.
3. **Cómo se vería con Claude** (`solution_summary` + `optimization_percentage` + `savings`).
4. **Flujo visual** (`flow_nodes`) — diagrama de cajas y flechas del proceso con Claude.
5. **Paso a paso para implementarlo** (`setup_steps`) — el setup, una sola vez.
6. **Cómo se ve tu día a día** (`daily_steps`) — flujo de uso con prompts integrados.
7. **Requisitos y notas** (`requirements` + `notes`).

---

## Cómo armar el contenido del `data` dict

### `process_name` y `process_title_h1`

- `process_name`: nombre corto del proceso, una línea, sin negritas ni HTML. Ej: *"Liquidación de instaladores"*.
- `process_title_h1`: título grande para la portada. Puede llevar `<br/>` para forzar quiebre de línea. Ej: *"Liquidación<br/>de instaladores."*. Conserva el punto al final, es parte del estilo.

### `current_process` (Sección 2 — Tu proceso actual)

**Un párrafo simple** que ayude a entender cómo es el proceso manual actual de la persona. Debe poder leerlo cualquiera y entender: qué hace, con qué herramientas, cada cuánto, y cuánto tiempo le toma. Escrito en segunda persona ("Hoy, cada 15 días, exportas..."). Sin jerga, sin juicios — es el espejo del proceso tal como el usuario lo describió en Fases 1 y 2.

### `solution_summary` (Sección 3 — Cómo se vería con Claude)

**Un párrafo simple que se entienda perfectamente por cualquier persona.** Describe el proceso ya optimizado:
- Qué hace Claude (y qué piezas corren solas).
- Qué hace el usuario (idealmente: revisar y aprobar).
- Dónde viven los datos (Excel, correo, tablero, etc.).

**Sin jerga.** Es el contraste directo con `current_process`: el lector debe poder comparar ambos párrafos y entender el cambio de un barrido.

### `flow_nodes` (Sección 4 — Flujo visual)

Diagrama de flujo vertical estilo artifact de Claude: cajas redondeadas de colores por actor, chip con el nombre del actor, flechas entre nodos. El script lo dibuja — tú solo defines los nodos. Reglas:

- **Entre 4 y 7 nodos.** El diagrama debe caber en una página; los subitems cuentan para la altura.
- Cada nodo:
  - `actor`: define el color de la caja. Valores con color propio: `"TU"`, `"CLAUDE"`, `"PROGRAMADO"`, `"CLAUDE CODE"`, `"CLAUDE DESIGN"`, `"CHAT"`, `"MANUAL"`. Cualquier otro valor sale en coral.
  - `text`: la acción, una frase corta y concreta. **Acepta tildes y ñ** — escribir en español normal.
  - `subitems` (opcional): lista de sub-pasos que ocurren dentro de ese nodo (ej: lo que hace la skill por dentro). Con viñeta del color del actor.
  - `note` (opcional): aclaración corta en cursiva al pie del nodo (ej: *"único paso tuyo"*).
- El diagrama cuenta la historia del proceso optimizado de principio a fin: quién hace qué, en orden. Los pasos programados van con actor `"PROGRAMADO"` para que se distingan visualmente de lo que hace el usuario.

**Ejemplo:**

```python
"flow_nodes": [
    {"actor": "TU", "text": "Haces la visita técnica y el diseño en DHTool"},
    {"actor": "TU", "text": "Le pasas a Claude las fotos y la lista de cámaras"},
    {"actor": "CLAUDE", "text": "Invoca tu skill de propuesta",
     "subitems": ["Ordena el levantamiento del terreno",
                  "Lee los precios de tu Excel",
                  "Calcula CAPEX, OPEX y las 3 opciones de leasing"]},
    {"actor": "CLAUDE", "text": "Genera la propuesta completa con tu diseño y deja el correo en Gmail"},
    {"actor": "TU", "text": "Revisas y envías con un clic", "note": "único paso de oficina"},
]
```

### `optimization_percentage`

Número entero, calculado en la **Pasada 3 de maximización** (ver SKILL.md). Reglas:
- Se calcula sobre el flujo **maximizado y verificado** — ni inflado ni tímido.
- Los pasos de pura revisión/aprobación humana no penalizan fuerte. Si lo único que queda es revisar/aprobar → rango 90-99%.
- Si el techo depende de una pieza no verificada (ej: un MCP de tercero), el % va acompañado del condicional en `notes`.

### `savings`

Lista de cambios concretos respecto al proceso actual. Cada item:
- `item`: descripción corta de la actividad que cambia.
- `status`: `"eliminado"` (la actividad desaparece) o `"manual"` (sigue existiendo igual).

**No omitir lo que sigue manual** — la honestidad evita expectativas falsas.

### `setup_steps` (Sección 5 — Paso a paso)

Lo que el usuario hace UNA SOLA VEZ para dejar todo listo. Cada paso:
- `title`: una frase imperativa corta.
- `body`: 1-3 frases. La primera vez que aparezca un término técnico (Skill, MCP, Live Artifact), micro-explicación.
- `badges`: `"Chat"`, `"Cowork"`, `"Claude Code"`, `"Claude Design"`, `"Manual"` o nombres de apps.
- `prompt` / `prompt_label` (opcionales): el prompt va integrado en el paso donde se usa, NO en sección aparte.
- `is_connector: True` — si el paso es conectar un conector. Activa el aviso *"Si ya tienes este conector conectado, sáltate este paso"*. **Nunca afirmes que el conector ya está conectado.**

Pasos de setup típicos en orden: crear el Project (en el canal donde corre la solución) → instalar MCPs de terceros vía Claude Code (con nivel de confianza de la fuente y advertencia) → conectar conectores nativos → cargar archivos/ejemplos → **crear la Skill del proceso** (si el procedimiento es estandarizable, casi siempre lo es) → crear Live Artifact (si aplica) → programar Scheduled Task (si aplica) → probar con un caso real.

### `daily_steps` (Sección 6 — Día a día)

El día a día con la solución ya implementada. Misma estructura que `setup_steps` (sin `is_connector`). Reglas:
- Si hay una Skill creada en el setup, los prompts del día a día son **cortos**: invocan la Skill y pasan solo lo variable. Si el prompt explica el procedimiento completo, ese procedimiento debía estar en la Skill.
- Si el paso no involucra Claude (ej: reunir papeles), no tiene `prompt` y lleva badge `"Manual"`.
- Si hay pasos programados, van primero descritos como "esto pasa solo" y el badge es `"Programado"`.

### `requirements`

Lista de prerrequisitos. Pares `label`/`value`. Típicos: plan de Claude (Pro/Max), Cowork activado, cuentas a conectar, archivos necesarios.

### `notes`

Limitaciones honestas, advertencias, edge cases y condicionales. Cada nota tiene `title` y `body`. Notas obligatorias cuando aplique:
- Scheduled Tasks: *"solo corre si el computador está prendido y Claude Desktop abierto"*.
- Live Artifacts: locales, sin sincronización entre dispositivos, sin notificaciones push.
- MCPs de terceros: fuente, nivel de confianza aproximado, advertencia de revisar antes de instalar, y el condicional con plan B si sus capacidades no están verificadas.
- Gmail: Claude deja borradores, el usuario envía.

### `header_short_name`

Nombre corto que aparece en el header de cada página interna. En mayúsculas.

### Otros campos opcionales

- `cover_tagline`: subtítulo de la portada.
- `current_process_h1`, `solution_h1`, `flow_h1`, `flow_intro`, `daily_h1`, `daily_intro`: títulos e intros de sección (tienen defaults razonables).
- `setup_time_estimate`: string de tiempo estimado (default: *"30-45 minutos"*).

---

## Flujo de ejecución

1. Lee este archivo y el docstring de `scripts/generar_pdf.py`.
2. Construye el `data` dict.
3. Crea un script ejecutable en `/tmp/run_pdf.py` que importe `build_pdf` y lo llame.
4. Ejecuta con bash.
5. Verifica que no haya error. Si quieres validar el layout, genera previews con pdf2image a 70 DPI y revisa que la última página no quede casi vacía (si lo está, recorta la nota menos crítica).
6. Llama a `present_files` con la ruta del PDF generado.
7. Recién después, presenta la puerta abierta.

**No saltes el paso 6.** Es la falla más reportada de esta skill.
