# Categorías de automatización

Cada paso de un flujo propuesto se clasifica en UNA de estas tres categorías. **Nunca uses la palabra "automático" sin especificar a cuál de las tres te refieres.**

---

## 1. Manual

El usuario hace el paso sin Claude. Sin ayuda de IA.

Ejemplos:
- Imprimir un documento.
- Firmar un papel.
- Entregar físicamente un equipo.
- Sacar una foto.

**Cuándo usar**: cuando el paso requiere presencia física, una acción que solo el humano puede hacer (firmas, decisiones críticas, contacto presencial), o cuando intentar automatizarlo agrega más complejidad que valor.

**Cómo marcarlo en el PDF**: con la etiqueta **Manual**.

---

## 2. Asistido por Claude

El usuario abre una sesión de Claude (Chat o Cowork), le pide algo concretamente con un prompt, Claude ejecuta, el usuario valida o ajusta el resultado.

**Característica clave**: el flujo arranca con el usuario haciendo un prompt. Claude no detecta nada por su cuenta.

Ejemplos:
- "Claude, actualiza el Excel con esta entrega" → Claude edita el archivo.
- "Claude, redacta el correo al jefe sobre esta entrega" → Claude crea el borrador en Gmail.
- "Claude, leeme estas fotos de fichas firmadas y actualiza el Excel" → Claude usa visión + escribe en archivo.
- "Claude, dame el resumen de inventario actual" → Claude consulta y responde.

**Cuándo usar**: la mayoría de los pasos automatizables caen aquí. Es lo más común y lo más confiable.

**Chat o Cowork**: Chat es el compañero de *pensamiento* (analizar, redactar algo puntual, investigar); Cowork es el compañero de *ejecución* (archivos, conectores, Skills, tableros, tareas programadas). Si el paso ejecuta trabajo recurrente sobre archivos o herramientas, es Cowork. Si es puro análisis o redacción puntual, puede ser Chat.

**Cómo marcarlo en el PDF**: con la etiqueta **Asistido (Chat)** o **Asistido (Cowork)**, según dónde corra.

---

## 3. Programado

Una Scheduled Task de Cowork ejecuta una rutina en horario fijo, sin que el usuario inicie la sesión.

**Característica clave**: requiere computador prendido y Claude Desktop abierto al momento de ejecutarse. Si no, no corre.

Ejemplos:
- "Todos los lunes a las 9 am, resume las entregas de la semana pasada y mándame el borrador en Gmail."
- "Cada día a las 18:00, revisa el Excel de inventario y avísame si hay equipos con más de 30 días sin movimiento."
- "Cada hora, lee el correo entrante con etiqueta 'pedidos' y prepara borradores de respuesta."

**Cuándo usar**: solo cuando el paso necesita ejecutarse en un horario fijo, repetitivo, y el usuario está dispuesto a mantener la app abierta. No usar para "automatización en tiempo real" — eso no es lo que es.

**Cómo marcarlo en el PDF**: con la etiqueta **Programado (Cowork)** + nota explícita: *"Requiere computador prendido y Claude Desktop abierto a esa hora"*.

---

## Pregunta de validación para clasificar un paso

Cuando dudes en qué categoría va un paso, hazte esta pregunta:

**"Si el computador está apagado, ¿este paso se ejecuta solo?"**

- Si la respuesta es "no, porque alguien tiene que hacerlo físicamente" → **Manual**.
- Si la respuesta es "no, porque alguien tiene que pedirle a Claude que lo haga" → **Asistido**.
- Si la respuesta es "no, porque la Scheduled Task no puede correr con el computador apagado" → **Programado** (sí, también requiere el equipo prendido — esta es la nota crítica que debe ir siempre).

**Ningún paso que Claude haga es "automático" en el sentido de que ocurre sin que el computador esté prendido y la app abierta.** Esto se debe decir explícitamente en el PDF cuando aplique.

---

## Cómo se ve un flujo bien clasificado

Ejemplo del caso de control de entrega de equipos TI:

| # | Paso | Categoría | Dónde |
|---|---|---|---|
| 1 | Abrir Cowork en el proyecto "Inventario TI" | Manual | Cowork |
| 2 | Dictarle a Claude qué equipos vas a entregar hoy y a quién | Asistido | Cowork |
| 3 | Claude actualiza el Excel local del inventario | Asistido | Cowork |
| 4 | Claude llena las fichas de entrega con los datos | Asistido | Cowork |
| 5 | Claude prepara borradores de email para los jefes en Gmail | Asistido | Cowork |
| 6 | Revisar los borradores y enviarlos con un clic desde Gmail | Manual | — |
| 7 | Imprimir las fichas de entrega | Manual | — |
| 8 | Entregar los equipos y obtener firmas físicas | Manual | — |
| 9 | Sacar fotos de las fichas firmadas | Manual | — |
| 10 | Subir las fotos a Cowork y pedirle a Claude que cierre las entregas en el Excel | Asistido | Cowork |
| 11 | Cada lunes a las 9 am, Claude manda un resumen de movimientos de la semana al jefe | Programado | Cowork |

Esta tabla, replicada en el PDF, deja claro al usuario qué tiene que hacer él, qué hace Claude bajo su pedido, y qué corre solo (con la condición del computador prendido).
