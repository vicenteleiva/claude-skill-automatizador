# Plantilla del PDF

## Diseño: NO LO TOQUES — USA EL SCRIPT

**El diseño visual del PDF está hardcodeado en `scripts/generar_pdf.py`.** Paleta Otherway Labs (crema #F4EFE5, oscuro #1A1D26, accent coral #D85A30), portada oscura, badges de canal por color, tipografía Helvetica, layout de páginas internas.

**Nunca intentes "mejorar" el diseño, cambiar los colores, o reimplementar el PDF con código propio.** El branding tiene que ser consistente entre todos los planes generados. Si improvisas, el plan no parece Otherway Labs y la skill falla.

Solo construyes el `data` dict y llamas a `build_pdf(data, output_path)`.

---

## Cómo armar el contenido del `data` dict

El script define qué campos son obligatorios. Tu trabajo es decidir **qué va en cada uno**. Esta es la guía de contenido.

### `process_name` y `process_title_h1`

- `process_name`: nombre corto del proceso, una línea, sin negritas ni HTML. Ej: *"Liquidación de instaladores"*.
- `process_title_h1`: título grande para la portada. Puede llevar `<br/>` para forzar quiebre de línea. Ej: *"Liquidación<br/>de instaladores."*. Conserva el punto al final, es parte del estilo.

### `solution_summary`

Resumen ejecutivo de la solución. 1-2 párrafos cortos. Describe:
- Qué hace el usuario en el día a día con la solución.
- Qué hace Claude en el día a día.
- Dónde viven los datos (Excel, foto, Sheets, etc.).

**Sin jerga.** Esto lo lee el usuario primero — debe entenderlo de un solo barrido.

### `optimization_percentage`

Número entero. Calculado contra los pasos del proceso actual que efectivamente se eliminan o se aceleran con la solución. **No inflar.** Si la solución mejora 4 de 6 pasos sin reducir el resto, el porcentaje es ~65%, no 90%.

### `savings`

Lista de cambios concretos respecto al proceso actual. Cada item:
- `item`: descripción corta de la actividad que cambia.
- `status`: `"eliminado"` (la actividad desaparece) o `"manual"` (sigue existiendo igual).

**No omitir lo que sigue manual** — la honestidad evita expectativas falsas.

### `daily_steps`

El día a día con la solución. El script los numera automáticamente. Cada paso:
- `title`: una frase imperativa corta. Ej: *"Tomas foto de cada papel"*.
- `body`: 1-3 frases explicando qué hace el usuario en ese paso.
- `badges`: lista de etiquetas que aparecen sobre el paso. Usa:
  - `"Chat"`, `"Cowork"`, `"Claude Code"`, `"Manual"` para canales.
  - Nombre de apps externas (`"Outlook"`, `"Excel"`, `"Sheets"`, etc.) si aplican.
- `prompt` (opcional): texto del prompt que el usuario va a copiar en Claude en ese paso. **El prompt va integrado en el paso donde se usa, NO en una sección aparte.**
- `prompt_label` (opcional): etiqueta sobre el bloque del prompt.

Si el paso no involucra Claude (ej: reunir papeles), no tiene `prompt` y solo lleva badge `"Manual"`.

### `setup_steps`

Lo que el usuario hace UNA SOLA VEZ para dejar todo listo. Misma estructura que `daily_steps` más un campo opcional:
- `is_connector: True` — si el paso es conectar un conector (M365, Gmail, Sheets, etc.). Esto activa automáticamente en el PDF el aviso *"Si ya tienes este conector conectado, sáltate este paso"*. **Nunca afirmes que el conector ya está conectado.**

El primer setup step suele ser crear el Project en Chat o Cowork y pegarle las instrucciones del proyecto.

### `requirements`

Lista de prerrequisitos. Pares `label`/`value`. Típicos:
- Plan de Claude (Pro / Max).
- Aplicación (Claude Desktop / web).
- Tiempo de setup estimado.
- Otras herramientas externas (Outlook, Excel, etc.).

### `notes`

Limitaciones honestas, advertencias, edge cases. Cada nota tiene `title` y `body`. **No omitir las notas** — bajan expectativas falsas.

### `header_short_name`

Nombre corto que aparece en el header de cada página interna. En mayúsculas.

### Otros campos opcionales

- `cover_tagline`: subtítulo de la portada (default: *"Una solución con Claude para optimizar este proceso."*).
- `daily_h1`: título de la sección de día a día (default: *"Flujo de uso."*).
- `daily_intro`: párrafo de intro al día a día.
- `setup_time_estimate`: string de tiempo estimado (default: *"30-45 minutos"*).

---

## Flujo de ejecución

1. Lee este archivo y el docstring de `scripts/generar_pdf.py`.
2. Construye el `data` dict.
3. Crea un script ejecutable en `/tmp/run_pdf.py` que importe `build_pdf` y lo llame.
4. Ejecuta con bash.
5. Verifica que no haya error.
6. Llama a `present_files` con la ruta del PDF generado.
7. Recién después, presenta la puerta abierta.

**No saltes el paso 6.** Es la falla más reportada de esta skill.
