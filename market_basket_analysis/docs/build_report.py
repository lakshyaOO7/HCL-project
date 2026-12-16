from pathlib import Path
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted, PageBreak

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "PROJECT_REPORT.md"
OUTPUT = ROOT / "docs" / "Market_Basket_Analysis_Project_Report.pdf"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold",
                          fontSize=23, leading=29, textColor=colors.HexColor("#17365D"),
                          alignment=TA_CENTER, spaceAfter=12))
styles.add(ParagraphStyle(name="H1Custom", parent=styles["Heading1"], fontSize=16, leading=20,
                          textColor=colors.HexColor("#17365D"), spaceBefore=13, spaceAfter=7))
styles.add(ParagraphStyle(name="H2Custom", parent=styles["Heading2"], fontSize=12, leading=15,
                          textColor=colors.HexColor("#24527A"), spaceBefore=9, spaceAfter=5))
styles.add(ParagraphStyle(name="BodyCustom", parent=styles["BodyText"], fontSize=9.3,
                          leading=13.5, spaceAfter=6))
styles.add(ParagraphStyle(name="BulletCustom", parent=styles["BodyText"], fontSize=9.2,
                          leading=13, leftIndent=13, firstLineIndent=-8, spaceAfter=3))
styles.add(ParagraphStyle(name="SmallCustom", parent=styles["BodyText"], fontSize=8,
                          leading=11, textColor=colors.HexColor("#555555")))

def inline_markup(text):
    safe = escape(text)
    safe = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", safe)
    safe = re.sub(r"`([^`]+)`", r"<font name='Courier'>\1</font>", safe)
    safe = re.sub(r"\*(.+?)\*", r"<i>\1</i>", safe)
    return safe

def footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setStrokeColor(colors.HexColor("#D9E2F3"))
    canvas.line(18*mm, 15*mm, w-18*mm, 15*mm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#667085"))
    canvas.drawString(18*mm, 10*mm, "Market Basket Analysis | Project 3 | CSE-AIML")
    canvas.drawRightString(w-18*mm, 10*mm, f"Page {doc.page}")
    canvas.restoreState()

source = SOURCE.read_text(encoding="utf-8")
story = []
in_code = False
code_lines = []
first_title = True
for raw in source.splitlines():
    line = raw.rstrip()
    if line.startswith("```"):
        if not in_code:
            in_code = True
            code_lines = []
        else:
            story.append(Preformatted("\n".join(code_lines), styles["Code"]))
            story.append(Spacer(1, 5))
            in_code = False
        continue
    if in_code:
        code_lines.append(line)
        continue
    if not line.strip():
        continue
    if line.startswith((
        "**Project number:**", "**Student name:**", "**Roll number:**",
        "**Branch:**", "**Academic year:**", "**Domain:**",
        "**Technology:**", "**Repository:**"
    )):
        continue
    if line.startswith("> "):
        story.append(Paragraph("<b>Note:</b> " + inline_markup(line[2:]), styles["SmallCustom"]))
        story.append(Spacer(1, 5))
    elif line.startswith("# "):
        if first_title:
            story.append(Spacer(1, 35*mm))
            story.append(Paragraph(inline_markup(line[2:]), styles["CoverTitle"]))
            story.append(Paragraph("Professional Technical Project Report", styles["H2Custom"]))
            story.append(Spacer(1, 8))
            from reportlab.platypus import Table, TableStyle
            cover_rows = [
                ["Project Number", "3"],
                ["Student Name", "Lakshya Singh Tomer"],
                ["Roll Number", "2500321530105"],
                ["Branch", "CSE-AIML"],
                ["Academic Year", "2nd Year"],
                ["Domain", "Retail and e-commerce"],
                ["Technology Stack", "Python · Oracle SQL · Power BI"],
                ["Repository", "github.com/lakshyaOO7/HCL-project"],
            ]
            cover_table = Table(cover_rows, colWidths=[42*mm, 108*mm], rowHeights=[7*mm]*8)
            cover_table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EAF0F8")),
                ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#202124")),
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#B8C9DF")),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ]))
            story.append(cover_table)
            story.append(Spacer(1, 12))
            first_title = False
        else:
            story.append(Paragraph(inline_markup(line[2:]), styles["H1Custom"]))
    elif line.startswith("## "):
        story.append(Paragraph(inline_markup(line[3:]), styles["H1Custom"]))
    elif line.startswith("### "):
        story.append(Paragraph(inline_markup(line[4:]), styles["H2Custom"]))
    elif line.startswith("- "):
        story.append(Paragraph("&bull; " + inline_markup(line[2:]), styles["BulletCustom"]))
    elif re.match(r"^\d+\. ", line):
        story.append(Paragraph(inline_markup(line), styles["BulletCustom"]))
    else:
        story.append(Paragraph(inline_markup(line), styles["BodyCustom"]))

doc = SimpleDocTemplate(str(OUTPUT), pagesize=A4, rightMargin=18*mm, leftMargin=18*mm,
                        topMargin=18*mm, bottomMargin=22*mm,
                        title="Market Basket Analysis - Project Report",
                        author="CSE-AIML Project")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(f"Generated {OUTPUT}")
