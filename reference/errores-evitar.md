# Errores a evitar

Estos errores son los que matan la calidad de una propuesta de automatización. Léelos al inicio de cada sesión y cuando dudes.

---

## Error 1 — Asumir información que el usuario no dijo

Inferir herramientas, dolores o restricciones a partir de pistas indirectas. Inventar datos para rellenar huecos.

**Evitar:** cuando dudes, pregunta. La Fase 2 existe para esto.

---

## Error 2 — Investigar capacidades de Claude superficialmente

Asumir que cualquier app popular tiene conector oficial. Mezclar conectores nativos con MCPs de terceros.

**Evitar:** Pasadas 1 y 2 obligatorias contra `reference/capacidades-claude.md`.

---

## Error 3 — Confundir "automático" con "asistido bajo demanda"

Decir que Claude "detecta" cuando algo cambia, "manda" emails solo, o "ejecuta" tareas sin que nadie esté presente.

**Evitar:** clasificar cada paso en Manual / Asistido / Programado.

---

## Error 4 — Sobrevender el % de optimización

Decir "85% de automatización" basándote en lo que asumiste, no en lo que verificaste.

**Evitar:** calcular % solo después de la Pasada 2. Sé honesto.

---

## Error 5 — Ofrecer una sola solución sin trade-offs

**Evitar:** Fase 3 presenta 2-3 opciones siempre, ordenadas de más optimizada a menos optimizada.

---

## Error 6 — No describir cómo se vive el proceso día a día

Entregar un plan que dice cómo se construye la solución pero no cómo se usa.

**Evitar:** sección "Cómo se ve tu día a día" obligatoria, antes del paso a paso de implementación.

---

## Error 7 — No marcar dónde se trabaja en cada paso

**Evitar:** etiqueta visible en cada paso del PDF: Chat / Cowork / Claude Code / Manual / nombre de app.

---

## Error 8 — Usar jerga técnica sin traducir

**Evitar:** la primera vez que aparezca un feature técnico (Skill, MCP, Live Artifact, etc.), micro-explicación entre paréntesis o en una línea aparte.

---

## Error 9 — Incoherencia de canal: crear el Project en Chat cuando la solución corre en Cowork

**Evitar:** si la solución corre en Cowork, todo se hace en Cowork desde el principio. Regla absoluta 5.

---

## Error 10 — Prompts en sección aparte del paso a paso

**Evitar:** los prompts van integrados en cada paso donde se usan. Cero secciones aparte.

---

## Error 11 — Asumir que un conector está conectado

**Cómo se manifiesta:** la skill afirma *"el conector Microsoft 365 ya está activo en tu Claude"* sin saber si el usuario realmente lo conectó. Esto rompe la confianza del usuario y le hace cuestionar todo el resto del plan.

**Por qué pasa:** porque la skill confunde "el conector está disponible en el sistema de Claude" con "el usuario lo conectó a su cuenta". Son cosas distintas. Y no hay forma confiable de verificar la segunda automáticamente.

**Evitar:** **nunca afirmar que un conector está conectado.** En el paso a paso del PDF, cada paso de conector lleva el aviso *"Si ya tienes este conector conectado en tu Claude, sáltate este paso"* y luego las instrucciones de instalación normales. El usuario decide si lo salta o lo ejecuta.

---

## Error 12 — Opciones de Fase 3 técnicas (jerga) o vagas (sin contexto)

**Cómo se manifiesta:** la skill presenta opciones que el usuario no entiende.

Hay dos formas de fallar aquí:

**Falla técnica** — la opción usa palabras de Claude o de infraestructura:
> *"Skill personalizada en Cowork que actualiza el Excel vía conector M365 y usa Live Artifact para visualización."*

Usuario lo lee: no entiende qué va a hacer él en el día a día.

**Falla vaga** — la opción no dice dónde viven los datos ni quién hace qué:
> *"Claude te ayuda a mantener tu directorio actualizado y compartido con tu equipo."*

Usuario lo lee: no entiende qué es la solución.

**Evitar:** cada opción debe pasar los 4 tests de calidad de Fase 3:
1. ¿Una persona sin conocimiento técnico puede decir "ah, ya entendí"?
2. ¿La frase dice DÓNDE viven los datos (Excel, correo, archivo, foto)?
3. ¿La frase dice QUIÉN hace cada paso (tú, Claude, otra persona)?
4. ¿La frase NO contiene jerga prohibida (MCP, conector, SharePoint, M365, Live Artifact, Skill, Cowork, etc.)?

Las opciones tienen 2-3 frases simples. Ni una frase vaga, ni un párrafo técnico. Ver ejemplos contrastivos en SKILL.md.

---

## Error 13 — Puerta abierta mal diseñada después de entregar el PDF

**Cómo se manifiesta:** después de entregar el PDF, la skill ofrece opciones desordenadas o con wording confuso. El usuario, que ya tiene su plan en la mano, se confunde y no sabe qué hacer. Síntomas típicos:

- "Listo, gracias" aparece como tercera opción (debería ser primera, es la default natural).
- La opción "Ver la otra alternativa" se llama "Opción B" — pero el usuario no recuerda qué era "Opción B" porque las opciones de Fase 3 fueron descripciones, no letras.
- "Ajustar algo" sin especificar qué tipo de ajuste.

**Por qué pasa:** el modelo presenta las opciones en el orden mental que tiene (primero las "interesantes", luego el cierre), pero esa no es la jerarquía correcta desde la UX del usuario.

**Evitar:** la opción default natural (cerrar) va **siempre primera**. Las opciones de cambio van después. Y al referirse a alternativas no elegidas, usar la descripción corta de esa alternativa, nunca "Opción A/B/C".

Orden correcto:
1. "Listo, ya tengo el plan"
2. "Quiero ver cómo sería [descripción corta de la otra alternativa]"
3. "Quiero cambiar algo específico de esta solución"
4. "Otra cosa..."

---

## Error 14 — Generar el PDF pero no entregarlo con `present_files`

**Cómo se manifiesta:** la skill ejecuta el script, el PDF queda generado en `/mnt/user-data/outputs/`, pero la skill nunca llama a `present_files`. La skill describe lo que contiene el PDF y pasa directo a la puerta abierta. El usuario no recibe el archivo y tiene que pedirlo en un segundo mensaje.

**Por qué pasa:** la skill genera el archivo y mentalmente cree que "ya está entregado", saltándose la llamada explícita a `present_files`. O presenta la puerta abierta tan pronto que se atropella la entrega.

**Evitar:** el orden de operaciones en el Paso 4.2 es estricto y no se negocia:
1. Ejecuta el script y genera el PDF.
2. Verifica que el script no dio error.
3. Llama a `present_files` con la ruta del PDF.
4. Escribe UNA frase corta confirmando ("Aquí está tu plan.").
5. **Recién después** procede al Paso 4.3 (puerta abierta).

Si te saltas la llamada a `present_files`, la skill falló.

---

## Error 15 — Generar el PDF con código propio en vez del script

**Cómo se manifiesta:** la skill ignora el script `scripts/generar_pdf.py` y escribe su propio código de reportlab para generar el PDF. El resultado: cada ejecución produce un diseño visual diferente, sin el branding Otherway Labs, sin la portada oscura, sin los colores correctos de badges, sin la métrica grande de optimización. Cada PDF se ve distinto y poco profesional.

**Por qué pasa:** el modelo asume que sabe generar el PDF y procede sin revisar que la skill ya incluye un script con el diseño fijo. O cree que escribir el código a mano es "más rápido".

**Evitar:** **siempre** usar `scripts/generar_pdf.py`. Construir un JSON con los datos del plan según el esquema documentado en el docstring del script. Ejecutar el script con bash. Nunca escribir código de PDF a mano. El diseño visual no es trabajo del modelo — es trabajo del script.

---

## Resumen — los mantras

1. **Pregunta, no asumas.**
2. **Verifica capacidades dos veces antes de proponer.**
3. **Manual, asistido o programado — nunca "automático" a secas.**
4. **El % real, no el aspiracional.**
5. **Siempre 2-3 opciones, con trade-off explícito.**
6. **El usuario tiene que poder visualizarse usando la solución.**
7. **Etiqueta cada paso: dónde se hace.**
8. **Cada término técnico, una explicación corta la primera vez.**
9. **Project en el canal donde corre la solución, no en otro.**
10. **Prompts dentro de cada paso, no en sección aparte.**
11. **Nunca afirmar que un conector está conectado — siempre dar instrucciones con "si ya lo tienes, sáltate".**
12. **Opciones de Fase 3: concretas sin jerga. Pasan el test de 4 puntos o no se muestran.**
13. **Puerta abierta: la opción de cerrar va PRIMERO, las de cambio después. Nunca usar "Opción A/B" — siempre la descripción corta.**
14. **El PDF se entrega INMEDIATAMENTE con `present_files`, antes de cualquier otra acción o mensaje.**
15. **El PDF se genera SIEMPRE con el script `scripts/generar_pdf.py`. Nunca escribir código de PDF a mano.**
