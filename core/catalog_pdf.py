"""
Branded PDF Product Catalogue generator for Glovus Nutrasoft LLP.
Builds a crisp multi-page A4 catalogue covering all 334 formulations from
core.catalog_data grouped cleanly by the 8 therapeutic segments.
"""
from __future__ import annotations

import os
from html import escape
from pathlib import Path

from django.conf import settings
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from core.catalog_data import CATALOG_ENTRIES, SEGMENTS

NAVY = colors.HexColor("#062653")
NAVY_SOFT = colors.HexColor("#0D3B7A")
GOLD = colors.HexColor("#D9A441")
GOLD_LIGHT = colors.HexColor("#FDF7EA")
TEXT_DARK = colors.HexColor("#17243A")
TEXT_MUTED = colors.HexColor("#54637A")
BG_LIGHT = colors.HexColor("#F7F8FA")
BORDER = colors.HexColor("#DCE3EC")

DEFAULT_PDF_PATH = Path(settings.BASE_DIR) / "static" / "docs" / "Glovus_Nutrasoft_LLP_Product_Catalogue.pdf"


def _clean_dosage_label(header: str) -> str:
    """Turn label-claim header like 'Each Soft Gelatin Capsule Contains' into concise dosage label."""
    h = (header or "").strip()
    hl = h.lower()
    if "soft" in hl:
        base = "Soft Gelatin Capsule"
    elif "effervescent" in hl:
        base = "Effervescent Tablet"
    elif "film coated" in hl:
        base = "Film-Coated Tablet"
    elif "tablet" in hl:
        base = "Tablet"
    elif "sachet" in hl:
        if "20" in hl:
            base = "20 g Oral Sachet"
        elif "10" in hl:
            base = "10 g Oral Sachet"
        elif "4" in hl:
            base = "4 g Oral Sachet"
        elif "5" in hl:
            base = "5 g Oral Sachet"
        else:
            base = "Oral Sachet"
    elif "veg" in hl:
        base = "Vegetarian HPMC Capsule"
    else:
        base = "Hard Gelatin Capsule"

    if "serving size" in hl:
        idx = hl.find("(")
        if idx != -1:
            note = h[idx:].strip()
            return f"{base}\n{note}"
    return base


def _draw_cover_page(canvas, doc):
    """Draw decorative navy/gold borders on the cover page."""
    canvas.saveState()
    w, h = A4
    # Top navy header bar
    canvas.setFillColor(NAVY)
    canvas.rect(0, h - 18 * mm, w, 18 * mm, stroke=0, fill=1)
    # Gold hairline below bar
    canvas.setFillColor(GOLD)
    canvas.rect(0, h - 19.5 * mm, w, 1.5 * mm, stroke=0, fill=1)
    # Bottom navy footer band
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, w, 14 * mm, stroke=0, fill=1)
    canvas.setFillColor(GOLD)
    canvas.rect(0, 14 * mm, w, 1.2 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 8.5)
    canvas.drawCentredString(
        w / 2.0,
        5.2 * mm,
        "GLOVUS NUTRASOFT LLP  |  WHO-GMP & ISO CERTIFIED  |  AHMEDABAD, INDIA",
    )
    canvas.restoreState()


def _draw_interior_page(canvas, doc):
    """Draw running header and footer with page numbering on interior pages."""
    canvas.saveState()
    w, h = A4
    margin_x = 14 * mm

    # Running header
    canvas.setFillColor(NAVY)
    canvas.setFont("Helvetica-Bold", 8.5)
    canvas.drawString(margin_x, h - 11.5 * mm, "GLOVUS NUTRASOFT LLP — PRODUCT CATALOGUE")

    canvas.setFillColor(TEXT_MUTED)
    canvas.setFont("Helvetica", 8)
    canvas.drawRightString(w - margin_x, h - 11.5 * mm, "WHO-GMP & ISO Certified Manufacturing")

    canvas.setStrokeColor(GOLD)
    canvas.setLineWidth(1.0)
    canvas.line(margin_x, h - 14 * mm, w - margin_x, h - 14 * mm)

    # Running footer
    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.6)
    canvas.line(margin_x, 12.5 * mm, w - margin_x, 12.5 * mm)

    canvas.setFillColor(TEXT_MUTED)
    canvas.setFont("Helvetica", 7.8)
    canvas.drawString(
        margin_x,
        7.5 * mm,
        "White Label  •  Private Label  •  Third-Party Supply   |   +91 9016209471   |   info.glovusnutrasoft@gmail.com",
    )
    canvas.setFillColor(NAVY)
    canvas.setFont("Helvetica-Bold", 8)
    canvas.drawRightString(w - margin_x, 7.5 * mm, f"Page {doc.page}")
    canvas.restoreState()


def generate_catalogue_pdf(output_path: str | os.PathLike | None = None) -> Path:
    """Render the full branded Glovus Nutrasoft LLP product catalogue PDF."""
    target = Path(output_path) if output_path else DEFAULT_PDF_PATH
    target.parent.mkdir(parents=True, exist_ok=True)

    styles = getSampleStyleSheet()
    style_title = ParagraphStyle(
        "GnTitle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=24,
        leading=29,
        textColor=NAVY,
        alignment=TA_CENTER,
        spaceAfter=6,
    )
    style_subtitle = ParagraphStyle(
        "GnSub",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=11,
        leading=15,
        textColor=TEXT_MUTED,
        alignment=TA_CENTER,
        spaceAfter=14,
    )
    style_pill = ParagraphStyle(
        "GnPill",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9,
        leading=12,
        textColor=NAVY,
        alignment=TA_CENTER,
    )
    style_section_title = ParagraphStyle(
        "GnSecTitle",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12.5,
        leading=16,
        textColor=colors.white,
    )
    style_section_count = ParagraphStyle(
        "GnSecCount",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9,
        leading=12,
        textColor=GOLD,
        alignment=2,
    )
    style_th = ParagraphStyle(
        "GnTh",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.5,
        leading=11,
        textColor=NAVY,
    )
    style_code = ParagraphStyle(
        "GnCode",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.2,
        leading=11,
        textColor=NAVY,
    )
    style_dosage = ParagraphStyle(
        "GnDosage",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8,
        leading=10.5,
        textColor=TEXT_DARK,
    )
    style_comp = ParagraphStyle(
        "GnComp",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.2,
        leading=11.2,
        textColor=TEXT_DARK,
    )
    style_toc_cell = ParagraphStyle(
        "GnToc",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9.2,
        leading=13,
        textColor=TEXT_DARK,
    )

    doc = SimpleDocTemplate(
        str(target),
        pagesize=A4,
        leftMargin=14 * mm,
        rightMargin=14 * mm,
        topMargin=18 * mm,
        bottomMargin=16 * mm,
        title="Glovus Nutrasoft LLP — Product & Formulation Catalogue",
        author="Glovus Nutrasoft LLP",
    )

    story: list = []

    # ------------------------------------------------------------------
    # COVER PAGE
    # ------------------------------------------------------------------
    story.append(Spacer(1, 8 * mm))
    logo_path = Path(settings.BASE_DIR) / "static" / "img" / "glovus-logo.png"
    if logo_path.exists():
        img = Image(str(logo_path))
        aspect = img.imageHeight / float(img.imageWidth or 1)
        img_w = 56 * mm
        img.drawWidth = img_w
        img.drawHeight = img_w * aspect
        img.hAlign = "CENTER"
        story.append(img)
        story.append(Spacer(1, 5 * mm))

    story.append(Paragraph("GLOVUS NUTRASOFT LLP", style_title))
    story.append(
        Paragraph(
            "Complete Pharmaceutical &amp; Nutraceutical Formulation Catalogue<br/>"
            "<font size='9.5' color='#D9A441'><b>334+ Market-Ready &amp; Custom Formulations Across 8 Therapeutic Segments</b></font>",
            style_subtitle,
        )
    )

    # Capabilities bar
    cap_table = Table(
        [[
            Paragraph(
                "Softgel Capsules  •  Film-Coated &amp; Effervescent Tablets  •  "
                "Hard Gelatin / HPMC Capsules  •  Oral Sachets  •  Oral Liquid Syrups",
                style_pill,
            )
        ]],
        colWidths=[182 * mm],
    )
    cap_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), GOLD_LIGHT),
            ("BOX", (0, 0), (-1, -1), 0.9, GOLD),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ])
    )
    story.append(cap_table)
    story.append(Spacer(1, 7 * mm))

    # Group entries by segment preserving order
    grouped: dict[str, list[tuple]] = {slug: [] for slug, _ in SEGMENTS}
    for entry in CATALOG_ENTRIES:
        grouped[entry[0]].append(entry)

    # Portfolio Index / Table of Contents
    toc_rows = [[
        Paragraph("<b>#</b>", style_th),
        Paragraph("<b>Therapeutic Segment</b>", style_th),
        Paragraph("<b>Dosage Forms Covered</b>", style_th),
        Paragraph("<b>Formulations</b>", style_th),
    ]]
    for idx, (seg_slug, seg_label) in enumerate(SEGMENTS, start=1):
        entries = grouped[seg_slug]
        forms = sorted({_clean_dosage_label(e[2]).split("\n")[0] for e in entries})
        toc_rows.append([
            Paragraph(f"<b>0{idx}</b>", style_code),
            Paragraph(f"<b>{escape(seg_label)}</b>", style_toc_cell),
            Paragraph(", ".join(forms), style_toc_cell),
            Paragraph(f"<b>{len(entries)} Items</b>", style_code),
        ])

    toc_table = Table(toc_rows, colWidths=[12 * mm, 58 * mm, 84 * mm, 28 * mm])
    toc_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), BG_LIGHT),
            ("LINEBELOW", (0, 0), (-1, 0), 1.2, NAVY),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BG_LIGHT]),
            ("GRID", (0, 0), (-1, -1), 0.4, BORDER),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ])
    )
    story.append(toc_table)
    story.append(Spacer(1, 8 * mm))

    # Plant & Contact Box on Cover
    contact_box = Table(
        [[
            Paragraph(
                "<b>Manufacturing Plant &amp; Corporate Office:</b> "
                "11, Paradise I Park, Chacharvadi Vasna, Ahmedabad (Guj.) 382213, India<br/>"
                "<b>Phone / WhatsApp:</b> +91 9016209471   |   "
                "<b>Email:</b> info.glovusnutrasoft@gmail.com   |   "
                "<b>Web:</b> www.glovusnutrasoft.com<br/>"
                "<font color='#54637A' size='8'>Available for White Label, Private Label, Contract Manufacturing &amp; International Exports (8+ Countries).</font>",
                ParagraphStyle("CoverFoot", parent=styles["Normal"], fontSize=8.8, leading=13, textColor=TEXT_DARK, alignment=TA_LEFT),
            )
        ]],
        colWidths=[182 * mm],
    )
    contact_box.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), BG_LIGHT),
            ("BOX", (0, 0), (-1, -1), 0.8, NAVY),
            ("TOPPADDING", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ])
    )
    story.append(contact_box)
    story.append(PageBreak())

    # ------------------------------------------------------------------
    # THERAPEUTIC SEGMENTS (8 SECTIONS, 334 FORMULATIONS)
    # ------------------------------------------------------------------
    for sec_idx, (seg_slug, seg_label) in enumerate(SEGMENTS, start=1):
        entries = grouped[seg_slug]

        banner = Table(
            [[
                Paragraph(f"SECTION 0{sec_idx}  •  {escape(seg_label.upper())}", style_section_title),
                Paragraph(f"{len(entries)} Formulations", style_section_count),
            ]],
            colWidths=[142 * mm, 40 * mm],
        )
        banner.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), NAVY),
                ("LINEBELOW", (0, 0), (-1, -1), 2.0, GOLD),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ])
        )
        story.append(banner)
        story.append(Spacer(1, 2.5 * mm))

        rows = [[
            Paragraph("Code", style_th),
            Paragraph("Dosage Form", style_th),
            Paragraph("Label Claim &amp; Active Ingredients Composition", style_th),
        ]]

        for _, ref_code, header, ingredients, optional_title in entries:
            dosage_text = escape(_clean_dosage_label(header)).replace("\n", "<br/>")
            if optional_title:
                dosage_text = f"{dosage_text}<br/><font color='#062653' size='7.5'><i>{escape(optional_title)}</i></font>"

            bullets = "<br/>".join(f"• {escape(item)}" for item in ingredients)
            comp_html = f"<font color='#54637A' size='7.5'><i>{escape(header)}:</i></font><br/>{bullets}"

            rows.append([
                Paragraph(escape(ref_code), style_code),
                Paragraph(dosage_text, style_dosage),
                Paragraph(comp_html, style_comp),
            ])

        sec_table = Table(
            rows,
            colWidths=[18 * mm, 44 * mm, 120 * mm],
            repeatRows=1,
            splitByRow=1,
        )
        sec_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), GOLD_LIGHT),
                ("LINEBELOW", (0, 0), (-1, 0), 1.0, NAVY),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BG_LIGHT]),
                ("GRID", (0, 0), (-1, -1), 0.35, BORDER),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 4.5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
            ])
        )
        story.append(sec_table)
        if sec_idx < len(SEGMENTS):
            story.append(PageBreak())

    doc.build(story, onFirstPage=_draw_cover_page, onLaterPages=_draw_interior_page)
    return target
