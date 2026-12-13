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

# Color constants
COLOR_NAVY = RGBColor(0, 32, 96)        # #002060 - Main Headings
COLOR_SLATE_NAVY = RGBColor(0, 51, 102) # #003366 - Section Headings
COLOR_DEEP_BLUE = RGBColor(27, 54, 93)  # #1B365D - Subheadings
COLOR_BODY = RGBColor(34, 34, 34)       # #222222 - Body text
COLOR_MUTED = RGBColor(100, 100, 100)   # #646464 - Captions / notes
HEX_NAVY = "002060"
HEX_ALT_ROW = "F4F7FB"
HEX_BORDER = "B0C4DE"

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    # Remove existing shd if any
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

def set_table_borders(table, color="B0C4DE", sz="4", val="single"):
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

def add_header_footer(doc):
    for s_idx, section in enumerate(doc.sections):
        section.different_first_page_header_footer = True
        
        # Header for normal pages
        header = section.header
        hp = header.paragraphs[0]
        hp.text = "AI-Powered Banking Credit Risk Intelligence & Decision Support System | Minor Project Synopsis"
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        if hp.runs:
            r = hp.runs[0]
            r.font.name = "Times New Roman"
            r.font.size = Pt(8.5)
            r.font.italic = True
            r.font.color.rgb = COLOR_MUTED
            
        # Add subtle bottom border to header
        pPr = hp._element.get_or_add_pPr()
        pBdr = parse_xml(f'''
            <w:pBdr {nsdecls("w")}>
                <w:bottom w:val="single" w:sz="4" w:space="4" w:color="CBD5E1"/>
            </w:pBdr>
        ''')
        pPr.append(pBdr)

        # Footer for normal pages
        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        # We can add a page number field in footer
        f_pPr = fp._element.get_or_add_pPr()
        # Add page numbering
        f_run = fp.add_run("Department of AI & DS, SRGI Jabalpur   |   Page ")
        f_run.font.name = "Times New Roman"
        f_run.font.size = Pt(9.5)
        f_run.font.color.rgb = COLOR_MUTED
        
        # Insert XML for page number
        fldSimple = parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="PAGE"/>')
        fp._element.append(fldSimple)

        # First page header/footer (cover page) left completely blank
        first_header = section.first_page_header
        first_header.paragraphs[0].text = ""
        first_footer = section.first_page_footer
        first_footer.paragraphs[0].text = ""

print("Helper setup complete.")
