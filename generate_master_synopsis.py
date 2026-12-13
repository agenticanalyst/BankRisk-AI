"""
Master execution script to generate the complete minor project synopsis DOCX and PDF.
"""

import os
import subprocess
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml

from build_front_matter import build_cover_page, build_front_matter
from build_body_chapters_p1 import build_chapters_1_to_6
from build_body_chapters_p2 import build_chapters_7_to_13
from build_body_chapters_p3 import build_chapters_14_to_20

BASE_DIR = r"C:\Users\Saurabh Sen\Desktop\Banking_credit_risk"
OUTPUT_DOCX = os.path.join(BASE_DIR, "AI_Powered_Banking_Credit_Risk_Intelligence_Synopsis.docx")
OUTPUT_PDF = os.path.join(BASE_DIR, "AI_Powered_Banking_Credit_Risk_Intelligence_Synopsis.pdf")
CONVERT_PS1 = os.path.join(BASE_DIR, "convert_to_pdf.ps1")

COLOR_MUTED = RGBColor(100, 100, 100)
COLOR_BODY = RGBColor(34, 34, 34)

def main():
    print("=" * 70)
    print("BANKRISK AI: GENERATING COMPLETE VERIFIED MINOR PROJECT SYNOPSIS")
    print("=" * 70)

    doc = docx.Document()

    # 1. Page Setup - A4, Standard Academic Margins (Left: 1.25", Right: 1.0", Top/Bottom: 1.0")
    section = doc.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.25)
    section.right_margin = Inches(1.0)
    section.different_first_page_header_footer = True

    # 2. Running Header and Footer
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
    pBdr = parse_xml(r'<w:pBdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:bottom w:val="single" w:sz="4" w:space="4" w:color="CBD5E1"/></w:pBdr>')
    pPr.append(pBdr)

    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    f_run = fp.add_run("Department of Artificial Intelligence & Data Science, SRGI Jabalpur   |   Page ")
    f_run.font.name = "Times New Roman"
    f_run.font.size = Pt(9.5)
    f_run.font.color.rgb = COLOR_MUTED
    fldSimple = parse_xml(r'<w:fldSimple xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:instr="PAGE"/>')
    fp._element.append(fldSimple)

    # First page header/footer blank
    section.first_page_header.paragraphs[0].text = ""
    section.first_page_footer.paragraphs[0].text = ""

    # Normal Style Configuration
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(11.5)
    style_normal.font.color.rgb = COLOR_BODY

    # 3. Build Document Sections
    print("Building Cover Page...")
    build_cover_page(doc)

    print("Building Front Matter (Certificate, Approval, Declaration, Forward, Acknowledgements, Abstract, TOC)...")
    build_front_matter(doc)

    print("Building Chapters 1 to 6 (Introduction, Literature Review, Existing & Proposed, Requirements, System Design, Modules)...")
    build_chapters_1_to_6(doc)

    print("Building Chapters 7 to 13 (Data Flow, Implementation, Testing, Results & Scope, SWOT, Conclusion, Bibliography)...")
    build_chapters_7_to_13(doc)

    print("Building Chapters 14 to 20 (SE Model, ML Specs, Cloud Deployment, Security, Scalability, Design Diagrams Figures 1-8, Status Summary)...")
    build_chapters_14_to_20(doc)

    # 4. Save DOCX
    print(f"Saving compiled DOCX to: {OUTPUT_DOCX}")
    doc.save(OUTPUT_DOCX)
    print(f"Successfully generated DOCX! Size: {os.path.getsize(OUTPUT_DOCX)} bytes")

    # 5. Convert to PDF using PowerShell and Microsoft Word COM
    print("Initiating PDF conversion via PowerShell...")
    try:
        ps_cmd = f"powershell.exe -ExecutionPolicy Bypass -File \"{CONVERT_PS1}\""
        res = subprocess.run(ps_cmd, shell=True, capture_output=True, text=True)
        print("PowerShell Output:")
        print(res.stdout)
        if res.stderr:
            print("PowerShell Warnings/Errors:", res.stderr)
        
        if os.path.exists(OUTPUT_PDF):
            print(f"Successfully generated PDF! Size: {os.path.getsize(OUTPUT_PDF)} bytes")
        else:
            print("PDF generation failed or file not found.")
    except Exception as e:
        print(f"Exception during PDF generation: {e}")

if __name__ == "__main__":
    main()
