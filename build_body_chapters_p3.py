"""
Part 3 of the body chapters builder: Chapters 14 to 20 (including full-page high-resolution diagrams).
"""

import os
from docx.shared import Inches, Pt
from build_helpers_v2 import (
    add_styled_heading1, add_styled_heading2, add_styled_heading3,
    add_body_p, add_bullet_p, add_note_p, add_styled_table, add_diagram_figure
)

BASE_DIR = r"C:\Users\Saurabh Sen\Desktop\Banking_credit_risk"
ASSETS_DIR = os.path.join(BASE_DIR, "synopsis_assets")
DIAGRAMS_PNG_DIR = os.path.join(BASE_DIR, "diagrams_png")
REPORTS_DIR = os.path.join(BASE_DIR, "Backend", "reports")

def build_chapters_14_to_20(doc):
    # ==========================================
    # CHAPTER 14: SOFTWARE ENGINEERING PROCESS MODEL
    # ==========================================
    add_styled_heading1(doc, "14. SOFTWARE ENGINEERING PROCESS MODEL")
    add_body_p(doc, "The development of BankRisk AI adhered to the Iterative and Incremental Software Engineering Model. Unlike rigid waterfall methodologies, an iterative approach accommodates continuous refinement across empirical data science pipelines, API contract updates, and modern user interface interactions. The lifecycle was structured into six distinct, two-week iterations:")
    add_bullet_p(doc, "Conducted domain research on credit risk metrics, Basel guidelines, and established functional and non-functional specifications.", bold_prefix="Iteration 1 – Requirement Analysis & Architecture: ")
    add_bullet_p(doc, "Developed the FastAPI backend framework, configured SQLite persistence via SQLAlchemy ORM, and implemented BCrypt/JWT user authentication.", bold_prefix="Iteration 2 – Backend Foundation & Database: ")
    add_bullet_p(doc, "Built the Apache Spark data engineering pipeline for cleaning and ratio derivation, trained the Random Forest ensemble, and evaluated baseline metrics.", bold_prefix="Iteration 3 – Data Engineering & Model Training: ")
    add_bullet_p(doc, "Implemented XAI feature attribution, interactive What-if simulation sliders, and algorithmic counterfactual recommendations.", bold_prefix="Iteration 4 – Decision-Support Services: ")
    add_bullet_p(doc, "Developed the React 18 single-page application using Vite, integrating Axios clients, protected route guards, and chart visualizers.", bold_prefix="Iteration 5 – Frontend Dashboard & Analytics: ")
    add_bullet_p(doc, "Executed comprehensive functional test suites (TC-01 to TC-10), conducted API security audits, verified diagram notation, and completed technical documentation.", bold_prefix="Iteration 6 – System Verification & Documentation: ")

    # ==========================================
    # CHAPTER 15: MACHINE LEARNING MODEL SPECIFICATION
    # ==========================================
    add_styled_heading1(doc, "15. MACHINE LEARNING MODEL SPECIFICATION")
    add_body_p(doc, "The machine learning subsystem in BankRisk AI operates on Scikit-learn's Random Forest classifier, trained on engineered banking credit risk profiles. Model specifications and verified performance metrics are summarized below:")

    ml_specs_headers = ["Parameter / Attribute", "Implemented Technical Specification", "Engineering Justification"]
    ml_specs_data = [
        ["Algorithm", "RandomForestClassifier (Scikit-learn)", "Ensemble bagging reduces prediction variance and handles non-linear tabular interactions."],
        ["Number of Estimators", "200 decision trees (n_estimators=200)", "Ensures ensemble convergence and stable out-of-bag probability estimation."],
        ["Splitting Criterion", "Gini Impurity", "Evaluates purity of split candidates across tree nodes efficiently."],
        ["Class Weighting", "class_weight='balanced'", "Penalizes minority class errors inversely proportional to class frequencies, resolving class imbalance."],
        ["Random State Seed", "42 (fully reproducible seed)", "Ensures deterministic dataset splitting and tree construction."],
        ["Input Features (9)", "age, income, credit_score, loan_amount, existing_debt, employment_years, previous_default, debt_to_income, loan_to_income", "Captures demographic, financial capacity, debt burden, and repayment history dimensions."],
        ["Target Variable", "risk_level (Categorical: LOW, MEDIUM, HIGH)", "Multi-class categorization aligned with retail credit underwriting tiers."],
        ["Dataset Size", "1,000 total records (800 train, 200 test)", "Stratified 80/20 train/test partition preserving class distribution."],
        ["Overall Test Accuracy", "89.50% on held-out test partition", "Empirically verified across 200 unseen customer test records."],
        ["5-Fold Cross-Val F1", "87.39% mean (standard deviation: ±3.02%)", "Confirms model stability and low variance across varying data folds."],
        ["Macro ROC-AUC (OVR)", "0.9739 (97.39% multi-class discrimination)", "Demonstrates superior ranking discrimination across risk thresholds."]
    ]
    add_styled_table(doc, ml_specs_headers, ml_specs_data, col_widths=[Inches(1.8), Inches(2.5), Inches(2.7)], center_first_col=False)

    # Insert Confusion Matrix Image if present
    cm_path = os.path.join(REPORTS_DIR, "confusion_matrix.png")
    if os.path.exists(cm_path):
        add_diagram_figure(doc, cm_path, "Model Evaluation — Confusion Matrix (Held-out Test Partition)", "Empirical evaluation on 200 test records: 132 High-Risk, 35 Medium-Risk, and 12 Low-Risk true classifications.", width=Inches(4.5))

    # ==========================================
    # CHAPTER 16: DEPLOYMENT ARCHITECTURE AND CLOUD HOSTING PLAN
    # ==========================================
    add_styled_heading1(doc, "16. DEPLOYMENT ARCHITECTURE AND CLOUD HOSTING PLAN")
    add_body_p(doc, "BankRisk AI currently operates within a local workstation development environment. To transition the prototype to an enterprise cloud environment, a modern decoupled cloud deployment architecture is proposed:")
    dep_headers = ["System Component", "Proposed Cloud Platform", "Architectural Role & Configuration"]
    dep_data = [
        ["Presentation Layer", "Vercel / Cloudflare Pages", "Hosts compiled React 18 production build; distributes static assets via global CDN edge caching."],
        ["Backend API Service", "Render / Railway / AWS ECS", "Executes FastAPI ASGI service under Gunicorn/Uvicorn workers with automated container scaling."],
        ["Database Layer", "Neon / Supabase / AWS RDS", "Replaces local SQLite with managed PostgreSQL; provides automated daily snapshots and connection pooling."],
        ["Model Artifact", "Packaged with Backend Container / S3", "Pre-loads credit_risk_model.pkl during container initialization for instant sub-50ms inference."],
        ["Security & Secrets", "Environment Secrets / Doppler", "Injects JWT signing keys, database credentials, and CORS origins securely via runtime environment variables."]
    ]
    add_styled_table(doc, dep_headers, dep_data, col_widths=[Inches(1.8), Inches(2.2), Inches(3.0)], center_first_col=False)

    # ==========================================
    # CHAPTER 17: DATA MANAGEMENT, SECURITY, AND GOVERNANCE
    # ==========================================
    add_styled_heading1(doc, "17. DATA MANAGEMENT, SECURITY, AND GOVERNANCE")
    add_body_p(doc, "Credit risk applications handle sensitive financial data, demanding stringent security and governance controls:")
    add_bullet_p(doc, "Passwords undergo one-way salting and hashing via BCrypt before database storage. Plaintext passwords are never logged or stored.", bold_prefix="Cryptographic Password Protection: ")
    add_bullet_p(doc, "Stateless JWT access tokens carry short expiration windows (30 minutes). Stateful refresh tokens are hashed using SHA-256 and tracked in the database, allowing instant session revocation upon logout.", bold_prefix="Session Security & Token Rotation: ")
    add_bullet_p(doc, "Role-Based Access Control (RBAC) verifies user roles ('user' vs 'admin') across API dependency injectors, protecting sensitive admin registries.", bold_prefix="Authorization Boundaries: ")
    add_bullet_p(doc, "The SQLite schema enforces primary keys, foreign key constraints (refresh_tokens.user_id -> users.id), and unique indexes on email and token hashes.", bold_prefix="Relational Integrity: ")
    add_bullet_p(doc, "Sensitive configuration variables (secret keys, algorithm parameters) reside in `.env` files strictly excluded from version control via `.gitignore`.", bold_prefix="Secret Governance: ")

    # ==========================================
    # CHAPTER 18: SCALABILITY, PERFORMANCE AND USER CAPACITY
    # ==========================================
    add_styled_heading1(doc, "18. SCALABILITY, PERFORMANCE AND USER CAPACITY")
    add_body_p(doc, "Scalability analysis examines system throughput and latency under concurrent user workloads:")
    add_bullet_p(doc, "As an educational prototype on a single workstation, the target capacity is established at 20 to 50 concurrent active users. In local benchmarking, the FastAPI prediction handler responds within 15 to 45 milliseconds.", bold_prefix="Concurrent Capacity Target: ")
    add_bullet_p(doc, "SQLite uses database-level locking for write operations. Under high concurrent write traffic (e.g., thousands of simultaneous user registrations), database lock contention can occur.", bold_prefix="Database Bottleneck: ")
    add_bullet_p(doc, "To scale the system for enterprise deployment, the following strategies are planned: (1) Migrate SQLite to PostgreSQL with PgBouncer connection pooling; (2) Deploy FastAPI across multiple asynchronous Uvicorn workers behind an NGINX reverse proxy; (3) Cache static portfolio analytics in Redis; (4) Offload intensive batch Spark processing to asynchronous background Celery task queues.", bold_prefix="Horizontal Scaling Roadmap: ")

    # ==========================================
    # CHAPTER 19: SYSTEM DESIGN DIAGRAMS (HIGH-RESOLUTION)
    # ==========================================
    add_styled_heading1(doc, "19. SYSTEM DESIGN DIAGRAMS (HIGH-RESOLUTION)")
    add_body_p(doc, "This chapter presents the eight foundational architectural, data flow, database, and UML diagrams for BankRisk AI. Every diagram has been verified against the actual system implementation and rendered at high resolution for standard A4 publication.")

    # 1. Figure 1: DFD Level 0
    fig1_path = os.path.join(DIAGRAMS_PNG_DIR, "Figure_1_DFD_Level_0_Context_Diagram.png")
    add_diagram_figure(doc, fig1_path, "Figure 1. DFD Level 0 — Context Diagram", "Context-Level DFD: Models BankRisk AI as a single unified process interacting with external Analyst and Administrator actors.", width=Inches(6.2), add_page_break=True)

    # 2. Figure 2: DFD Level 1
    fig2_path = os.path.join(DIAGRAMS_PNG_DIR, "Figure_2_DFD_Level_1_Major_Processes.png")
    add_diagram_figure(doc, fig2_path, "Figure 2. DFD Level 1 — Major Processes", "Level-1 DFD: Decomposes system into Processes 1.0 to 5.0 and data stores D1 (users), D2 (refresh_tokens), D3 (customers), and D4 (model artifact).", width=Inches(6.0), add_page_break=True)

    # 3. Figure 3: Database Schema Design
    fig3_path = os.path.join(DIAGRAMS_PNG_DIR, "Figure_3_Database_Schema_Design.png")
    add_diagram_figure(doc, fig3_path, "Figure 3. Database Schema Design — Implemented View", "Implemented SQLite Database Schema: Exact fields, constraints, data types, and 1:N relationship between users and refresh_tokens.", width=Inches(6.2), add_page_break=True)

    # 4. Figure 4: ER Diagram
    fig4_path = os.path.join(DIAGRAMS_PNG_DIR, "Figure_4_ER_Diagram.png")
    add_diagram_figure(doc, fig4_path, "Figure 4. ER Diagram — Conceptual Data Model", "Entity-Relationship Diagram: Conceptual mapping of USERS, REFRESH_TOKENS (1:N), and independent CUSTOMERS entity.", width=Inches(6.2), add_page_break=True)

    # 5. Figure 5: UML Use Case Diagram
    fig5_path = os.path.join(DIAGRAMS_PNG_DIR, "Figure_5_UML_Use_Case_Diagram.png")
    add_diagram_figure(doc, fig5_path, "Figure 5. UML Use Case Diagram", "UML Use Case Diagram: Interaction associations between Authenticated User and Administrator across 11 system use cases.", width=Inches(6.2), add_page_break=True)

    # 6. Figure 6: System Architecture Diagram
    fig6_path = os.path.join(DIAGRAMS_PNG_DIR, "Figure_6_System_Architecture_Diagram.png")
    add_diagram_figure(doc, fig6_path, "Figure 6. System Architecture Diagram", "Layered System Architecture: Client/Presentation (React 18), API Layer (FastAPI), Application Logic, Persistence (SQLite), and Model Inference.", width=Inches(6.2), add_page_break=True)

    # 7. Figure 7: UML Sequence Diagram
    fig7_path = os.path.join(DIAGRAMS_PNG_DIR, "Figure_7_UML_Sequence_Diagram_Credit_Risk.png")
    add_diagram_figure(doc, fig7_path, "Figure 7. UML Sequence Diagram — Credit Risk Prediction", "UML Sequence Diagram: Asynchronous message trace across User, React UI, FastAPI /predict-risk, Pydantic, Feature Preparation, and Random Forest.", width=Inches(6.2), add_page_break=True)

    # 8. Figure 8: UML Activity Diagram
    fig8_path = os.path.join(DIAGRAMS_PNG_DIR, "Figure_8_UML_Activity_Diagram_Prediction_Workflow.png")
    add_diagram_figure(doc, fig8_path, "Figure 8. UML Activity Diagram — Prediction Workflow", "UML Activity Diagram: Control flow from input submission through validation branch, ratio calculation, model inference, to JSON response display.", width=Inches(6.0), add_page_break=True)

    # ==========================================
    # CHAPTER 20: DEPLOYMENT AND TECHNICAL STATUS SUMMARY
    # ==========================================
    add_styled_heading1(doc, "20. DEPLOYMENT AND TECHNICAL STATUS SUMMARY")
    add_body_p(doc, "This chapter presents the comprehensive technical audit matrix, verifying implemented components against planned and proposed extensions:")

    status_headers = ["Technical Area", "Component / Feature", "Implementation Status", "Technical Verification & Qualifications"]
    status_data = [
        ["Presentation Layer", "React 18 Dashboard UI", "IMPLEMENTED", "Vite build, React Router v6, responsive Layouts, Axios interceptors, JWT storage."],
        ["API Services", "FastAPI Asynchronous Backend", "IMPLEMENTED", "12 endpoints across 10 modular routers; Pydantic v2 schemas; sub-50ms inference."],
        ["Authentication", "JWT & BCrypt Security", "IMPLEMENTED", "Salted password hashing; JWT access tokens; SHA-256 refresh token rotation in DB."],
        ["Database Layer", "SQLite / SQLAlchemy ORM", "IMPLEMENTED", "users, refresh_tokens (1:N), customers tables verified; parameterised queries."],
        ["Cloud Database", "Managed PostgreSQL Migration", "PLANNED / PROPOSED", "Architecture designed for Supabase/Neon PostgreSQL; not active in local prototype."],
        ["Data Engineering", "Apache Spark (PySpark) Pipeline", "IMPLEMENTED", "PySpark 3.4+ scripts for null filtering, deduplication, and Parquet/CSV feature export."],
        ["ML Classification", "Random Forest Ensemble (200 trees)", "IMPLEMENTED", "Balanced class-weight model achieves 89.50% test accuracy, 0.9739 ROC-AUC."],
        ["Model Monitoring", "MLflow / Drift Tracking", "PARTIALLY IMPLEMENTED", "Basic model metadata & status API active; automated data drift retraining is proposed."],
        ["Explainable AI", "Global Feature Importance (MDI)", "IMPLEMENTED", "Global MDI importance scores computed and visualized in Explainable AI dashboard."],
        ["Explainable AI", "Local SHAP / LIME Explanations", "PLANNED / PROPOSED", "TreeSHAP local feature attribution designed as future enhancement."],
        ["Scenario Analysis", "What-if Simulation & Counterfactuals", "IMPLEMENTED", "Interactive UI sliders evaluate hypothetical risk shifts without modifying database."],
        ["Fraud Screening", "Rule-Based Anomaly Indicators", "IMPLEMENTED", "Heuristic screening flags active; supervised fraud classification is proposed."],
        ["Live Bureau Feeds", "CIBIL / Experian Bureau Integration", "PLANNED / PROPOSED", "Academic prototype uses offline data; live API integration is future scope."]
    ]
    add_styled_table(doc, status_headers, status_data, col_widths=[Inches(1.5), Inches(2.0), Inches(1.5), Inches(2.2)], center_first_col=False)

    add_body_p(doc, "Academic Project Verification Sign-off:")
    add_body_p(doc, "Student Researchers: Saurabh Sen (0228AS241027) & Palak Rai (0228AS241018)", bold_prefix="Candidates: ")
    add_body_p(doc, "Ms. Swati Thakur, Assistant Professor, Department of Artificial Intelligence & Data Science", bold_prefix="Project Guide: ")
    add_body_p(doc, "Prof. Nitin Shukla, Head of Department, Department of Artificial Intelligence & Data Science", bold_prefix="Head of Department: ")
    add_body_p(doc, "Dr. Avinash Gour, Principal, Shri Ram Group of Institutions (SRGI), Jabalpur", bold_prefix="Principal: ")
    add_body_p(doc, "Academic Session: 2026–2027 | Affiliated to: Rajiv Gandhi Proudyogiki Vishwavidyalaya (RGPV), Bhopal (M.P.)", bold_prefix="Academic Affiliation: ")

print("Chapters 14 to 20 builder initialized.")
