"""
Master script to generate the complete, verified, academic-ready minor project synopsis
for BankRisk AI: "AI-Powered Banking Credit Risk Intelligence & Decision Support System".
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from build_helpers_v2 import (
    COLOR_NAVY, COLOR_SLATE_NAVY, COLOR_DEEP_BLUE, COLOR_BODY, COLOR_MUTED, COLOR_WHITE,
    HEX_NAVY, HEX_ALT_ROW, HEX_BORDER,
    set_cell_background, set_cell_margins, set_table_borders, format_cell_text,
    add_styled_heading1, add_styled_heading2, add_styled_heading3,
    add_body_p, add_bullet_p, add_note_p, add_styled_table, add_diagram_figure
)

BASE_DIR = r"C:\Users\Saurabh Sen\Desktop\Banking_credit_risk"
ASSETS_DIR = os.path.join(BASE_DIR, "synopsis_assets")
DIAGRAMS_PNG_DIR = os.path.join(BASE_DIR, "diagrams_png")
OUTPUT_DOCX = os.path.join(BASE_DIR, "AI_Powered_Banking_Credit_Risk_Intelligence_Synopsis.docx")
LOGO_PATH = os.path.join(ASSETS_DIR, "image3.png")

def build_cover_page(doc):
    # Header block
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("SHRI RAM GROUP OF INSTITUTIONS (SRGI), JABALPUR")
    r.font.name = "Times New Roman"
    r.font.size = Pt(15.5)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("FACULTY OF ENGINEERING & TECHNOLOGY")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = COLOR_SLATE_NAVY

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("A MINOR PROJECT REPORT (SYNOPSIS)")
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(10)
    r = p.add_run("ON")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = COLOR_MUTED

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("“AI-POWERED BANKING CREDIT RISK INTELLIGENCE &\nDECISION SUPPORT SYSTEM”")
    r.font.name = "Times New Roman"
    r.font.size = Pt(17)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY

    # College Emblem / Logo
    if os.path.exists(LOGO_PATH):
        img_p = doc.add_paragraph()
        img_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        img_p.paragraph_format.space_before = Pt(4)
        img_p.paragraph_format.space_after = Pt(12)
        run = img_p.add_run()
        run.add_picture(LOGO_PATH, width=Inches(2.5))

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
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
    r3 = p.add_run("in partial fulfillment for the award of the degree of\n")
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

    # Two-column block for Student and Guide info
    info_table = doc.add_table(rows=1, cols=2)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    c1, c2 = info_table.rows[0].cells
    c1.width = Inches(3.2)
    c2.width = Inches(3.3)
    set_cell_margins(c1, top=100, bottom=100, left=100, right=100)
    set_cell_margins(c2, top=100, bottom=100, left=100, right=100)

    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p1.paragraph_format.space_before = Pt(8)
    p1.paragraph_format.space_after = Pt(2)
    r = p1.add_run("SUBMITTED BY:\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY
    r_sub = p1.add_run("Saurabh Sen (0228AS241027)\nPalak Rai (0228AS241018)")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(10)
    r_sub.font.bold = True
    r_sub.font.color.rgb = COLOR_BODY

    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p2.paragraph_format.space_before = Pt(8)
    p2.paragraph_format.space_after = Pt(2)
    r = p2.add_run("UNDER THE GUIDANCE OF:\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY
    r_gd = p2.add_run("Ms. Swati Thakur\nAssistant Professor\nDept. of AI & DS, SRGI")
    r_gd.font.name = "Times New Roman"
    r_gd.font.size = Pt(10)
    r_gd.font.bold = True
    r_gd.font.color.rgb = COLOR_BODY

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND DATA SCIENCE\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY
    r2 = p.add_run("SHRI RAM GROUP OF INSTITUTIONS (SRGI), JABALPUR\n")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11)
    r2.font.bold = True
    r2.font.color.rgb = COLOR_BODY
    r3 = p.add_run("Academic Session: 2026–2027")
    r3.font.name = "Times New Roman"
    r3.font.size = Pt(11)
    r3.font.bold = True
    r3.font.color.rgb = COLOR_SLATE_NAVY

def build_front_matter(doc):
    # 1. CERTIFICATE
    add_styled_heading1(doc, "CERTIFICATE", add_break=True)
    add_body_p(doc, "This is to certify that the minor project entitled “AI-POWERED BANKING CREDIT RISK INTELLIGENCE & DECISION SUPPORT SYSTEM” is being submitted by Saurabh Sen (Roll No. 0228AS241027) and Palak Rai (Roll No. 0228AS241018) in partial fulfillment of the requirements for the award of the degree of Bachelor of Technology in Artificial Intelligence and Data Science from Rajiv Gandhi Proudyogiki Vishwavidyalaya, Bhopal (M.P.), and has been carried out under the guidance and supervision of Ms. Swati Thakur, Assistant Professor, Department of Artificial Intelligence and Data Science.")
    add_body_p(doc, "These are bonafide students of the Artificial Intelligence and Data Science programme at SHRI RAM GROUP OF INSTITUTIONS (SRGI), Jabalpur. This is the original academic project work of these students and is submitted for evaluation as a minor project during the academic session 2026–2027.")
    
    # Signature layout table
    sig_tbl = doc.add_table(rows=1, cols=2)
    sig_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c1, c2 = sig_tbl.rows[0].cells
    c1.width = Inches(3.2)
    c2.width = Inches(3.3)
    p1 = c1.paragraphs[0]
    p1.paragraph_format.space_before = Pt(45)
    r1 = p1.add_run("______________________________\nMs. Swati Thakur\nProject Guide & Assistant Professor\nDept. of Artificial Intelligence & Data Science\nSRGI, Jabalpur")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(10)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_BODY

    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p2.paragraph_format.space_before = Pt(45)
    r2 = p2.add_run("______________________________\nProf. Nitin Shukla\nHead of Department\nDept. of Artificial Intelligence & Data Science\nSRGI, Jabalpur")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(10)
    r2.font.bold = True
    r2.font.color.rgb = COLOR_BODY

    # 2. CERTIFICATE OF APPROVAL
    add_styled_heading1(doc, "CERTIFICATE OF APPROVAL", add_break=True)
    add_body_p(doc, "The foregoing minor project report entitled “AI-POWERED BANKING CREDIT RISK INTELLIGENCE & DECISION SUPPORT SYSTEM” is hereby approved as a creditable study of an engineering subject carried out and presented in a manner satisfactory to warrant its acceptance as a prerequisite to the degree for which it has been submitted.")
    add_body_p(doc, "It is understood that by this approval the undersigned do not necessarily endorse or approve any statement made, opinion expressed or conclusion drawn therein, but approve the project only for the academic purpose for which it has been submitted.")
    
    app_tbl = doc.add_table(rows=1, cols=2)
    app_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c1, c2 = app_tbl.rows[0].cells
    c1.width = Inches(3.2)
    c2.width = Inches(3.3)
    p1 = c1.paragraphs[0]
    p1.paragraph_format.space_before = Pt(55)
    r1 = p1.add_run("______________________________\n(Internal Examiner)\nDate: \nSRGI, Jabalpur")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(10.5)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_BODY

    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p2.paragraph_format.space_before = Pt(55)
    r2 = p2.add_run("______________________________\n(External Examiner)\nDate: \nRGPV, Bhopal")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(10.5)
    r2.font.bold = True
    r2.font.color.rgb = COLOR_BODY

    # 3. DECLARATION
    add_styled_heading1(doc, "DECLARATION", add_break=True)
    add_body_p(doc, "We hereby declare that the minor project entitled “AI-POWERED BANKING CREDIT RISK INTELLIGENCE & DECISION SUPPORT SYSTEM”, which is being submitted in partial fulfillment of the requirements for the award of the degree of Bachelor of Technology in Artificial Intelligence and Data Science from Rajiv Gandhi Proudyogiki Vishwavidyalaya (RGPV), Bhopal (M.P.), is an authentic record of our own work carried out under the guidance and supervision of Ms. Swati Thakur, Assistant Professor, Department of Artificial Intelligence and Data Science, Shri Ram Group of Institutions (SRGI), Jabalpur.")
    add_body_p(doc, "We further declare that the matter embodied in this project has not been submitted previously to this or any other university or institution for the award of any degree, diploma, or similar qualification.")

    dec_tbl = doc.add_table(rows=1, cols=2)
    dec_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c1, c2 = dec_tbl.rows[0].cells
    c1.width = Inches(3.2)
    c2.width = Inches(3.3)
    p1 = c1.paragraphs[0]
    p1.paragraph_format.space_before = Pt(45)
    r1 = p1.add_run("PLACE: JABALPUR\nDATE: ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(10.5)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_BODY

    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p2.paragraph_format.space_before = Pt(45)
    r2 = p2.add_run("Saurabh Sen (Roll No. 0228AS241027)\nPalak Rai (Roll No. 0228AS241018)\nB.Tech (AI & DS), SRGI Jabalpur")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(10.5)
    r2.font.bold = True
    r2.font.color.rgb = COLOR_BODY

    # 4. FORWARD
    add_styled_heading1(doc, "FORWARD", add_break=True)
    add_body_p(doc, "I hereby forward the minor project report entitled “AI-POWERED BANKING CREDIT RISK INTELLIGENCE & DECISION SUPPORT SYSTEM”, which is being submitted by Saurabh Sen (Roll No. 0228AS241027) and Palak Rai (Roll No. 0228AS241018) in partial fulfillment of the requirements for the award of the degree of Bachelor of Technology in Artificial Intelligence and Data Science from Rajiv Gandhi Proudyogiki Vishwavidyalaya (RGPV), Bhopal (M.P.).")
    add_body_p(doc, "The project work has been conducted under the academic supervision of Ms. Swati Thakur, Assistant Professor in the Department of Artificial Intelligence and Data Science, Shri Ram Group of Institutions (SRGI), Jabalpur.")

    fwd_tbl = doc.add_table(rows=1, cols=2)
    fwd_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c1, c2 = fwd_tbl.rows[0].cells
    c1.width = Inches(3.2)
    c2.width = Inches(3.3)
    p1 = c1.paragraphs[0]
    p1.paragraph_format.space_before = Pt(45)
    r1 = p1.add_run("PLACE: JABALPUR\nDATE: ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(10.5)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_BODY

    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p2.paragraph_format.space_before = Pt(45)
    r2 = p2.add_run("Prof. Nitin Shukla\nHead of Department\nDept. of Artificial Intelligence & Data Science\nShri Ram Group of Institutions (SRGI), Jabalpur")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(10.5)
    r2.font.bold = True
    r2.font.color.rgb = COLOR_BODY

    # 5. ACKNOWLEDGEMENTS
    add_styled_heading1(doc, "ACKNOWLEDGEMENTS", add_break=True)
    add_body_p(doc, "We would like to express our deep sense of gratitude and respect to all those who provided us the opportunity and support required to complete this minor project successfully.")
    add_body_p(doc, "First and foremost, we express our profound gratitude to our supervisor Ms. Swati Thakur, Assistant Professor, Department of Artificial Intelligence and Data Science, whose continuous guidance, constructive suggestions, and encouraging attitude supported us at every stage of project planning, algorithmic modeling, backend engineering, and documentation.")
    add_body_p(doc, "We extend our sincere thanks to Prof. Nitin Shukla, Head of Department, Artificial Intelligence and Data Science, for providing an academically stimulating environment, laboratory facilities, and administrative encouragement.")
    add_body_p(doc, "We also express our heartfelt thanks to our respected Principal, Dr. Avinash Gour, and the management of Shri Ram Group of Institutions (SRGI), Jabalpur, for facilitating the infrastructural resources and technical support essential for our academic pursuits.")
    add_body_p(doc, "Finally, we thank our respected faculty members, technical laboratory staff, classmates, and parents whose encouragement and moral support helped us overcome technical hurdles and deliver this minor project report.")

    ack_tbl = doc.add_table(rows=1, cols=2)
    ack_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c1, c2 = ack_tbl.rows[0].cells
    c1.width = Inches(3.2)
    c2.width = Inches(3.3)
    p1 = c1.paragraphs[0]
    p1.paragraph_format.space_before = Pt(40)
    r1 = p1.add_run("PLACE: JABALPUR\nDATE: ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(10.5)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_BODY

    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p2.paragraph_format.space_before = Pt(40)
    r2 = p2.add_run("Saurabh Sen (0228AS241027)\nPalak Rai (0228AS241018)\nDepartment of AI & DS, SRGI Jabalpur")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(10.5)
    r2.font.bold = True
    r2.font.color.rgb = COLOR_BODY

    # 6. ABSTRACT
    add_styled_heading1(doc, "ABSTRACT", add_break=True)
    add_body_p(doc, "Credit risk is the probability that a borrower may fail to meet contractual debt repayment obligations. For retail banks, commercial lending institutions, and micro-finance organizations, credit risk assessment is fundamental because inaccurate underwriting can lead to severe capital erosion, elevated non-performing assets (NPAs), and liquidity stress. Traditional credit scoring systems rely on static scorecards and linear statistical models (such as logistic regression) combined with manual credit officer reviews. While interpretable, manual review processes are time-consuming and often fail to capture complex, non-linear interactions across borrower financial profiles.")
    add_body_p(doc, "This project presents BankRisk AI, an academic web-based AI decision support prototype that demonstrates an end-to-end machine learning pipeline for borrower credit-risk intelligence. The system incorporates an Apache Spark (PySpark) big-data engineering workflow for automated data quality assurance, null filtering, deduplication, and financial feature derivation. A Scikit-learn Random Forest classification ensemble is trained on engineered borrower profiles to classify applicants into three granular risk categories: LOW, MEDIUM, and HIGH. In empirical evaluation on held-out test data, the balanced Random Forest model achieves an overall classification accuracy of 89.50%, a 5-fold cross-validation mean F1-score of 87.39% (±3.02%), and a multi-class Macro ROC-AUC (One-vs-Rest) of 0.9739.")
    add_body_p(doc, "The model is encapsulated in a high-performance Python FastAPI REST backend that exposes sub-50ms inference alongside ten distinct analytical modules: User Authentication (with JWT and refresh token rotation), Credit Risk Prediction, Risk Probability Visualization, Financial Health Analysis, Explainable AI (global feature attribution), What-if Simulation, Counterfactual Suggestions, Portfolio Analytics, Fraud-Risk Screening Signals, and Model Monitoring. An interactive, responsive presentation layer built with React 18 and Vite provides credit analysts with comprehensive visual dashboards, financial health metrics, and simulation controls. The system is grounded in educational and prototype evaluation standards, demonstrating the convergence of data engineering, machine learning inference, and full-stack software architecture in decision-support systems.")
    add_body_p(doc, "Credit Risk, Credit Scoring, Machine Learning, Random Forest, Apache Spark, PySpark, FastAPI, React, Explainable AI, Decision Support System.", bold_prefix="Keywords: ")

    # 7. TABLE OF CONTENTS / INDEX
    add_styled_heading1(doc, "TABLE OF CONTENTS", add_break=True)
    toc_headers = ["Section", "Chapter Title", "Page"]
    toc_data = [
        ["Preliminary", "Cover Page, Certificate, Approval, Declaration, Forward, Acknowledgements, Abstract", "i – vii"],
        ["1", "Introduction and Problem Background", "1"],
        ["1.1", "Background of Credit Risk", "1"],
        ["1.2", "Problem Statement", "2"],
        ["1.3", "Motivation and Need", "2"],
        ["1.4", "Aim and Objectives", "3"],
        ["1.5", "Scope of the Project", "3"],
        ["1.6", "Intended Users", "4"],
        ["2", "Literature Review and Research Context", "5"],
        ["2.1", "Traditional Credit Assessment", "5"],
        ["2.2", "Machine Learning in Credit Scoring", "5"],
        ["2.3", "Random Forest for Classification", "6"],
        ["2.4", "Explainability, Fairness and Governance", "6"],
        ["2.5", "Research Gap", "7"],
        ["3", "Existing System and Proposed Solution", "8"],
        ["3.1", "Existing System Workflow", "8"],
        ["3.2", "Limitations of Existing Approach", "8"],
        ["3.3", "Proposed System Architecture (BankRisk AI)", "9"],
        ["3.4", "Problem–Solution Mapping", "9"],
        ["3.5", "Advantages of Proposed System", "10"],
        ["3.6", "Use Cases and Application Scenarios", "10"],
        ["3.7", "Project Boundaries and Disclosures", "11"],
        ["3.8", "Assumptions and Constraints", "11"],
        ["4", "System Requirements and Feasibility Study", "12"],
        ["4.1", "Functional Requirements (FR-01 to FR-12)", "12"],
        ["4.2", "Non-Functional Requirements", "13"],
        ["4.3", "Hardware Requirements", "13"],
        ["4.4", "Software Requirements", "14"],
        ["4.5", "Feasibility Study (Technical, Economic, Operational, Schedule, Legal)", "14"],
        ["4.6", "Project Risk Analysis", "15"],
        ["5", "System Design and Methodology", "16"],
        ["5.1", "Layered System Architecture", "16"],
        ["5.2", "End-to-End Data Flow Overview", "16"],
        ["5.3", "Dataset Collection and Understanding", "17"],
        ["5.4", "Apache Spark Big-Data Preprocessing Pipeline", "17"],
        ["5.5", "Machine Learning Model Development", "18"],
        ["5.6", "Empirical Model Evaluation and Verified Metrics", "18"],
        ["5.7", "Class Imbalance Mitigation and Data Leakage Prevention", "19"],
        ["5.8", "Model Limitations and Boundaries", "19"],
        ["5.9", "FastAPI Backend REST API Design", "20"],
        ["5.10", "React Presentation Layer Design", "21"],
        ["5.11", "Authentication, Session Security and RBAC", "21"],
        ["5.12", "Database Design and Relational Integrity", "22"],
        ["6", "Modules and Functional Description (10 Modules)", "23"],
        ["6.1", "Authentication and User Management", "23"],
        ["6.2", "Credit Risk Prediction Engine", "23"],
        ["6.3", "Risk Probability Visualization", "24"],
        ["6.4", "Financial Health Analysis", "24"],
        ["6.5", "Explainable AI (XAI) Module", "24"],
        ["6.6", "What-if Scenario Simulation", "25"],
        ["6.7", "Counterfactual Recommendation Suggestions", "25"],
        ["6.8", "Portfolio Analytics and Risk Distribution", "25"],
        ["6.9", "Fraud-Risk Screening Signals", "26"],
        ["6.10", "Model Monitoring and Performance Tracking", "26"],
        ["6.11", "Module Interaction Summary Table", "26"],
        ["7", "Data Flow, Database and UML Modeling", "28"],
        ["7.1", "Context-Level Data Flow Diagram (DFD Level 0)", "28"],
        ["7.2", "Level-1 Data Flow Diagram (Detailed Processes)", "28"],
        ["7.3", "Database Entities and Attribute Mapping", "29"],
        ["7.4", "Relational Mapping and Foreign Key Verification", "29"],
        ["7.5", "UML Use Case Model", "30"],
        ["7.6", "UML Sequence Model", "30"],
        ["8", "Implementation Details", "31"],
        ["8.1", "Development Environment and Toolchain", "31"],
        ["8.2", "FastAPI Backend Architecture", "31"],
        ["8.3", "React Frontend Architecture", "32"],
        ["8.4", "Machine Learning Model Packaging and Deserialization", "32"],
        ["8.5", "API Communication Protocol and JSON Schema", "33"],
        ["8.6", "Version Control, Git Workflows and Reproducibility", "33"],
        ["9", "Testing and Evaluation Plan", "34"],
        ["9.1", "Functional Test Suite (TC-01 to TC-10)", "34"],
        ["9.2", "Model Validation and Performance Verification", "35"],
        ["9.3", "Integration and API Boundary Testing", "35"],
        ["9.4", "Security and Vulnerability Testing", "36"],
        ["9.5", "Testing Limitations and Disclosures", "36"],
        ["10", "Expected Results, Limitations and Future Scope", "37"],
        ["10.1", "Expected System Outcomes", "37"],
        ["10.2", "Project Deliverables Checklist", "37"],
        ["10.3", "System Limitations", "38"],
        ["10.4", "Future Scope and Enhancements", "38"],
        ["11", "SWOT Analysis", "40"],
        ["12", "Conclusion", "41"],
        ["13", "Bibliography and References", "42"],
        ["14", "Software Engineering Process Model", "44"],
        ["15", "Machine Learning Model Specification", "45"],
        ["16", "Deployment Architecture and Cloud Hosting Plan", "47"],
        ["17", "Data Management, Security, and Governance", "49"],
        ["18", "Scalability, Performance and User Capacity", "51"],
        ["19", "System Design Diagrams (High-Resolution Figures 1 to 8)", "53"],
        ["20", "Deployment and Technical Status Summary", "62"]
    ]
    add_styled_table(doc, toc_headers, toc_data, col_widths=[Inches(1.0), Inches(4.5), Inches(0.8)], center_first_col=True)

print("Front matter builder initialized.")
