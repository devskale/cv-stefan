#!/usr/bin/env python3
"""
Rendert src/Stefan_Waldherr_CV.yaml → professionelles DOCX.
Layout: schlicht, Arial, klare Hierarchie, keine Spielereien.
"""
import sys
from pathlib import Path
import yaml
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION

ROOT = Path(__file__).resolve().parent.parent
YAML_PATH = ROOT / "src" / "Stefan_Waldherr_CV.yaml"
OUT_PATH = ROOT / "src" / "rendercv_output" / "Stefan_Waldherr_Lebenslauf.docx"

FONT = "Arial"
COLOR_DARK = RGBColor(0x1A, 0x1A, 0x1A)
COLOR_ACCENT = RGBColor(0x2C, 0x3E, 0x50)


def set_cell_font(run, size=10, bold=False, color=COLOR_DARK):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color


def add_heading(doc, text, size=13):
    p = doc.add_paragraph()
    p.space_before = Pt(14)
    p.space_after = Pt(4)
    run = p.add_run(text.upper())
    set_cell_font(run, size=size, bold=True, color=COLOR_ACCENT)
    # Unterteilungslinie
    pPr = p._p.get_or_add_pPr()
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "2")
    bottom.set(qn("w:color"), "2C3E50")
    pBdr.append(bottom)
    pPr.append(pBdr)
    return p


def add_normal(doc, text, size=10, bold=False, italic=False, space_after=2):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    set_cell_font(run, size=size, bold=bold)
    run.italic = italic
    return p


def add_bullet(doc, text, size=10):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(text)
    set_cell_font(run, size=size)
    return p


def main():
    with open(YAML_PATH, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    cv = data["cv"]
    doc = Document()

    # --- Seitenränder ---
    for section in doc.sections:
        section.top_margin = Cm(1.8)
        section.bottom_margin = Cm(1.8)
        section.left_margin = Cm(2.0)
        section.right_margin = Cm(2.0)

    # --- Standard-Stil ---
    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(10)
    style.font.color.rgb = COLOR_DARK

    # --- Kopf: Name ---
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(cv["name"])
    set_cell_font(run, size=22, bold=True, color=COLOR_DARK)

    # --- Kontaktdaten ---
    contact_parts = []
    if "location" in cv:
        contact_parts.append(cv["location"])
    if "phone" in cv:
        contact_parts.append(cv["phone"])
    if "email" in cv:
        contact_parts.append(cv["email"])
    if "website" in cv:
        contact_parts.append(cv["website"])
    if contact_parts:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(8)
        run = p.add_run("  ·  ".join(contact_parts))
        set_cell_font(run, size=10, color=COLOR_ACCENT)

    # --- Sektionen ---
    for section_name, entries in cv.get("sections", {}).items():
        add_heading(doc, section_name)

        for entry in entries:
            if isinstance(entry, str):
                # Einfache Bullet-Liste
                add_bullet(doc, entry)
                continue

            # Eintrag mit Struktur (company/institution)
            title_org = entry.get("company") or entry.get("institution", "")
            position = entry.get("position") or entry.get("degree") or entry.get("area", "")

            # Kopfzeile: Position @ Organisation
            if title_org and position:
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(6)
                p.paragraph_format.space_after = Pt(0)
                run = p.add_run(position)
                set_cell_font(run, size=11, bold=True)
            elif title_org:
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(6)
                p.paragraph_format.space_after = Pt(0)
                run = p.add_run(title_org)
                set_cell_font(run, size=11, bold=True)

            # Zweite Zeile: Organisation (falls Position oben steht)
            if title_org and position:
                p = doc.add_paragraph()
                p.paragraph_format.space_after = Pt(0)
                run = p.add_run(title_org)
                set_cell_font(run, size=10, color=COLOR_ACCENT)

            # Ort + Zeitraum
            meta_parts = []
            if "location" in entry:
                meta_parts.append(entry["location"])
            start = entry.get("start_date", "")
            end = entry.get("end_date", "")
            if start or end:
                start_s = str(start) if start else ""
                end_s = str(end) if end else "heute"
                if end_s == "present":
                    end_s = "heute"
                meta_parts.append(f"{start_s} – {end_s}")
            if meta_parts:
                p = doc.add_paragraph()
                p.paragraph_format.space_after = Pt(2)
                run = p.add_run(" · ".join(meta_parts))
                set_cell_font(run, size=9, color=COLOR_ACCENT)
                run.italic = True

            # Highlights
            for h in entry.get("highlights", []):
                add_bullet(doc, h)

    # --- Speichern ---
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    print(f"✓ DOCX erstellt: {OUT_PATH}")


if __name__ == "__main__":
    main()
