# automatizador — Claude Skill

Skill personalizada para Claude que guía a cualquier persona a optimizar un proceso de su trabajo con Claude. Funciona en **Claude Chat** y **Cowork**.

Al final de la conversación entrega un PDF con el plan paso a paso, usando solo capacidades reales de Claude (no inventa features, no propone software a medida ni infraestructura externa).

---

## Instalación

1. Descarga el archivo `automatizador.skill` desde la [última release](https://github.com/vicenteleiva/claude-skill-automatizador/releases/latest).
2. En Claude (Chat o Cowork) abre **Settings → Capabilities → Skills**.
3. Click en **Upload skill** y selecciona el archivo `automatizador.skill`.
4. Listo. La skill se activa automáticamente cuando le pidas a Claude optimizar un proceso de tu trabajo.

> La skill incluye un **chequeo automático de actualizaciones**: cada vez que la actives, lo primero que hace es revisar este repositorio para ver si hay una versión nueva. Si la hay, te avisa y te entrega el archivo nuevo para que lo subas.

---

## Cuándo se activa

Se activa cuando alguien dice cosas como:

- "Quiero automatizar X"
- "¿Cómo optimizo X con Claude?"
- "Me ayudas a hacer X más rápido"
- "Tengo un proceso que quiero mejorar con IA"
- "Aplica Claude a mi trabajo"

O cualquier descripción de una pega manual recurrente que le quita tiempo al usuario.

---

## Qué hace

Sigue un flujo de 4 fases:

1. **Recopilación inicial** — 3 preguntas abiertas sobre el proceso.
2. **Descubrimiento del problema** — preguntas cerradas para identificar los 1-3 dolores reales.
3. **Propuesta de opciones** — 2-3 alternativas validadas contra el catálogo real de capacidades de Claude.
4. **Entrega del PDF** — plan ejecutable con branding fijo (Otherway Labs), generado con script Python.

---

## Estructura del repo

```
automatizador/
├── SKILL.md                        # Definición principal de la skill
├── VERSION                         # Versión actual (usada para auto-update)
├── CHANGELOG.md                    # Historial de cambios
├── scripts/
│   ├── check_update.sh             # Verifica si hay nueva versión en GitHub
│   └── generar_pdf.py              # Generador del PDF con branding Otherway Labs
└── reference/
    ├── capacidades-claude.md       # Catálogo verificado de features reales
    ├── categorias-automatizacion.md
    ├── plantilla-pdf.md
    └── errores-evitar.md
```

---

## Auto-actualización

Al inicio de cada conversación, la skill ejecuta `scripts/check_update.sh`, que:

1. Lee la versión local desde `VERSION`.
2. Lee la versión remota desde `https://raw.githubusercontent.com/vicenteleiva/claude-skill-automatizador/main/VERSION`.
3. Si difieren, descarga el `.skill` nuevo desde la última release y te avisa con los pasos para actualizarlo (1 click).

Si estás al día, no notas nada — el chequeo es silencioso.

---

## Versionado

Cambios en `VERSION` siguen [SemVer](https://semver.org/):

- **Major** — cambios incompatibles en el flujo o estructura.
- **Minor** — nuevas capacidades sin romper compatibilidad.
- **Patch** — fixes menores en redacción, ejemplos o scripts.

Cada release publica el `.skill` empaquetado en GitHub Releases.

---

## Licencia

MIT. Úsala, modifícala, redistribúyela.
