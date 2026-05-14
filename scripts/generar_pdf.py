#!/usr/bin/env python3
"""
Generador de PDF reutilizable para la skill automatizador.

Diseño Otherway Labs estándar — NO modificar el diseño, solo pasar datos.

USO:
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "generar_pdf", "{ruta_skill}/scripts/generar_pdf.py"
    )
    gp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gp)
    gp.build_pdf(data, "/mnt/user-data/outputs/plan.pdf")

ESTRUCTURA DE data (todos los campos son obligatorios salvo los marcados opcional):
    data = {
        "process_name": "Liquidación de instaladores",
        "process_title_h1": "Liquidación<br/>de instaladores.",  # acepta <br/>
        "user_name": "Darling Mendoza",
        "company": "Feltrex",
        "date": "Mayo 2026",
        "header_short_name": "LIQUIDACIÓN DE INSTALADORES",
        "solution_summary": "Texto del resumen ejecutivo, 1-2 párrafos.",
        "optimization_percentage": 70,
        "savings": [
            {"item": "Tipear los datos del papel al Excel", "status": "eliminado"},
            {"item": "Imprimir y archivar el documento físico", "status": "manual"},
        ],
        "daily_steps": [
            {
                "title": "Reúnes los papeles",
                "body": "Al final del período...",
                "badges": ["Manual"],
            },
            {
                "title": "Subes las fotos y mandas este prompt",
                "body": "...",
                "badges": ["Cowork"],
                "prompt": "Adjunto las rutas...",            # opcional
                "prompt_label": "Prompt para procesar",       # opcional
            },
        ],
        "setup_steps": [
            {
                "title": "Crear el Project en Cowork",
                "body": "...",
                "badges": ["Cowork"],
                "prompt": "Este proyecto...",
                "prompt_label": "Instrucciones del proyecto",
            },
            {
                "title": "Conectar Microsoft 365 (Outlook)",
                "body": "...",
                "badges": ["Cowork"],
                "is_connector": True,    # activa aviso "si ya lo tienes, sáltate"
            },
        ],
        "requirements": [
            {"label": "Plan de Claude", "value": "Pro como mínimo"},
        ],
        "notes": [
            {"title": "Sobre la lectura de fotos",
             "body": "Las fotos tienen que ser legibles..."},
        ],
        # Opcionales:
        "cover_tagline": "Una solución con Claude para optimizar este proceso.",
        "daily_h1": "Flujo de uso.",
        "daily_intro": "Cuando tengas que ejecutar este proceso, esto es lo que vas a hacer.",
        "setup_time_estimate": "30-45 minutos",
    }

CAMPOS DE step:
    - title (str, obligatorio)
    - body (str, obligatorio - acepta <b>, <i>, <br/>)
    - badges (list[str]): "Chat", "Cowork", "Claude Code", "Manual" o nombres de apps
    - prompt (str, opcional): texto copiable
    - prompt_label (str, opcional): etiqueta sobre el prompt
    - is_connector (bool, opcional): True para pasos de conectar conectores

savings.status: "eliminado" (verde) o "manual" (gris).
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER


# ============================================================
# PALETA OTHERWAY LABS - NO MODIFICAR
# ============================================================
COLOR_BG = HexColor("#F4EFE5")
COLOR_DARK = HexColor("#1A1D26")
COLOR_ACCENT = HexColor("#D85A30")
COLOR_TEXT = HexColor("#2E2E2E")
COLOR_MUTED = HexColor("#73726C")
COLOR_BADGE_CHAT = HexColor("#0C447C")
COLOR_BADGE_COWORK = HexColor("#085041")
COLOR_BADGE_CODE = HexColor("#854F0B")
COLOR_BADGE_MANUAL = HexColor("#5F5E5A")
COLOR_BADGE_APP = HexColor("#D85A30")
COLOR_LIGHT_BG = HexColor("#F9F6F0")
COLOR_LIGHT_BORDER = HexColor("#E2DDD3")

BADGE_COLORS = {
    "Chat": COLOR_BADGE_CHAT,
    "Cowork": COLOR_BADGE_COWORK,
    "Claude Code": COLOR_BADGE_CODE,
    "Manual": COLOR_BADGE_MANUAL,
}


def _get_badge_color(badge_text):
    return BADGE_COLORS.get(badge_text, COLOR_BADGE_APP)


# ============================================================
# ESTILOS
# ============================================================
_styles = getSampleStyleSheet()

style_cover_title = ParagraphStyle('CoverTitle', parent=_styles['Title'],
    fontName='Helvetica-Bold', fontSize=42, leading=48,
    textColor=COLOR_BG, alignment=TA_LEFT, spaceAfter=12)

style_cover_subtitle = ParagraphStyle('CoverSubtitle', parent=_styles['Normal'],
    fontName='Helvetica', fontSize=14, leading=20,
    textColor=COLOR_BG, alignment=TA_LEFT, spaceAfter=6)

style_cover_label = ParagraphStyle('CoverLabel', parent=_styles['Normal'],
    fontName='Helvetica', fontSize=9, leading=14,
    textColor=COLOR_ACCENT, alignment=TA_LEFT)

style_h1 = ParagraphStyle('H1', parent=_styles['Heading1'],
    fontName='Helvetica-Bold', fontSize=24, leading=30,
    textColor=COLOR_TEXT, spaceAfter=16, spaceBefore=8)

style_h2 = ParagraphStyle('H2', parent=_styles['Heading2'],
    fontName='Helvetica-Bold', fontSize=15, leading=22,
    textColor=COLOR_TEXT, spaceAfter=10, spaceBefore=18)

style_body = ParagraphStyle('Body', parent=_styles['Normal'],
    fontName='Helvetica', fontSize=10.5, leading=16,
    textColor=COLOR_TEXT, alignment=TA_LEFT, spaceAfter=8)

style_step_title = ParagraphStyle('StepTitle', parent=_styles['Normal'],
    fontName='Helvetica-Bold', fontSize=11.5, leading=17,
    textColor=COLOR_TEXT, spaceAfter=4, spaceBefore=10)

style_step_body = ParagraphStyle('StepBody', parent=_styles['Normal'],
    fontName='Helvetica', fontSize=10.5, leading=16,
    textColor=COLOR_TEXT, alignment=TA_LEFT, spaceAfter=6)

style_skip_notice = ParagraphStyle('SkipNotice', parent=style_step_body,
    fontName='Helvetica-Oblique', textColor=COLOR_MUTED,
    backColor=COLOR_LIGHT_BG, borderColor=COLOR_LIGHT_BORDER,
    borderWidth=0.5, borderPadding=8, spaceAfter=8)

style_prompt = ParagraphStyle('Prompt', parent=_styles['Code'],
    fontName='Courier', fontSize=8.5, leading=12.5,
    textColor=COLOR_TEXT, leftIndent=10, rightIndent=10,
    spaceBefore=4, spaceAfter=8,
    backColor=COLOR_LIGHT_BG, borderColor=COLOR_LIGHT_BORDER,
    borderWidth=0.5, borderPadding=10)

style_prompt_label = ParagraphStyle('PromptLabel', parent=_styles['Normal'],
    fontName='Helvetica-Oblique', fontSize=9, leading=13,
    textColor=COLOR_MUTED, alignment=TA_LEFT, spaceAfter=2, spaceBefore=6)

style_big_metric = ParagraphStyle('BigMetric', parent=_styles['Normal'],
    fontName='Helvetica-Bold', fontSize=42, leading=48,
    textColor=COLOR_ACCENT, alignment=TA_LEFT, spaceAfter=4)


# ============================================================
# COMPONENTES
# ============================================================
def _make_badge(text, color):
    badge = Table([[Paragraph(
        f'<font name="Helvetica-Bold" size="8" color="white">{text}</font>',
        ParagraphStyle('badge_inner', alignment=TA_CENTER)
    )]], colWidths=[2.4 * cm], rowHeights=[0.55 * cm])
    badge.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), color),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('LEFTPADDING', (0, 0), (-1, -1), 2),
        ('RIGHTPADDING', (0, 0), (-1, -1), 2),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))
    return badge


def _make_step(number, step_data):
    title = step_data["title"]
    body = step_data["body"]
    badges = step_data.get("badges", [])
    prompt = step_data.get("prompt")
    prompt_label = step_data.get("prompt_label", "Prompt")
    is_connector = step_data.get("is_connector", False)

    if badges:
        badge_cells = [_make_badge(b, _get_badge_color(b)) for b in badges]
        badges_data = [badge_cells + [Paragraph('', style_body)]]
        col_widths = [2.6 * cm] * len(badge_cells) + [10 * cm]
        badges_table = Table(badges_data, colWidths=col_widths, rowHeights=[0.6 * cm])
        badges_table.setStyle(TableStyle([
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 0),
            ('RIGHTPADDING', (0, 0), (-1, -1), 4),
            ('TOPPADDING', (0, 0), (-1, -1), 0),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
        ]))
    else:
        badges_table = Spacer(1, 0)

    num_para = Paragraph(
        f'<font name="Helvetica-Bold" size="22" color="#D85A30">{number:02d}</font>',
        ParagraphStyle('num_inner', alignment=TA_LEFT)
    )

    right_content = [
        Paragraph(title, style_step_title),
        badges_table,
        Spacer(1, 3),
    ]

    if is_connector:
        right_content.append(Paragraph(
            '<i>Si ya tienes este conector conectado en tu Claude, sáltate este paso.</i>',
            style_skip_notice
        ))

    right_content.append(Paragraph(body, style_step_body))

    if prompt:
        right_content.append(Paragraph(prompt_label, style_prompt_label))
        right_content.append(Paragraph(prompt, style_prompt))

    t = Table([[num_para, right_content]], colWidths=[1.6 * cm, 14 * cm])
    t.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    return t


def _make_cover_page_fn():
    def cover_page(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(COLOR_DARK)
        canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
        canvas.setStrokeColor(COLOR_ACCENT)
        canvas.setLineWidth(2)
        canvas.line(2 * cm, A4[1] - 2.3 * cm, 5 * cm, A4[1] - 2.3 * cm)
        canvas.setFillColor(COLOR_BG)
        canvas.setFont('Helvetica', 9)
        canvas.drawString(2 * cm, 2 * cm, 'OTHERWAY LABS  ·  PLAN DE OPTIMIZACIÓN')
        canvas.drawRightString(A4[0] - 2 * cm, 2 * cm, 'CON CLAUDE')
        canvas.restoreState()
    return cover_page


def _make_regular_page_fn(header_short_name):
    def regular_page(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(COLOR_BG)
        canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
        canvas.setStrokeColor(COLOR_LIGHT_BORDER)
        canvas.setLineWidth(0.5)
        canvas.line(2 * cm, A4[1] - 1.8 * cm, A4[0] - 2 * cm, A4[1] - 1.8 * cm)
        canvas.setFillColor(COLOR_MUTED)
        canvas.setFont('Helvetica', 8)
        canvas.drawString(2 * cm, A4[1] - 1.4 * cm,
                          f'PLAN DE OPTIMIZACIÓN  ·  {header_short_name.upper()}')
        canvas.drawRightString(A4[0] - 2 * cm, A4[1] - 1.4 * cm, f'Página {doc.page - 1}')
        canvas.line(2 * cm, 2.2 * cm, A4[0] - 2 * cm, 2.2 * cm)
        canvas.drawString(2 * cm, 1.6 * cm, 'OTHERWAY LABS  ·  AUTOMATIZADOR')
        canvas.drawRightString(A4[0] - 2 * cm, 1.6 * cm, 'GENERADO POR CLAUDE')
        canvas.restoreState()
    return regular_page


# ============================================================
# FUNCIÓN PRINCIPAL
# ============================================================
def build_pdf(data, output_path):
    """
    Genera el PDF con el diseño Otherway Labs estándar.

    Args:
        data: dict con los campos del plan (ver docstring del módulo).
        output_path: ruta absoluta donde guardar el PDF.

    Returns:
        output_path (str) si se generó correctamente.

    Raises:
        ValueError: si faltan campos obligatorios en data.
    """
    required = ["process_name", "process_title_h1", "user_name", "company",
                "date", "header_short_name", "solution_summary",
                "optimization_percentage", "savings", "daily_steps",
                "setup_steps", "requirements", "notes"]
    missing = [k for k in required if k not in data]
    if missing:
        raise ValueError(f"Faltan campos en data: {missing}")

    doc = SimpleDocTemplate(output_path, pagesize=A4,
        leftMargin=2 * cm, rightMargin=2 * cm,
        topMargin=2.5 * cm, bottomMargin=2.5 * cm)

    story = []

    # ---------- PORTADA ----------
    story.append(Spacer(1, 4 * cm))
    story.append(Paragraph('— PLAN DE OPTIMIZACIÓN', style_cover_label))
    story.append(Spacer(1, 0.8 * cm))
    story.append(Paragraph(data["process_title_h1"], style_cover_title))
    story.append(Spacer(1, 1 * cm))
    story.append(Paragraph(
        data.get("cover_tagline", 'Una solución con Claude para optimizar este proceso.'),
        style_cover_subtitle
    ))
    story.append(Spacer(1, 2.5 * cm))

    cover_data = [
        [Paragraph('<font color="#D85A30" size="8">PROCESO</font>', style_cover_subtitle),
         Paragraph('<font color="#D85A30" size="8">USUARIO</font>', style_cover_subtitle),
         Paragraph('<font color="#D85A30" size="8">EMPRESA</font>', style_cover_subtitle),
         Paragraph('<font color="#D85A30" size="8">FECHA</font>', style_cover_subtitle)],
        [Paragraph(f'<font color="#F4EFE5" size="11">{data["process_name"]}</font>',
                   style_cover_subtitle),
         Paragraph(f'<font color="#F4EFE5" size="11">{data["user_name"]}</font>',
                   style_cover_subtitle),
         Paragraph(f'<font color="#F4EFE5" size="11">{data["company"]}</font>',
                   style_cover_subtitle),
         Paragraph(f'<font color="#F4EFE5" size="11">{data["date"]}</font>',
                   style_cover_subtitle)],
    ]
    cover_table = Table(cover_data, colWidths=[4.2 * cm] * 4)
    cover_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LINEABOVE', (0, 0), (-1, 0), 0.5, COLOR_ACCENT),
    ]))
    story.append(cover_table)
    story.append(PageBreak())

    # ---------- RESUMEN EJECUTIVO ----------
    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph('— RESUMEN EJECUTIVO', style_cover_label))
    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph('La solución <i>en breve</i>.', style_h1))

    story.append(Paragraph(data["solution_summary"], style_body))
    story.append(Spacer(1, 1 * cm))

    metric_table = Table([
        [Paragraph(f'{data["optimization_percentage"]}%', style_big_metric),
         Paragraph(
             '<font name="Helvetica-Bold" size="11" color="#2E2E2E">Optimización estimada</font><br/>'
             '<font size="9" color="#73726C">basada en la verificación técnica completa</font>',
             ParagraphStyle('mm', leading=15))]
    ], colWidths=[4 * cm, 12 * cm])
    metric_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
    ]))
    story.append(metric_table)

    story.append(Spacer(1, 0.8 * cm))
    story.append(Paragraph('Qué te ahorra concretamente', style_h2))

    saving_rows = []
    for s in data["savings"]:
        status_label = "Eliminado" if s["status"] == "eliminado" else "Sigue manual"
        saving_rows.append([s["item"], status_label])

    saving_table = Table(saving_rows, colWidths=[12 * cm, 3.8 * cm])
    style_cmds = [
        ('FONT', (0, 0), (-1, -1), 'Helvetica', 10),
        ('TEXTCOLOR', (0, 0), (0, -1), COLOR_TEXT),
        ('FONT', (1, 0), (1, -1), 'Helvetica-Bold', 9),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LINEABOVE', (0, 0), (-1, 0), 0.5, COLOR_LIGHT_BORDER),
        ('LINEBELOW', (0, 0), (-1, -1), 0.5, COLOR_LIGHT_BORDER),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]
    for i, s in enumerate(data["savings"]):
        color = COLOR_BADGE_COWORK if s["status"] == "eliminado" else COLOR_MUTED
        style_cmds.append(('TEXTCOLOR', (1, i), (1, i), color))
    saving_table.setStyle(TableStyle(style_cmds))
    story.append(saving_table)
    story.append(PageBreak())

    # ---------- CÓMO SE VE TU DÍA A DÍA ----------
    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph('— CÓMO SE VE TU DÍA A DÍA', style_cover_label))
    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph(
        data.get("daily_h1", 'Flujo de uso.'),
        style_h1
    ))

    story.append(Paragraph(
        data.get("daily_intro",
                 'Cuando tengas que ejecutar este proceso, esto es lo que vas a hacer.'),
        style_body
    ))
    story.append(Spacer(1, 0.5 * cm))

    for i, step in enumerate(data["daily_steps"], start=1):
        story.append(_make_step(i, step))

    story.append(PageBreak())

    # ---------- PASO A PASO PARA IMPLEMENTARLO ----------
    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph('— PASO A PASO PARA IMPLEMENTARLO', style_cover_label))
    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph('Setup inicial<br/><i>una sola vez.</i>', style_h1))

    setup_time = data.get("setup_time_estimate", "30-45 minutos")
    story.append(Paragraph(
        f'Esto se hace una vez. Tiempo estimado total: {setup_time}.',
        style_body
    ))
    story.append(Spacer(1, 0.5 * cm))

    for i, step in enumerate(data["setup_steps"], start=1):
        story.append(_make_step(i, step))

    story.append(PageBreak())

    # ---------- REQUISITOS Y NOTAS ----------
    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph('— REQUISITOS Y NOTAS', style_cover_label))
    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph('Lo último.', style_h1))

    story.append(Paragraph('Requisitos', style_h2))
    req_data = [[r["label"], r["value"]] for r in data["requirements"]]
    req_table = Table(req_data, colWidths=[3.8 * cm, 12 * cm])
    req_table.setStyle(TableStyle([
        ('FONT', (0, 0), (0, -1), 'Helvetica-Bold', 10),
        ('FONT', (1, 0), (1, -1), 'Helvetica', 10),
        ('TEXTCOLOR', (0, 0), (-1, -1), COLOR_TEXT),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LINEBELOW', (0, 0), (-1, -1), 0.5, COLOR_LIGHT_BORDER),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
    ]))
    story.append(req_table)

    if data["notes"]:
        story.append(Spacer(1, 1 * cm))
        story.append(Paragraph('Notas', style_h2))
        for note in data["notes"]:
            story.append(Paragraph(f'<b>{note["title"]}</b>', style_step_body))
            story.append(Paragraph(note["body"], style_step_body))
            story.append(Spacer(1, 0.3 * cm))

    cover_fn = _make_cover_page_fn()
    regular_fn = _make_regular_page_fn(data["header_short_name"])
    doc.build(story, onFirstPage=cover_fn, onLaterPages=regular_fn)
    return output_path


if __name__ == '__main__':
    # Smoke test mínimo
    test_data = {
        "process_name": "Test",
        "process_title_h1": "Test<br/>process.",
        "user_name": "Usuario Test",
        "company": "Empresa Test",
        "date": "Mayo 2026",
        "header_short_name": "TEST",
        "solution_summary": "Solución de prueba.",
        "optimization_percentage": 50,
        "savings": [
            {"item": "Item eliminado", "status": "eliminado"},
            {"item": "Item manual", "status": "manual"},
        ],
        "daily_steps": [
            {"title": "Paso 1", "body": "Body del paso 1.", "badges": ["Manual"]},
            {"title": "Paso 2 con prompt", "body": "Body.", "badges": ["Cowork"],
             "prompt": "Prompt de prueba", "prompt_label": "Prompt de prueba"},
        ],
        "setup_steps": [
            {"title": "Setup 1", "body": "Crear el project.",
             "badges": ["Cowork"], "prompt": "Instrucciones del proyecto",
             "prompt_label": "Instrucciones"},
            {"title": "Conectar Outlook", "body": "Conectar Microsoft 365.",
             "badges": ["Cowork"], "is_connector": True},
        ],
        "requirements": [
            {"label": "Plan", "value": "Claude Pro mínimo"},
        ],
        "notes": [
            {"title": "Nota 1", "body": "Cuerpo de la nota."},
        ],
    }
    build_pdf(test_data, "/tmp/test_automatizador.pdf")
    print("Test PDF generado: /tmp/test_automatizador.pdf")
