import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

SOURCE_DOCX = r"C:\Users\Saurabh Sen\.gemini\antigravity\brain\f11c234e-f879-42ea-a93c-7ca48bfcf6af\.user_uploaded\media_1795092832028_7a4c22ff.docx"
DIAGRAMS_DIR = r"C:\Users\Saurabh Sen\Desktop\Banking_credit_risk\extracted_diagrams"
OUTPUT_DOCX = r"C:\Users\Saurabh Sen\Desktop\Banking_credit_risk\AI_Powered_Banking_Credit_Risk_Intelligence_Synopsis.docx"
OUTPUT_PDF = r"C:\Users\Saurabh Sen\Desktop\Banking_credit_risk\AI_Powered_Banking_Credit_Risk_Intelligence_Synopsis.pdf"

COLOR_NAVY = RGBColor(0, 32, 96)        # #002060 - Main Chapter Headings
COLOR_SLATE_NAVY = RGBColor(0, 51, 102) # #003366 - Section Headings
COLOR_DEEP_BLUE = RGBColor(27, 54, 93)  # #1B365D - Subheadings
COLOR_BODY = RGBColor(34, 34, 34)       # #222222 - Body text
COLOR_MUTED = RGBColor(90, 90, 90)      # #5A5A5A - Muted notes / captions
COLOR_BORDER = "CBD5E1"                 # Light Slate Gray for borders
HEX_NAVY = "002060"
HEX_ALT_ROW = "F8FAFC"                  # Very subtle cool slate/blue tint
HEX_CARD_BG = "F1F5F9"                  # Card background

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    for child in list(tcPr):
        if child.tag.endswith('shd'):
            tcPr.remove(child)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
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

def make_box_borders(table, color="002060", sz="12"):
    tblPr = table._tbl.tblPr
    for child in list(tblPr):
        if child.tag.endswith('tblBorders'):
            tblPr.remove(child)
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideH w:val="none"/>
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

def create_styled_table(doc, src_table, is_toc=False):
    num_rows = len(src_table.rows)
    num_cols = len(src_table.columns)
    
    table = doc.add_table(rows=num_rows, cols=num_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Repeat header row on every page
    header_trPr = table.rows[0]._tr.get_or_add_trPr()
    header_trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

    # Copy content
    for r_idx, s_row in enumerate(src_table.rows):
        d_row = table.rows[r_idx]
        
        # Don't split row across pages
        trPr = d_row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

        for c_idx, s_cell in enumerate(s_row.cells):
            d_cell = d_row.cells[c_idx]
            d_cell.text = s_cell.text.strip()
            
            # Margins
            set_cell_margins(d_cell, top=100, bottom=100, left=140, right=140)
            d_cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

            # Header styling
            if r_idx == 0:
                set_cell_background(d_cell, HEX_NAVY)
                format_cell_text(d_cell, font_name="Times New Roman", font_size=10.5, bold=True, color=RGBColor(255, 255, 255), align=WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 and num_cols > 2 else WD_ALIGN_PARAGRAPH.LEFT)
            else:
                # Body row styling
                bg = HEX_ALT_ROW if r_idx % 2 == 0 else "FFFFFF"
                set_cell_background(d_cell, bg)
                
                # Alignments
                if num_cols == 2 and c_idx == 0 and (is_toc or "FR-" in d_cell.text or "TC-" in d_cell.text):
                    align = WD_ALIGN_PARAGRAPH.CENTER
                elif num_cols > 2 and c_idx == 0 and len(d_cell.text) <= 8:
                    align = WD_ALIGN_PARAGRAPH.CENTER
                else:
                    align = WD_ALIGN_PARAGRAPH.LEFT
                    
                bold = False
                if c_idx == 0 and ("ID" in src_table.rows[0].cells[0].text or "Test" in src_table.rows[0].cells[0].text or "Component" in src_table.rows[0].cells[0].text):
                    bold = True
                
                format_cell_text(d_cell, font_name="Times New Roman", font_size=10, bold=bold, color=COLOR_BODY, align=align)

    set_table_borders(table, color=COLOR_BORDER, sz="4", val="single")
    
    # Empty space after table
    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_before = Pt(0)
    p_after.paragraph_format.space_after = Pt(6)
    return table

print("Table styler ready.")
