"""
Part 2 of the body chapters builder: Chapters 7 to 13.
"""

import os
from docx.shared import Inches, Pt
from build_helpers_v2 import (
    add_styled_heading1, add_styled_heading2, add_styled_heading3,
    add_body_p, add_bullet_p, add_note_p, add_styled_table
)

def build_chapters_7_to_13(doc):
    # ==========================================
    # CHAPTER 7: DATA FLOW, DATABASE AND UML DESIGN
    # ==========================================
    add_styled_heading1(doc, "7. DATA FLOW, DATABASE AND UML MODELING")
    
    add_styled_heading2(doc, "7.1 Context-Level Data Flow Diagram (DFD Level 0)")
    add_body_p(doc, "At the highest abstraction level, the Context-Level DFD (Level 0) models the entire BankRisk AI platform as a single centralized process (Process 0: 'BankRisk AI Credit Risk Intelligence & Decision Support System'). The diagram models all external entities interacting across system boundaries:")
    add_bullet_p(doc, "Submits login credentials, borrower and loan attributes, What-if simulation parameters, and requests for financial analysis. In return, receives authentication tokens, predicted risk tiers, calibrated probability distributions, and analytical cards.", bold_prefix="Analyst / Authenticated User: ")
    add_bullet_p(doc, "Submits administrative credentials, role assignment requests, and user audit queries. Receives authorized system management data, user registries, and access logs.", bold_prefix="Administrator (Role-Based Actor): ")
    add_body_p(doc, "Conforming strictly to DeMarco/Yourdon DFD balancing standards, internal data stores (SQLite database) and algorithmic components (Random Forest model) are abstracted inside Process 0 and decomposed in Level 1.")

    add_styled_heading2(doc, "7.2 Level-1 Data Flow Diagram (Detailed Processes)")
    add_body_p(doc, "The Level-1 DFD decomposes Process 0 into five cohesive sub-processes, establishing balanced data flows between external actors, processes, and internal data stores:")
    add_bullet_p(doc, "Validates incoming user credentials against data store D1 (users), verifies password hashes, generates JWT tokens, and writes active session hashes to D2 (refresh_tokens).", bold_prefix="Process 1.0 (Authenticate User): ")
    add_bullet_p(doc, "Facilitates CRUD operations on borrower registries in data store D3 (customers), supporting search, profile creation, and financial updates.", bold_prefix="Process 2.0 (Manage Customer Records): ")
    add_bullet_p(doc, "Receives raw borrower attributes from the user or D3, performs Pydantic boundary validation, and derives Debt-to-Income and Loan-to-Income ratios.", bold_prefix="Process 3.0 (Validate & Prepare Features): ")
    add_bullet_p(doc, "Submits prepared feature vectors to data store D4 (trained model artifact: credit_risk_model.pkl), executes decision-tree ensemble voting, and calculates class probabilities.", bold_prefix="Process 4.0 (Predict Credit Risk): ")
    add_bullet_p(doc, "Orchestrates XAI feature attribution, What-if scenario recalculation, portfolio aggregation, and fraud signal screening, returning structured JSON payloads to the presentation layer.", bold_prefix="Process 5.0 (Generate Analysis & Return Results): ")
    add_body_p(doc, "DFD Structural Rule: In accordance with standard DFD syntax, no direct data flows exist between external entities and internal data stores; all data read/write transactions are mediated by numbered processes.")

    add_styled_heading2(doc, "7.3 Database Entities and Attribute Mapping")
    add_body_p(doc, "The physical database structure is realized in SQLite via SQLAlchemy ORM. The schema comprises three distinct relational entities:")
    db_headers = ["Table Name", "Column Name", "SQL Data Type", "Constraints & Modifiers", "Domain Purpose"]
    db_data = [
        ["users", "id", "INTEGER", "PRIMARY KEY, INDEXED", "Unique surrogate user identifier"],
        ["users", "name", "VARCHAR(100)", "NOT NULL", "Full legal name of analyst/admin"],
        ["users", "email", "VARCHAR(255)", "UNIQUE, INDEXED, NOT NULL", "Login username / email address"],
        ["users", "hashed_password", "VARCHAR(255)", "NOT NULL", "BCrypt one-way password hash"],
        ["users", "role", "VARCHAR(20)", "NOT NULL, DEFAULT 'user'", "Role-based access role (user / admin)"],
        ["users", "is_active", "BOOLEAN", "NOT NULL, DEFAULT TRUE", "Account active/suspended status"],
        ["users", "created_at", "DATETIME", "SERVER DEFAULT NOW()", "Account creation timestamp"],
        ["refresh_tokens", "id", "INTEGER", "PRIMARY KEY, INDEXED", "Unique token transaction identifier"],
        ["refresh_tokens", "user_id", "INTEGER", "FK (users.id), NOT NULL, INDEX", "References owning user account"],
        ["refresh_tokens", "token_hash", "VARCHAR(64)", "UNIQUE, INDEXED, NOT NULL", "SHA-256 hash of issued refresh token"],
        ["refresh_tokens", "expires_at", "DATETIME", "NOT NULL", "Session expiration timestamp"],
        ["refresh_tokens", "revoked_at", "DATETIME", "NULLABLE", "Timestamp of explicit user logout"],
        ["refresh_tokens", "created_at", "DATETIME", "SERVER DEFAULT NOW()", "Token generation timestamp"],
        ["customers", "id", "INTEGER", "PRIMARY KEY, INDEXED", "Unique customer registry identifier"],
        ["customers", "name", "VARCHAR(100)", "NOT NULL", "Borrower full name"],
        ["customers", "age", "INTEGER", "NULLABLE", "Borrower chronological age in years"],
        ["customers", "income", "FLOAT", "NULLABLE", "Annual verified income (INR)"],
        ["customers", "credit_score", "INTEGER", "NULLABLE", "Bureau credit score (300 to 850)"],
        ["customers", "loan_amount", "FLOAT", "NULLABLE", "Requested loan principal (INR)"],
        ["customers", "existing_debt", "FLOAT", "NULLABLE", "Outstanding debt balance (INR)"],
        ["customers", "employment_years", "FLOAT", "NULLABLE", "Continuous employment tenure"],
        ["customers", "previous_default", "BOOLEAN", "NULLABLE", "Historical default indicator flag"],
        ["customers", "risk_level", "VARCHAR(20)", "NULLABLE", "Assigned risk level (LOW/MED/HIGH)"]
    ]
    add_styled_table(doc, db_headers, db_data, col_widths=[Inches(1.2), Inches(1.5), Inches(1.2), Inches(1.8), Inches(1.8)], center_first_col=False)

    add_styled_heading2(doc, "7.4 Relational Mapping and Foreign Key Verification")
    add_body_p(doc, "Relational Verification Findings: (1) A one-to-many (1:N) relationship connects `users` and `refresh_tokens`, where one user may maintain zero or multiple active device refresh tokens, each referencing `users.id`. (2) The `customers` table operates as an independent registry entity with no foreign key constraint linking it to `users`. (3) In alignment with source code verification (`Backend/app/models.py`), no `predictions` table exists in the database schema; risk predictions are evaluated in real time in memory, delivering sub-50ms response latency without database I/O bottlenecks.")

    add_styled_heading2(doc, "7.5 UML Use Case Model")
    add_body_p(doc, "The UML Use Case diagram models functional interactions across system boundaries between two primary actors:")
    add_bullet_p(doc, "Accesses Login/Logout, View Dashboard, View/Manage Customer Records, Request Credit Risk Prediction, View Risk Probability, View Financial Health, View Explanation, Run What-if Simulation, View Counterfactual Suggestions, Review Portfolio Analytics, Inspect Fraud-Risk Signals, and View Model Monitoring.", bold_prefix="Authenticated User (Credit Analyst): ")
    add_bullet_p(doc, "Inherits authenticated user capabilities and possesses exclusive authorization to access protected Admin Views, audit registered users, and inspect session tokens.", bold_prefix="Administrator (Role-Based Actor): ")

    add_styled_heading2(doc, "7.6 UML Sequence Model")
    add_body_p(doc, "The UML Sequence diagram formalizes the operational message exchange during credit risk prediction: User -> React UI -> FastAPI `/predict-risk` -> Pydantic `CustomerInput` -> Feature Preparation -> Random Forest Model (`predict()` & `predict_proba()`) -> JSON response -> React UI -> Display. SQLite database operations are intentionally absent from this critical inference path to maximize throughput.")

    # ==========================================
    # CHAPTER 8: IMPLEMENTATION DETAILS
    # ==========================================
    add_styled_heading1(doc, "8. IMPLEMENTATION DETAILS")

    add_styled_heading2(doc, "8.1 Development Environment and Toolchain")
    add_body_p(doc, "The system was engineered and tested in a modern Windows 64-bit workstation environment utilizing Visual Studio Code. Python 3.10+ serves as the backend runtime, managed via a dedicated virtual environment (`venv`). Frontend development utilizes Node.js 18+ and Vite as the high-speed bundle and build toolchain.")

    add_styled_heading2(doc, "8.2 FastAPI Backend Architecture")
    add_body_p(doc, "The backend service is initialized via `Backend/app/main.py`. FastAPI registers modular API routers with designated URL prefixes: `ml_router`, `financial_health_router`, `explainable_ai_router`, `what_if_router`, `counterfactual_router`, `portfolio_risk_router` (`/api`), `fraud_risk_router` (`/api`), `model_monitoring_router` (`/api`), `auth_router`, `customer_router`, and `token_router`. Database tables are auto-created upon startup via `Base.metadata.create_all(bind=engine)`. CORS middleware is configured to permit secure cross-origin requests from the React development server.")

    add_styled_heading2(doc, "8.3 React Frontend Architecture")
    add_body_p(doc, "The frontend client (`frontend/src/`) is structured into modular component directories: `components/` (StatCard, RiskBadge, LoadingSpinner, Toast), `layouts/` (`DashboardLayout`), `context/` (`AuthContext` managing JWT tokens and session state), `pages/` (individual dashboard views), and `services/` (`api.js`). Centralized Axios interceptors inject the `Authorization: Bearer <token>` header into outgoing requests and catch 401/403/422 HTTP errors gracefully.")

    add_styled_heading2(doc, "8.4 Machine Learning Model Packaging and Deserialization")
    add_body_p(doc, "The trained Random Forest model is serialized via `joblib.dump()` into `Backend/models/credit_risk_model.pkl`. Upon FastAPI application boot, the model is deserialized into memory once, ensuring zero model-loading overhead during live inference calls.")

    add_styled_heading2(doc, "8.5 API Communication Protocol and JSON Schema")
    add_body_p(doc, "Inference endpoints adhere strictly to RESTful HTTP standards. The `/predict-risk` endpoint consumes a JSON payload conforming to the Pydantic schema: `age` (int), `income` (float), `credit_score` (int), `loan_amount` (float), `existing_debt` (float), `employment_years` (float), and `previous_default` (int). It returns a standardized response containing `risk_level` (string) and `probabilities` (dictionary mapping LOW, MEDIUM, and HIGH classes to percentage floats).")

    add_styled_heading2(doc, "8.6 Version Control, Git Workflows and Reproducibility")
    add_body_p(doc, "Source code is tracked via Git and synchronized with GitHub. To safeguard operational security, `.gitignore` explicitly filters out Python virtual environments (`venv/`), Node package directories (`node_modules/`), compiled bytecode (`__pycache__/`), local database files (`credit_risk.db`), and sensitive environment configuration files (`.env`).")

    # ==========================================
    # CHAPTER 9: TESTING AND EVALUATION PLAN
    # ==========================================
    add_styled_heading1(doc, "9. TESTING AND EVALUATION PLAN")

    add_styled_heading2(doc, "9.1 Functional Test Suite (TC-01 to TC-10)")
    add_body_p(doc, "Comprehensive functional test cases were designed and executed to validate API endpoints, authorization boundaries, and database transactions:")
    tc_headers = ["Test ID", "Test Scenario", "Input Parameters", "Expected Result", "Actual Test Outcome"]
    tc_data = [
        ["TC-01", "User Registration", "Valid unique email, name, secure password", "HTTP 200/201, User created in DB", "PASSED (User registered)"],
        ["TC-02", "User Login (Valid)", "Registered email and correct password", "HTTP 200, JWT access & refresh tokens", "PASSED (Tokens issued)"],
        ["TC-03", "User Login (Invalid)", "Registered email and incorrect password", "HTTP 401 Unauthorized error response", "PASSED (Access denied)"],
        ["TC-04", "Protected Route Guard", "GET /customers/ without Bearer token", "HTTP 401 Unauthorized response", "PASSED (401 returned)"],
        ["TC-05", "Valid Prediction", "Complete 7-feature borrower payload", "HTTP 200, risk_level & probabilities", "PASSED (Sub-50ms inference)"],
        ["TC-06", "Zero Income Validation", "income = 0, valid remaining features", "HTTP 422 or controlled validation error", "PASSED (Validation error)"],
        ["TC-07", "Customer Record Retrieval", "Authenticated request to /customers/", "HTTP 200, JSON list of customer records", "PASSED (Records returned)"],
        ["TC-08", "What-if Scenario Execution", "Modified loan amount and income values", "HTTP 200, simulated risk shift payload", "PASSED (Simulation returned)"],
        ["TC-09", "Non-Admin Admin Access", "Standard user token to /admin route", "Redirect to unauthorized / 403 Forbidden", "PASSED (Route blocked)"],
        ["TC-10", "Admin Access Verification", "Admin user token to /admin route", "HTTP 200, Admin management panel renders", "PASSED (Panel rendered)"]
    ]
    add_styled_table(doc, tc_headers, tc_data, col_widths=[Inches(0.8), Inches(1.6), Inches(1.8), Inches(1.8), Inches(1.5)], center_first_col=True)

    add_styled_heading2(doc, "9.2 Model Validation and Performance Verification")
    add_body_p(doc, "Empirical model validation on the held-out 200-record test set confirmed an overall accuracy of 89.50%, a 5-fold cross-validation mean F1-score of 87.39% (±3.02%), and a multi-class Macro ROC-AUC of 0.9739. The confusion matrix verified 132 true high-risk predictions out of 143 actual high-risk test instances.")

    add_styled_heading2(doc, "9.3 Integration and API Boundary Testing")
    add_body_p(doc, "Integration tests verified seamless end-to-end communication between React Axios requests, FastAPI Pydantic parsing, Scikit-learn inference, and SQLite ORM queries. Token expiration and refresh handling were verified across simulated multi-minute user sessions.")

    add_styled_heading2(doc, "9.4 Security and Vulnerability Testing")
    add_bullet_p(doc, "Confirmed that passwords stored in the SQLite database use salted BCrypt hashes and cannot be reverse-engineered.", bold_prefix="Password Encryption: ")
    add_bullet_p(doc, "Verified that modifying the JWT payload signature results in immediate token rejection by FastAPI's security handlers.", bold_prefix="Token Signature Integrity: ")
    add_bullet_p(doc, "Confirmed that database queries execute through SQLAlchemy parameterized ORM statements, eliminating SQL injection vulnerabilities.", bold_prefix="SQL Injection Prevention: ")

    add_styled_heading2(doc, "9.5 Testing Limitations and Disclosures")
    add_body_p(doc, "Testing was conducted on an academic synthetic dataset. While functional software pipelines operate flawlessly, model validation on real-world banking credit records remains necessary prior to commercial deployment.")

    # ==========================================
    # CHAPTER 10: EXPECTED RESULTS, LIMITATIONS AND FUTURE SCOPE
    # ==========================================
    add_styled_heading1(doc, "10. EXPECTED RESULTS, LIMITATIONS AND FUTURE SCOPE")

    add_styled_heading2(doc, "10.1 Expected System Outcomes")
    add_body_p(doc, "The completed BankRisk AI system delivers a fully functional web-based AI decision support prototype. Underwriters can securely register, log in, manage customer profiles, submit borrower attributes for sub-50ms risk prediction, visualize probability distributions, analyze financial ratios, simulate What-if scenarios, inspect counterfactual advice, aggregate portfolio risk, and observe model health.")

    add_styled_heading2(doc, "10.2 Project Deliverables Checklist")
    add_bullet_p(doc, "Fully integrated single-page application built with React 18, Vite, React Router, and Axios.", bold_prefix="React Presentation Layer: ")
    add_bullet_p(doc, "Modular RESTful microservice built with FastAPI, Uvicorn, and Pydantic v2.", bold_prefix="FastAPI Application Backend: ")
    add_bullet_p(doc, "Relational database schema with SQLAlchemy ORM models (User, RefreshToken, Customer).", bold_prefix="SQLite Persistence Tier: ")
    add_bullet_p(doc, "Serialized Random Forest ensemble (credit_risk_model.pkl) achieving 89.50% test accuracy.", bold_prefix="Machine Learning Artifacts: ")
    add_bullet_p(doc, "PySpark pipeline for automated data quality checking, null filtering, and feature derivation.", bold_prefix="Apache Spark Data Pipeline: ")
    add_bullet_p(doc, "Comprehensive, university-submission-ready minor project synopsis in editable DOCX and print-ready PDF formats.", bold_prefix="Technical Documentation: ")

    add_styled_heading2(doc, "10.3 System Limitations")
    add_bullet_p(doc, "The current model is trained on an academic dataset of 1,000 records; real-world bank datasets contain millions of historical loans.", bold_prefix="Dataset Scale: ")
    add_bullet_p(doc, "SQLite is optimized for single-instance applications; enterprise concurrency requires migration to PostgreSQL.", bold_prefix="Database Concurrency: ")
    add_bullet_p(doc, "No live integration with external credit bureaus or automated payment gateways.", bold_prefix="External Integrations: ")

    add_styled_heading2(doc, "10.4 Future Scope and Enhancements")
    add_bullet_p(doc, "Incorporate deep gradient boosting algorithms (XGBoost, LightGBM, CatBoost) and compare cross-validation stability against Random Forest.", bold_prefix="Advanced Algorithm Exploration: ")
    add_bullet_p(doc, "Implement Kernel SHAP and TreeSHAP for fine-grained local feature explanations on individual borrower profiles.", bold_prefix="Enhanced Explainability: ")
    add_bullet_p(doc, "Migrate persistence layer from SQLite to managed PostgreSQL (e.g., Supabase or Neon) with connection pooling and automated backups.", bold_prefix="Cloud Database Migration: ")
    add_bullet_p(doc, "Establish automated MLOps pipelines using MLflow to track model experiments, data drift, and continuous model retraining.", bold_prefix="MLOps & Drift Tracking: ")

    # ==========================================
    # CHAPTER 11: SWOT ANALYSIS
    # ==========================================
    add_styled_heading1(doc, "11. SWOT ANALYSIS")
    swot_headers = ["Strategic Dimension", "Internal / External Factor", "Detailed Analysis for BankRisk AI Prototype"]
    swot_data = [
        ["STRENGTHS", "Internal Architectural Synergy", "• Complete end-to-end integration: PySpark + FastAPI + Scikit-learn + React 18.\n• Decoupled modular design with 10 functional decision-support modules.\n• Enterprise security: BCrypt password hashing, JWT rotation, and RBAC guards.\n• Empirically verified Random Forest accuracy (89.50%) with balanced weighting."],
        ["WEAKNESSES", "Internal Prototype Boundaries", "• Academic dataset scale (1,000 records) limits real-world generalizability.\n• SQLite single-file database introduces concurrency limitations under heavy traffic.\n• Absence of probability calibration (Platt scaling / Isotonic regression).\n• Fraud-risk module relies on rule heuristics rather than supervised fraud models."],
        ["OPPORTUNITIES", "External Industry Potential", "• Integration with live core banking APIs and official credit bureau feeds (CIBIL/FICO).\n• Deployment to cloud infrastructure (Vercel + Render + Managed PostgreSQL).\n• Integration of deep tabular models (TabNet) and advanced TreeSHAP explainability.\n• Extension to small-business (SME) and commercial credit risk underwriting."],
        ["THREATS", "External Environmental Risks", "• Stringent financial regulatory compliance standards (GDPR, Fair Lending Acts, RBI).\n• Systemic macroeconomic shocks causing sudden borrower distribution drift.\n• Cyber-security threats, session hijacking, and adversarial evasion attacks.\n• Algorithmic bias leading to disparate impact if trained on unrepresentative data."]
    ]
    add_styled_table(doc, swot_headers, swot_data, col_widths=[Inches(1.5), Inches(1.8), Inches(4.2)], center_first_col=True)

    # ==========================================
    # CHAPTER 12: CONCLUSION
    # ==========================================
    add_styled_heading1(doc, "12. CONCLUSION")
    add_body_p(doc, "The BankRisk AI project successfully designs, implements, and evaluates a comprehensive AI-Powered Banking Credit Risk Intelligence and Decision Support System. Developed as an academic minor project in the Department of Artificial Intelligence and Data Science at Shri Ram Group of Institutions (SRGI), Jabalpur, affiliated to Rajiv Gandhi Proudyogiki Vishwavidyalaya (RGPV), Bhopal, the project bridges the divide between theoretical machine learning modeling and full-stack software engineering.")
    add_body_p(doc, "By combining Apache Spark for big-data quality assurance and feature engineering, Scikit-learn for balanced Random Forest ensemble classification (achieving 89.50% test accuracy and 0.9739 Macro ROC-AUC), Python FastAPI for sub-50ms REST API services, SQLAlchemy for relational persistence, and React 18 for responsive dashboard visualization, the system realizes a complete, verifiable prototype.")
    add_body_p(doc, "The inclusion of ten specialized modules—encompassing user authentication, credit risk prediction, risk probability visualization, financial health analysis, explainable AI, What-if simulation, counterfactual suggestions, portfolio analytics, fraud-risk screening, and model monitoring—demonstrates a holistic, responsible approach to AI adoption in banking. The project underscores the essential principle that AI in lending must serve as a transparent, explainable decision-support tool under human underwriter governance, rather than an opaque autonomous gatekeeper.")

    # ==========================================
    # CHAPTER 13: BIBLIOGRAPHY AND REFERENCES
    # ==========================================
    add_styled_heading1(doc, "13. BIBLIOGRAPHY AND REFERENCES")
    refs = [
        "Ayari, H., Guetari, R., & Kraïem, N. (2025). Machine learning powered financial credit scoring: A systematic literature review. Artificial Intelligence Review, 58(4), 114–145. https://doi.org/10.1007/s10462-025-11416-2",
        "Bussmann, N., Giudici, P., Marinelli, D., & Papenbrock, J. (2021). Explainable Machine Learning in Credit Risk Management. Computational Economics, 57(1), 203–216. https://doi.org/10.1007/s10614-020-10042-0",
        "Breiman, L. (2001). Random Forests. Machine Learning, 45(1), 5–32. https://doi.org/10.1023/A:1010933404324",
        "Altman, E. I. (1968). Financial Ratios, Discriminant Analysis and the Prediction of Corporate Bankruptcy. The Journal of Finance, 23(4), 589–609. https://doi.org/10.1111/j.1540-6261.1968.tb00843.x",
        "Aboulmaouda, R., Slimani, K., & Chaoui, N. E. H. (2026). Credit Risk Scoring in the Age of AI: A Systematic Comparison of Traditional, ML, and DL Models Based on Accuracy, Stability, and Interpretability. Journal of Risk and Financial Management, 19(7), 526–548. https://doi.org/10.3390/jrfm19070526",
        "Bahlool, R., Hewahi, N., & Elmedany, W. (2026). Performance, Fairness, and Explainability in AI-Based Credit Scoring: A Systematic Literature Review. Journal of Risk and Financial Management, 19(2), 104–130. https://doi.org/10.3390/jrfm19020104",
        "Hashimoto, R., Miura, K., & Yoshizaki, Y. (2023). Application of Machine Learning to a Credit Rating Classification Model: Techniques for Improving the Explainability of Machine Learning. Bank of Japan Working Paper Series, No. 23-E-6. https://www.boj.or.jp/en/research/wps_rev/wps_2023/wp23e06.htm",
        "Breeden, J. L. (2020). A Survey of Machine Learning in Credit Risk. Federal Reserve Bank of Philadelphia Conference Series. https://www.philadelphiafed.org/consumer-finance/credit-risk-survey",
        "Scikit-learn Developers. (2023). sklearn.ensemble.RandomForestClassifier Specification. Scikit-learn Documentation. https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html",
        "FastAPI Documentation. (2023). FastAPI: High Performance Modern Python Web Framework. Tiangolo. https://fastapi.tiangolo.com/",
        "React Official Documentation. (2023). React: The Library for Web and Native User Interfaces. Meta Open Source. https://react.dev/",
        "SQLAlchemy Authors. (2023). SQLAlchemy: The Database Toolkit for Python. SQLAlchemy 2.0 Documentation. https://docs.sqlalchemy.org/",
        "SQLite Development Team. (2023). SQLite Database Engine Architecture and Documentation. https://www.sqlite.org/docs.html",
        "Apache Spark Community. (2023). PySpark Documentation: Spark SQL and DataFrames. Apache Software Foundation. https://spark.apache.org/docs/latest/api/python/",
        "pandas Development Team. (2023). pandas: Powerful Python Data Analysis Toolkit. https://pandas.pydata.org/docs/",
        "Harris, C. R., et al. (2020). Array Programming with NumPy. Nature, 585, 357–362. https://doi.org/10.1038/s41586-020-2649-2"
    ]
    for idx, ref in enumerate(refs, 1):
        add_body_p(doc, f"[{idx}] {ref}")

print("Chapters 7 to 13 builder initialized.")
