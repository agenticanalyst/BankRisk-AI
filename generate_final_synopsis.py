import os
import re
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

COLOR_NAVY = RGBColor(0, 32, 96)        # #002060
COLOR_SLATE_NAVY = RGBColor(0, 51, 102) # #003366
COLOR_DEEP_BLUE = RGBColor(27, 54, 93)  # #1B365D
COLOR_BODY = RGBColor(34, 34, 34)       # #222222
COLOR_MUTED = RGBColor(100, 100, 100)   # #646464
HEX_NAVY = "002060"
HEX_ALT_ROW = "F8FAFC"
COLOR_BORDER = "CBD5E1"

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

def main():
    src_doc = docx.Document(SOURCE_DOCX)
    out_doc = docx.Document()

    # Page setup - A4, standard academic margins (Left: 1.25", Top/Right/Bottom: 1.0")
    section = out_doc.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.25)
    section.right_margin = Inches(1.0)
    section.different_first_page_header_footer = True

    # Setup running header and footer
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
    pPr = hp._element.get_or_add_pPr()
    pBdr = parse_xml(f'''
        <w:pBdr {nsdecls("w")}>
            <w:bottom w:val="single" w:sz="4" w:space="4" w:color="CBD5E1"/>
        </w:pBdr>
    ''')
    pPr.append(pBdr)

    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    f_run = fp.add_run("Department of AI & DS, SRGI Jabalpur   |   Page ")
    f_run.font.name = "Times New Roman"
    f_run.font.size = Pt(9.5)
    f_run.font.color.rgb = COLOR_MUTED
    fldSimple = parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="PAGE"/>')
    fp._element.append(fldSimple)

    # First page header/footer blank
    section.first_page_header.paragraphs[0].text = ""
    section.first_page_footer.paragraphs[0].text = ""

    # Normal style
    style_normal = out_doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(12)
    style_normal.font.color.rgb = COLOR_BODY

    # 1. BUILD PROFESSIONAL COVER PAGE
    p = out_doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("SHRI RAM GROUP OF INSTITUTIONS (SRGI), JABALPUR")
    r.font.name = "Times New Roman"
    r.font.size = Pt(15)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY

    p = out_doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(18)
    r = p.add_run("FACULTY OF ENGINEERING & TECHNOLOGY")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = COLOR_SLATE_NAVY

    p = out_doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("A MINOR PROJECT REPORT (SYNOPSIS)")
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY

    p = out_doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("ON")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = COLOR_MUTED

    p = out_doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(22)
    r = p.add_run("AI-POWERED BANKING CREDIT RISK INTELLIGENCE &\nDECISION SUPPORT SYSTEM")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY

    # College Logo Box / Academic Seal Frame
    logo_table = out_doc.add_table(rows=1, cols=1)
    logo_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    l_cell = logo_table.rows[0].cells[0]
    l_cell.width = Inches(4.5)
    set_cell_background(l_cell, "F8FAFC")
    set_cell_margins(l_cell, top=140, bottom=140, left=200, right=200)
    
    # Border for logo frame
    tcPr = l_cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="6" w:space="0" w:color="002060"/>
            <w:bottom w:val="single" w:sz="6" w:space="0" w:color="002060"/>
            <w:left w:val="single" w:sz="6" w:space="0" w:color="002060"/>
            <w:right w:val="single" w:sz="6" w:space="0" w:color="002060"/>
        </w:tcBorders>
    ''')
    tcPr.append(tcBorders)
    
    lp = l_cell.paragraphs[0]
    lp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    lp.paragraph_format.space_before = Pt(4)
    lp.paragraph_format.space_after = Pt(2)
    lr1 = lp.add_run("[ OFFICIAL COLLEGE LOGO / EMBLEM ]\n")
    lr1.font.name = "Times New Roman"
    lr1.font.size = Pt(10.5)
    lr1.font.bold = True
    lr1.font.color.rgb = COLOR_NAVY
    lr2 = lp.add_run("Shri Ram Group of Institutions, Jabalpur (M.P.)")
    lr2.font.name = "Times New Roman"
    lr2.font.size = Pt(9.5)
    lr2.font.italic = True
    lr2.font.color.rgb = COLOR_MUTED

    p = out_doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(20)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("Submitted to\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.color.rgb = COLOR_BODY
    r2 = p.add_run("Rajiv Gandhi Proudyogiki Vishwavidyalaya, Bhopal (M.P.)\n")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(12)
    r2.font.bold = True
    r2.font.color.rgb = COLOR_NAVY
    r3 = p.add_run("in partial fulfilment of the requirements for the award of the degree of\n")
    r3.font.name = "Times New Roman"
    r3.font.size = Pt(10.5)
    r3.font.italic = True
    r3.font.color.rgb = COLOR_BODY
    r4 = p.add_run("BACHELOR OF TECHNOLOGY\n")
    r4.font.name = "Times New Roman"
    r4.font.size = Pt(13)
    r4.font.bold = True
    r4.font.color.rgb = COLOR_NAVY
    r5 = p.add_run("(ARTIFICIAL INTELLIGENCE AND DATA SCIENCE)")
    r5.font.name = "Times New Roman"
    r5.font.size = Pt(11.5)
    r5.font.bold = True
    r5.font.color.rgb = COLOR_SLATE_NAVY

    # Candidate and Guide info table (2 columns)
    info_table = out_doc.add_table(rows=1, cols=2)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    c1, c2 = info_table.rows[0].cells
    c1.width = Inches(3.2)
    c2.width = Inches(3.3)
    
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p1.paragraph_format.space_before = Pt(10)
    p1.paragraph_format.space_after = Pt(2)
    r = p1.add_run("SUBMITTED BY:\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY
    r_sub = p1.add_run("Saurabh Sen | Roll No.: 0228AS241027\nPalak Rai | Roll No.: 0228AS241018")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(10.5)
    r_sub.font.bold = True
    r_sub.font.color.rgb = COLOR_BODY

    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p2.paragraph_format.space_before = Pt(10)
    p2.paragraph_format.space_after = Pt(2)
    r = p2.add_run("UNDER THE GUIDANCE OF:\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY
    r_gd = p2.add_run("Ms. Swati Thakur\nAssistant Professor\nDept. of Artificial Intelligence & Data Science")
    r_gd.font.name = "Times New Roman"
    r_gd.font.size = Pt(10)
    r_gd.font.bold = True
    r_gd.font.color.rgb = COLOR_BODY

    p = out_doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND DATA SCIENCE\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY
    r2 = p.add_run("SHRI RAM GROUP OF INSTITUTIONS (SRGI)\nJABALPUR, MADHYA PRADESH\n")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11)
    r2.font.bold = True
    r2.font.color.rgb = COLOR_BODY
    r3 = p.add_run("Academic Session: 2026–2027")
    r3.font.name = "Times New Roman"
    r3.font.size = Pt(11)
    r3.font.bold = True
    r3.font.color.rgb = COLOR_SLATE_NAVY

    # Page Break after Cover Page
    out_doc.add_page_break()

    # Read body elements from source
    tbl_idx = 0
    diagram_fig_map = {
        "Figure 1.": "image1.png",
        "Figure 2.": "image2.png",
        "Figure 3.": "image3.png",
        "Figure 4.": "image4.png",
        "Figure 5.": "image5.png",
        "Figure 6.": "image6.png",
        "Figure 7.": "image7.png",
    }

    chapter_starters = [
        "CERTIFICATE",
        "CERTIFICATE OF APPROVAL",
        "DECLARATION",
        "FORWARD",
        "ACKNOWLEDGEMENT",
        "ABSTRACT",
        "TABLE OF CONTENTS",
        "1. INTRODUCTION",
        "2. LITERATURE REVIEW AND RESEARCH CONTEXT",
        "3. EXISTING SYSTEM AND PROPOSED SOLUTION",
        "4. SYSTEM REQUIREMENTS AND FEASIBILITY",
        "5. SYSTEM DESIGN AND METHODOLOGY",
        "6. MODULES AND FUNCTIONAL DESCRIPTION",
        "7. DATA FLOW, DATABASE AND UML DESIGN",
        "8. IMPLEMENTATION DETAILS",
        "9. TESTING AND EVALUATION PLAN",
        "10. EXPECTED RESULTS, LIMITATIONS AND FUTURE SCOPE",
        "11. SWOT ANALYSIS",
        "12. CONCLUSION",
        "13. BIBLIOGRAPHY",
        "APPENDIX A – ITEMS TO VERIFY BEFORE FINAL SUBMISSION",
        "14. SOFTWARE ENGINEERING MODEL",
        "15. MACHINE LEARNING MODEL",
        "16. DEPLOYMENT ARCHITECTURE AND PLAN",
        "17. DATA MANAGEMENT, SECURITY AND PRIVACY",
        "18. SCALABILITY AND USER CAPACITY",
        "19. SYSTEM DESIGN DIAGRAMS",
        "20. DEPLOYMENT AND TECHNICAL STATUS SUMMARY"
    ]

    elements_to_process = []
    for child in src_doc._element.body:
        tag = child.tag.split('}')[-1]
        if tag == 'p':
            p_obj = docx.text.paragraph.Paragraph(child, src_doc)
            t = p_obj.text.strip()
            if t:
                elements_to_process.append(('p', t))
        elif tag == 'tbl':
            tbl = src_doc.tables[tbl_idx]
            tbl_idx += 1
            elements_to_process.append(('tbl', tbl))

    # Skip initial cover page items from source (elem 0 to 22)
    start_idx = 0
    for idx, (kind, val) in enumerate(elements_to_process):
        if kind == 'p' and val == 'CERTIFICATE':
            start_idx = idx
            break

    print(f"Processing content starting from element {start_idx} (CERTIFICATE)...")

    i = start_idx
    first_chapter_emitted = False

    while i < len(elements_to_process):
        kind, val = elements_to_process[i]

        if kind == 'tbl':
            # Format and insert table
            table = val
            num_rows = len(table.rows)
            num_cols = len(table.columns)

            is_toc = ("Section" in table.rows[0].cells[0].text and "Title" in table.rows[0].cells[1].text)
            d_table = out_doc.add_table(rows=num_rows, cols=num_cols)
            d_table.alignment = WD_TABLE_ALIGNMENT.CENTER
            d_table.autofit = False

            # Repeat header row
            header_trPr = d_table.rows[0]._tr.get_or_add_trPr()
            header_trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

            # Copy content
            for r_idx, s_row in enumerate(table.rows):
                d_row = d_table.rows[r_idx]
                trPr = d_row._tr.get_or_add_trPr()
                trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

                for c_idx, s_cell in enumerate(s_row.cells):
                    d_cell = d_row.cells[c_idx]
                    d_cell.text = s_cell.text.strip()
                    set_cell_margins(d_cell, top=100, bottom=100, left=140, right=140)
                    d_cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

                    if r_idx == 0:
                        set_cell_background(d_cell, HEX_NAVY)
                        format_cell_text(d_cell, font_name="Times New Roman", font_size=10.5, bold=True, color=RGBColor(255, 255, 255), align=WD_ALIGN_PARAGRAPH.CENTER if (c_idx == 0 and num_cols > 2) else WD_ALIGN_PARAGRAPH.LEFT)
                    else:
                        bg = HEX_ALT_ROW if r_idx % 2 == 0 else "FFFFFF"
                        set_cell_background(d_cell, bg)
                        align = WD_ALIGN_PARAGRAPH.LEFT
                        bold = False
                        if c_idx == 0:
                            if is_toc or "FR-" in d_cell.text or "TC-" in d_cell.text or "Scenario" in d_cell.text:
                                align = WD_ALIGN_PARAGRAPH.CENTER
                                bold = True
                            elif num_cols == 2 and len(d_cell.text) <= 15:
                                bold = True
                        format_cell_text(d_cell, font_name="Times New Roman", font_size=10, bold=bold, color=COLOR_BODY, align=align)

            set_table_borders(d_table, color=COLOR_BORDER, sz="4", val="single")
            p_space = out_doc.add_paragraph()
            p_space.paragraph_format.space_before = Pt(0)
            p_space.paragraph_format.space_after = Pt(6)
            i += 1
            continue

        # Otherwise it is a paragraph
        text = val

        # Check if text is a chapter starter
        is_chapter = False
        for cs in chapter_starters:
            if text == cs or (text.startswith(cs) and len(text) < len(cs) + 5):
                is_chapter = True
                break

        if is_chapter:
            if first_chapter_emitted:
                out_doc.add_page_break()
            first_chapter_emitted = True

            ch_p = out_doc.add_paragraph()
            ch_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            ch_p.paragraph_format.space_before = Pt(12)
            ch_p.paragraph_format.space_after = Pt(8)
            ch_p.paragraph_format.keep_with_next = True
            
            # Add bottom accent line
            pPr = ch_p._element.get_or_add_pPr()
            pBdr = parse_xml(f'''
                <w:pBdr {nsdecls("w")}>
                    <w:bottom w:val="single" w:sz="12" w:space="4" w:color="002060"/>
                </w:pBdr>
            ''')
            pPr.append(pBdr)

            r = ch_p.add_run(text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(16)
            r.font.bold = True
            r.font.color.rgb = COLOR_NAVY
            i += 1
            continue

        # Check if section heading (e.g. 1.1, 1.2, 5.10, etc.)
        is_section_h2 = False
        m2 = re.match(r'^(\d+\.\d+)\s+(.+)$', text)
        if m2:
            is_section_h2 = True

        if is_section_h2:
            s_p = out_doc.add_paragraph()
            s_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            s_p.paragraph_format.space_before = Pt(12)
            s_p.paragraph_format.space_after = Pt(4)
            s_p.paragraph_format.keep_with_next = True

            r = s_p.add_run(text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(13.5)
            r.font.bold = True
            r.font.color.rgb = COLOR_SLATE_NAVY
            i += 1
            continue

        # Check if figure heading (Figure 1. to Figure 7.)
        fig_match = False
        for fig_prefix, img_file in diagram_fig_map.items():
            if text.startswith(fig_prefix):
                fig_match = True
                
                # Insert centered image
                img_path = os.path.join(DIAGRAMS_DIR, img_file)
                if os.path.exists(img_path):
                    img_p = out_doc.add_paragraph()
                    img_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    img_p.paragraph_format.space_before = Pt(12)
                    img_p.paragraph_format.space_after = Pt(6)
                    img_p.paragraph_format.keep_with_next = True
                    img_run = img_p.add_run()
                    img_run.add_picture(img_path, width=Inches(6.0))

                # Insert centered Figure Caption
                fig_p = out_doc.add_paragraph()
                fig_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                fig_p.paragraph_format.space_before = Pt(4)
                fig_p.paragraph_format.space_after = Pt(4)
                fig_p.paragraph_format.keep_with_next = True
                r = fig_p.add_run(text)
                r.font.name = "Times New Roman"
                r.font.size = Pt(10.5)
                r.font.bold = True
                r.font.color.rgb = COLOR_NAVY
                break

        if fig_match:
            i += 1
            continue

        # Signature lines or special formatting
        if "Project Guide:" in text or "Internal Examiner:" in text or "Saurabh Sen | Roll No." in text:
            sig_p = out_doc.add_paragraph()
            sig_p.paragraph_format.space_before = Pt(10)
            sig_p.paragraph_format.space_after = Pt(4)
            r = sig_p.add_run(text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
            r.font.bold = True
            r.font.color.rgb = COLOR_BODY
            i += 1
            continue

        # Bullet list items
        is_bullet = False
        if text.startswith(("FR-", "TC-", "Scenario ", "Iteration ", "Process ", "Step ")) or (len(text) > 3 and text[0].isdigit() and text[1] == '.' and text[2] == ' ' and not text[0:3].startswith(('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.'))):
            pass

        # Standard Body Paragraph
        p = out_doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(6)

        # Italic note under figure or table
        if text.startswith(("Note:", "Important:", "Academic prototype", "Logical process view", "Admin user-management", "Technology stack based", "Logical request sequence", "Workflow abstraction")):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(10)
            r = p.add_run(text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(9.5)
            r.font.italic = True
            r.font.color.rgb = COLOR_MUTED
            i += 1
            continue

        # Check for inline bolding before colon (e.g. "Aim: To design...", "Usability: the interface...")
        if ":" in text and len(text.split(":")[0]) < 40 and not text.startswith("http"):
            parts = text.split(":", 1)
            r_bold = p.add_run(parts[0] + ":")
            r_bold.font.name = "Times New Roman"
            r_bold.font.size = Pt(12)
            r_bold.font.bold = True
            r_bold.font.color.rgb = COLOR_DEEP_BLUE

            r_rest = p.add_run(parts[1])
            r_rest.font.name = "Times New Roman"
            r_rest.font.size = Pt(12)
            r_rest.font.color.rgb = COLOR_BODY
        else:
            r = p.add_run(text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)
            r.font.color.rgb = COLOR_BODY

        i += 1

    out_doc.save(OUTPUT_DOCX)
    print(f"Successfully generated DOCX at: {OUTPUT_DOCX}")

if __name__ == "__main__":
    main()
