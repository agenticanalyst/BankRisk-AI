import os
import sys
import docx
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QTextDocument
from PyQt5.QtPrintSupport import QPrinter

DOCX_PATH = r"C:\Users\Saurabh Sen\Desktop\Banking_credit_risk\AI_Powered_Banking_Credit_Risk_Intelligence_Synopsis.docx"
DIAGRAMS_DIR = r"C:\Users\Saurabh Sen\Desktop\Banking_credit_risk\extracted_diagrams"
PDF_PATH = r"C:\Users\Saurabh Sen\Desktop\Banking_credit_risk\AI_Powered_Banking_Credit_Risk_Intelligence_Synopsis.pdf"

def docx_to_html(doc_path):
    doc = docx.Document(doc_path)
    
    html_parts = []
    html_parts.append("""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
    @page {
        size: A4;
        margin: 25mm 20mm 25mm 25mm;
    }
    body {
        font-family: 'Times New Roman', serif;
        font-size: 11.5pt;
        line-height: 1.35;
        color: #222222;
        margin: 0;
        padding: 0;
    }
    .cover-page {
        text-align: center;
        page-break-after: always;
        padding-top: 10px;
    }
    .cover-inst {
        font-size: 14pt;
        font-weight: bold;
        color: #002060;
        margin-bottom: 2px;
    }
    .cover-faculty {
        font-size: 10.5pt;
        font-weight: bold;
        color: #003366;
        margin-bottom: 14px;
    }
    .cover-report {
        font-size: 12pt;
        font-weight: bold;
        color: #002060;
        margin-bottom: 2px;
    }
    .cover-on {
        font-size: 10pt;
        font-weight: bold;
        color: #666;
        margin-bottom: 12px;
    }
    .cover-title {
        font-size: 16pt;
        font-weight: bold;
        color: #002060;
        line-height: 1.3;
        margin-bottom: 20px;
    }
    .logo-box {
        border: 1.5px solid #002060;
        background-color: #F8FAFC;
        padding: 12px;
        margin: 15px auto;
        width: 70%;
        text-align: center;
    }
    .logo-text-main {
        font-size: 10.5pt;
        font-weight: bold;
        color: #002060;
    }
    .logo-text-sub {
        font-size: 9.5pt;
        font-style: italic;
        color: #555;
    }
    .cover-submitted-to {
        font-size: 10.5pt;
        margin-top: 16px;
        margin-bottom: 2px;
    }
    .cover-univ {
        font-size: 11.5pt;
        font-weight: bold;
        color: #002060;
        margin-bottom: 2px;
    }
    .cover-degree-note {
        font-size: 10pt;
        font-style: italic;
        margin-bottom: 2px;
    }
    .cover-degree {
        font-size: 12pt;
        font-weight: bold;
        color: #002060;
        margin-bottom: 2px;
    }
    .cover-dept {
        font-size: 10.5pt;
        font-weight: bold;
        color: #003366;
        margin-bottom: 16px;
    }
    .info-table {
        width: 100%;
        margin-top: 10px;
        margin-bottom: 20px;
        border: none;
    }
    .info-table td {
        border: none;
        padding: 4px;
        vertical-align: top;
    }
    .cover-footer {
        font-size: 10.5pt;
        font-weight: bold;
        margin-top: 15px;
        line-height: 1.3;
    }
    .chapter-heading {
        font-size: 15pt;
        font-weight: bold;
        color: #002060;
        border-bottom: 2px solid #002060;
        padding-bottom: 4px;
        margin-top: 22px;
        margin-bottom: 10px;
        page-break-before: always;
    }
    .section-heading {
        font-size: 13pt;
        font-weight: bold;
        color: #003366;
        margin-top: 14px;
        margin-bottom: 6px;
        page-break-after: avoid;
    }
    p {
        margin-top: 0;
        margin-bottom: 6px;
        text-align: justify;
    }
    .table-container {
        margin: 10px 0 14px 0;
        width: 100%;
    }
    table.content-table {
        width: 100%;
        border-collapse: collapse;
        margin: 8px 0;
    }
    table.content-table th {
        background-color: #002060;
        color: #FFFFFF;
        font-weight: bold;
        font-size: 9.5pt;
        padding: 6px 8px;
        border: 1px solid #002060;
        text-align: left;
    }
    table.content-table td {
        border: 1px solid #CBD5E1;
        padding: 5px 8px;
        font-size: 9.5pt;
        vertical-align: top;
    }
    table.content-table tr:nth-child(even) td {
        background-color: #F8FAFC;
    }
    .fig-container {
        text-align: center;
        margin: 14px 0;
        page-break-inside: avoid;
    }
    .fig-img {
        max-width: 95%;
        height: auto;
        border: 1px solid #CBD5E1;
        padding: 4px;
        background: #FFFFFF;
    }
    .fig-caption {
        font-size: 10pt;
        font-weight: bold;
        color: #002060;
        margin-top: 6px;
        margin-bottom: 2px;
    }
    .fig-note {
        font-size: 9pt;
        font-style: italic;
        color: #555555;
        margin-top: 2px;
        margin-bottom: 10px;
    }
    .page-break {
        page-break-before: always;
    }
</style>
</head>
<body>
""")

    # Iterate through doc elements
    tbl_idx = 0
    in_cover = True
    first_chapter = True

    fig_map = {
        "Figure 1.": os.path.join(DIAGRAMS_DIR, "image1.png"),
        "Figure 2.": os.path.join(DIAGRAMS_DIR, "image2.png"),
        "Figure 3.": os.path.join(DIAGRAMS_DIR, "image3.png"),
        "Figure 4.": os.path.join(DIAGRAMS_DIR, "image4.png"),
        "Figure 5.": os.path.join(DIAGRAMS_DIR, "image5.png"),
        "Figure 6.": os.path.join(DIAGRAMS_DIR, "image6.png"),
        "Figure 7.": os.path.join(DIAGRAMS_DIR, "image7.png"),
    }

    chapter_titles = [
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

    # Process all body children
    for child in doc._element.body:
        tag = child.tag.split('}')[-1]
        
        if tag == 'p':
            p_obj = docx.text.paragraph.Paragraph(child, doc)
            text = p_obj.text.strip()
            if not text:
                continue
                
            # If we hit CERTIFICATE, cover page ends
            if text == "CERTIFICATE":
                in_cover = False

            if in_cover:
                # Cover page formatting handled separately
                continue

            # Check if chapter heading
            is_ch = False
            for ct in chapter_titles:
                if text == ct or (text.startswith(ct) and len(text) < len(ct) + 5):
                    is_ch = True
                    break

            if is_ch:
                html_parts.append(f'<div class="chapter-heading">{text}</div>')
                continue

            # Check if section heading (e.g. 1.1, 1.2)
            if any(text.startswith(f"{c}.") for c in range(1, 21)) and len(text.split()[0]) <= 5 and "." in text.split()[0]:
                html_parts.append(f'<div class="section-heading">{text}</div>')
                continue

            # Check if figure
            matched_fig = False
            for fig_key, img_path in fig_map.items():
                if text.startswith(fig_key):
                    matched_fig = True
                    norm_path = img_path.replace("\\", "/")
                    html_parts.append(f'''
                    <div class="fig-container">
                        <img class="fig-img" src="file:///{norm_path}" alt="{text}">
                        <div class="fig-caption">{text}</div>
                    </div>
                    ''')
                    break

            if matched_fig:
                continue

            # Note or caption
            if text.startswith(("Note:", "Important:", "Academic prototype", "Logical process view", "Admin user-management", "Technology stack based", "Logical request sequence", "Workflow abstraction")):
                html_parts.append(f'<div class="fig-note">{text}</div>')
                continue

            # Regular paragraph with bold prefix detection
            if ":" in text and len(text.split(":")[0]) < 35 and not text.startswith("http"):
                k, v = text.split(":", 1)
                html_parts.append(f'<p><strong>{k}:</strong>{v}</p>')
            else:
                html_parts.append(f'<p>{text}</p>')

        elif tag == 'tbl':
            if in_cover:
                continue
            tbl = doc.tables[tbl_idx]
            tbl_idx += 1
            
            html_parts.append('<table class="content-table">')
            for r_idx, row in enumerate(tbl.rows):
                html_parts.append('<tr>')
                for c_idx, cell in enumerate(row.cells):
                    cell_text = cell.text.strip().replace('\n', '<br>')
                    if r_idx == 0:
                        html_parts.append(f'<th>{cell_text}</th>')
                    else:
                        html_parts.append(f'<td>{cell_text}</td>')
                html_parts.append('</tr>')
            html_parts.append('</table>')

    # Add cover page at the very top of HTML
    cover_html = """
    <div class="cover-page">
        <div class="cover-inst">SHRI RAM GROUP OF INSTITUTIONS (SRGI), JABALPUR</div>
        <div class="cover-faculty">FACULTY OF ENGINEERING &amp; TECHNOLOGY</div>
        <div class="cover-report">A MINOR PROJECT REPORT (SYNOPSIS)</div>
        <div class="cover-on">ON</div>
        <div class="cover-title">AI-POWERED BANKING CREDIT RISK INTELLIGENCE &amp;<br>DECISION SUPPORT SYSTEM</div>
        
        <div class="logo-box">
            <div class="logo-text-main">[ OFFICIAL COLLEGE LOGO / EMBLEM ]</div>
            <div class="logo-text-sub">Shri Ram Group of Institutions, Jabalpur (M.P.)</div>
        </div>

        <div class="cover-submitted-to">Submitted to</div>
        <div class="cover-univ">Rajiv Gandhi Proudyogiki Vishwavidyalaya, Bhopal (M.P.)</div>
        <div class="cover-degree-note">in partial fulfilment of the requirements for the award of the degree of</div>
        <div class="cover-degree">BACHELOR OF TECHNOLOGY</div>
        <div class="cover-dept">(ARTIFICIAL INTELLIGENCE AND DATA SCIENCE)</div>

        <table class="info-table">
            <tr>
                <td style="text-align: left; width: 50%;">
                    <strong style="color: #002060;">SUBMITTED BY:</strong><br>
                    <strong>Saurabh Sen</strong> | Roll No.: 0228AS241027<br>
                    <strong>Palak Rai</strong> | Roll No.: 0228AS241018
                </td>
                <td style="text-align: right; width: 50%;">
                    <strong style="color: #002060;">UNDER THE GUIDANCE OF:</strong><br>
                    <strong>Ms. Swati Thakur</strong><br>
                    Assistant Professor<br>
                    Dept. of Artificial Intelligence &amp; Data Science
                </td>
            </tr>
        </table>

        <div class="cover-footer">
            <span style="color: #002060;">DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND DATA SCIENCE</span><br>
            SHRI RAM GROUP OF INSTITUTIONS (SRGI), JABALPUR (M.P.)<br>
            <span style="color: #003366;">Academic Session: 2026–2027</span>
        </div>
    </div>
    """

    full_html = html_parts[0] + cover_html + "\n".join(html_parts[1:]) + "</body></html>"
    
    html_file = r"C:\Users\Saurabh Sen\Desktop\Banking_credit_risk\synopsis_formatted.html"
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print("HTML intermediate written to:", html_file)
    return full_html

def convert_html_to_pdf(html_content, output_pdf):
    app = QApplication(sys.argv)
    doc = QTextDocument()
    doc.setHtml(html_content)

    printer = QPrinter(QPrinter.HighResolution)
    printer.setOutputFormat(QPrinter.PdfFormat)
    printer.setPageSize(QPrinter.A4)
    printer.setOutputFileName(output_pdf)
    
    # 20mm left margin for binding, 15mm others
    printer.setPageMargins(20, 15, 15, 15, QPrinter.Millimeter)

    doc.print_(printer)
    print("PDF generated successfully:", output_pdf)

if __name__ == "__main__":
    html_content = docx_to_html(DOCX_PATH)
    convert_html_to_pdf(html_content, PDF_PATH)
