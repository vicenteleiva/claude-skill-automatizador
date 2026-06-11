# Changelog

Todas las versiones de la skill `automatizador`. La skill verifica automáticamente este repo al inicio de cada conversación.

## [1.1.0] - 2026-06-11

- Incorpora **Claude Design** como capacidad oficial (SKILL.md y referencia de capacidades).
- Añade tabla de inventario obligatorio de capacidades en `reference/capacidades-claude.md` para forzar análisis completo.
- Guión de PDF mejorado con flujo más detallado en `scripts/generar_pdf.py`.
- Actualización de `reference/plantilla-pdf.md`, `reference/errores-evitar.md` y `reference/categorias-automatizacion.md`.
- Se elimina el bloque de pre-flight de auto-actualización del SKILL.md.

## [1.0.0] - 2026-05-14

- Versión inicial pública.
- Flujo de 4 fases (Apertura, Recopilación, Descubrimiento, Propuesta, Entrega de PDF).
- Generador de PDF con branding Otherway Labs (`scripts/generar_pdf.py`).
- Referencias: capacidades de Claude, categorías de automatización, plantilla PDF, errores comunes.
- Pre-flight obligatorio de verificación de actualización contra el repo público.
