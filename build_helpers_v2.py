"""
Script to generate the complete, professional, technically verified minor project synopsis
for "AI-Powered Banking Credit Risk Intelligence & Decision Support System" (BankRisk AI).
Institutional affiliation: Shri Ram Group of Institutions (SRGI), Jabalpur.
Affiliated to: Rajiv Gandhi Proudyogiki Vishwavidyalaya (RGPV), Bhopal.
"""

import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE_DIR = r"C:\Users\Saurabh Sen\Desktop\Banking_credit_risk"
ASSETS_DIR = os.path.join(BASE_DIR, "synopsis_assets")
DIAGRAMS_PNG_DIR = os.path.join(BASE_DIR, "diagrams_png")
OUTPUT_DOCX = os.path.join(BASE_DIR, "AI_Powered_Banking_Credit_Risk_Intelligence_Synopsis.docx")
OUTPUT_PDF = os.path.join(BASE_DIR, "AI_Powered_Banking_Credit_Risk_Intelligence_Synopsis.pdf")

# Palette constants
COLOR_NAVY = RGBColor(0, 32, 96)        # #002060
COLOR_SLATE_NAVY = RGBColor(0, 51, 102) # #003366
COLOR_DEEP_BLUE = RGBColor(27, 54, 93)  # #1B365D
COLOR_BODY = RGBColor(34, 34, 34)       # #222222
COLOR_MUTED = RGBColor(100, 100, 100)   # #646464
COLOR_WHITE = RGBColor(255, 255, 255)
HEX_NAVY = "002060"
HEX_ALT_ROW = "F8FAFC"
HEX_BORDER = "CBD5E1"

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    for child in list(tcPr):
        if child.tag.endswith('shd'):
            tcPr.remove(child)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=120, bottom=120, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    for child in list(tcPr):
        if child.tag.endswith('tcMar'):
            tcPr.remove(child)
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def set_table_borders(table, color="CBD5E1", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    for child in list(tblPr):
        if child.tag.endswith('tblBorders'):
            tblPr.remove(child)
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
            <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def format_cell_text(cell, font_name="Times New Roman", font_size=10, bold=False, color=COLOR_BODY, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.15, space_after=2):
    for p in cell.paragraphs:
        p.alignment = align
        p.paragraph_format.line_spacing = line_spacing
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(space_after)
        for r in p.runs:
            r.font.name = font_name
            r.font.size = Pt(font_size)
            r.font.bold = bold
            r.font.color.rgb = color

def add_styled_heading1(doc, title, add_break=True):
    if add_break:
        doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    
    # Bottom border line
    pPr = p._element.get_or_add_pPr()
    pBdr = parse_xml(f'''
        <w:pBdr {nsdecls("w")}>
            <w:bottom w:val="single" w:sz="12" w:space="4" w:color="{HEX_NAVY}"/>
        </w:pBdr>
    ''')
    pPr.append(pBdr)

    run = p.add_run(title)
    run.font.name = "Times New Roman"
    run.font.size = Pt(15.5)
    run.font.bold = True
    run.font.color.rgb = COLOR_NAVY
    return p

def add_styled_heading2(doc, title):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True

    run = p.add_run(title)
    run.font.name = "Times New Roman"
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = COLOR_SLATE_NAVY
    return p

def add_styled_heading3(doc, title):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True

    run = p.add_run(title)
    run.font.name = "Times New Roman"
    run.font.size = Pt(11.5)
    run.font.bold = True
    run.font.color.rgb = COLOR_DEEP_BLUE
    return p

def add_body_p(doc, text, bold_prefix=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(5)

    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(11.5)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_DEEP_BLUE
    
    r_body = p.add_run(text)
    r_body.font.name = "Times New Roman"
    r_body.font.size = Pt(11.5)
    r_body.font.color.rgb = COLOR_BODY
    return p

def add_bullet_p(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(3)

    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(11)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_DEEP_BLUE
    
    r_body = p.add_run(text)
    r_body.font.name = "Times New Roman"
    r_body.font.size = Pt(11)
    r_body.font.color.rgb = COLOR_BODY
    return p

def add_note_p(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(9.5)
    r.font.italic = True
    r.font.color.rgb = COLOR_MUTED
    return p

def add_styled_table(doc, headers, data, col_widths=None, center_first_col=False):
    num_rows = len(data) + 1
    num_cols = len(headers)
    table = doc.add_table(rows=num_rows, cols=num_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Repeat header row
    header_trPr = table.rows[0]._tr.get_or_add_trPr()
    header_trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

    # Format header
    for c_idx, h_text in enumerate(headers):
        cell = table.rows[0].cells[c_idx]
        cell.text = h_text
        set_cell_background(cell, HEX_NAVY)
        set_cell_margins(cell, top=120, bottom=120, left=140, right=140)
        align = WD_ALIGN_PARAGRAPH.CENTER if (c_idx == 0 and center_first_col) else WD_ALIGN_PARAGRAPH.LEFT
        format_cell_text(cell, font_name="Times New Roman", font_size=10, bold=True, color=COLOR_WHITE, align=align)

    # Format data rows
    for r_idx, row_values in enumerate(data):
        row = table.rows[r_idx + 1]
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        bg = HEX_ALT_ROW if r_idx % 2 == 0 else "FFFFFF"

        for c_idx, val in enumerate(row_values):
            cell = row.cells[c_idx]
            cell.text = str(val)
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
            align = WD_ALIGN_PARAGRAPH.CENTER if (c_idx == 0 and center_first_col) else WD_ALIGN_PARAGRAPH.LEFT
            bold = True if (c_idx == 0 and center_first_col) else False
            format_cell_text(cell, font_name="Times New Roman", font_size=9.5, bold=bold, color=COLOR_BODY, align=align)

    # Set widths if specified
    if col_widths and len(col_widths) == num_cols:
        for r in table.rows:
            for c_idx, w in enumerate(col_widths):
                r.cells[c_idx].width = w

    set_table_borders(table, color=HEX_BORDER, sz="4", val="single")
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(6)
    return table

def add_diagram_figure(doc, img_path, caption_text, note_text=None, width=Inches(6.0), add_page_break=False):
    if add_page_break:
        doc.add_page_break()
    
    if os.path.exists(img_path):
        img_p = doc.add_paragraph()
        img_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        img_p.paragraph_format.space_before = Pt(10)
        img_p.paragraph_format.space_after = Pt(6)
        img_p.paragraph_format.keep_with_next = True
        run = img_p.add_run()
        run.add_picture(img_path, width=width)
    else:
        print(f"Warning: Image not found at {img_path}")

    cap_p = doc.add_paragraph()
    cap_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap_p.paragraph_format.space_before = Pt(4)
    cap_p.paragraph_format.space_after = Pt(3)
    cap_p.paragraph_format.keep_with_next = True
    r_cap = cap_p.add_run(caption_text)
    r_cap.font.name = "Times New Roman"
    r_cap.font.size = Pt(10.5)
    r_cap.font.bold = True
    r_cap.font.color.rgb = COLOR_NAVY

    if note_text:
        add_note_p(doc, note_text)

print("Setup completed. Ready to build synopsis document.")
