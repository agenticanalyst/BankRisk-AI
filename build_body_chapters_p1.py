"""
Part 1 of the body chapters builder: Chapters 1 to 6.
"""

import os
from docx.shared import Inches, Pt
from build_helpers_v2 import (
    add_styled_heading1, add_styled_heading2, add_styled_heading3,
    add_body_p, add_bullet_p, add_note_p, add_styled_table
)

def build_chapters_1_to_6(doc):
    # ==========================================
    # CHAPTER 1: INTRODUCTION
    # ==========================================
    add_styled_heading1(doc, "1. INTRODUCTION AND PROBLEM BACKGROUND")
    add_body_p(doc, "Banking and financial credit intermediation form the economic backbone of modern industrial and consumer society. Commercial banks, retail lenders, housing finance corporations, and micro-lending institutions mobilize domestic savings and channel capital to individuals, entrepreneurs, and corporations. By granting loans, lending institutions stimulate capital formation, industrial capacity expansion, employment generation, and consumption. However, the extension of credit is inherently accompanied by uncertainty: the probability that a borrower will default on contractual obligations, missing interest payments or failing to repay principal capital. This critical financial vulnerability is formally termed Credit Risk.")
    add_body_p(doc, "Effective credit risk management requires institutional lenders to identify, evaluate, monitor, and mitigate default probabilities across diverse borrower demographics. Traditionally, credit underwriters assess creditworthiness through manual scrutiny of financial records, credit bureau scorecards (such as CIBIL, Equifax, or FICO), debt-to-income ratios, collateral coverage, employment continuity, and qualitative credit officer judgement. While this multi-layered framework has sustained retail banking for decades, the exponential expansion of consumer loan volumes, the rise of digital lending platforms, and the velocity of contemporary financial transactions have introduced severe operational bottlenecks.")
    add_body_p(doc, "The advent of applied Artificial Intelligence (AI) and Machine Learning (ML) presents transformative potential for retail banking. Machine learning classification models are capable of analyzing high-dimensional, non-linear relationships across heterogeneous borrower variables that static linear scorecards fail to capture. Nonetheless, deploying machine learning in high-stakes financial domains requires rigorous standards of explainability, data governance, algorithmic fairness, validation, and human oversight. BankRisk AI is developed as an academic engineering prototype to demonstrate how modern machine learning, distributed data engineering (Apache Spark), and full-stack software architecture (FastAPI and React) converge into a secure, transparent, and unified Decision Support System (DSS) for credit risk intelligence.")

    add_styled_heading2(doc, "1.1 Background of Credit Risk")
    add_body_p(doc, "A credit default event occurs when an obligor violates contractual loan covenants, resulting in delinquency, restructuring, or complete write-off. In retail lending, defaults can arise from sudden economic shocks, employment termination, unsustainable debt accumulation, or systemic macroeconomic stress. Financial institutions categorize credit risk under three foundational components: Exposure at Default (EAD), Probability of Default (PD), and Loss Given Default (LGD).")
    add_body_p(doc, "Credit scoring systems operationalize Probability of Default (PD) by translating borrower financial histories, debt obligations, income metrics, and behavioral variables into a quantifiable risk score or discrete risk classification (e.g., LOW, MEDIUM, HIGH). Under the Basel Accords (Basel II, III, and IV regulatory frameworks), banking institutions are mandated to maintain risk-weighted regulatory capital reserves proportionate to portfolio default probabilities. Consequently, precise, data-driven credit risk estimation directly impacts a financial institution's profitability, solvency, and liquidity management.")

    add_styled_heading2(doc, "1.2 Problem Statement")
    add_body_p(doc, "In conventional banking environments, credit underwriters and risk analysts confront three structural operational challenges:")
    add_bullet_p(doc, "Borrower financial metrics, loan details, repayment track records, and analytical models are isolated across disparate legacy banking databases and spreadsheet applications, forcing manual aggregation.", bold_prefix="Fragmented Information: ")
    add_bullet_p(doc, "Manual evaluation of high-volume retail loan applications incurs significant latency (often requiring days or weeks for preliminary screening), introducing operational overhead and human assessment fatigue.", bold_prefix="Assessment Latency: ")
    add_bullet_p(doc, "Traditional linear statistical scorecards often compress non-linear borrower characteristics into rigid rules, while black-box machine learning models fail to provide explainable attributions, leaving loan officers unable to explain why an applicant was classified as high risk.", bold_prefix="Interpretability Deficit: ")
    add_body_p(doc, "Therefore, the central problem addressed by this project is the design, algorithmic implementation, and architectural integration of an end-to-end, web-based AI decision support prototype that consolidates multi-dimensional borrower attributes, applies an empirically validated Random Forest classification ensemble to predict borrower risk levels with calibrated class probabilities, and delivers transparent, actionable explainability and simulation tools through an intuitive dashboard.")

    add_styled_heading2(doc, "1.3 Motivation and Need")
    add_body_p(doc, "The primary technical motivation for BankRisk AI originates from the pedagogical necessity of bridging the divide between isolated data science experiments and production-ready enterprise software engineering. While machine learning research often confines models to Jupyter notebooks, real-world banking applications demand secure user authentication, role-based access controls, robust Pydantic API validation schemas, relational transaction persistence, low-latency asynchronous API servers, and responsive presentation dashboards.")
    add_body_p(doc, "A secondary motivation is the imperative for Responsible AI in financial services. A predictive model that merely outputs a numerical risk probability without contextual explanation is unacceptable in modern banking governance. Financial institutions require transparent feature attribution (identifying which financial factors drove a high-risk prediction), what-if sensitivity testing (evaluating how altered loan amounts or income levels shift risk profiles), and counterfactual recommendations (identifying actionable borrower improvements). BankRisk AI explicitly embeds these decision-support capabilities.")

    add_styled_heading2(doc, "1.4 Aim and Objectives")
    add_body_p(doc, "To design, engineer, and empirically evaluate a complete web-based AI Credit Risk Intelligence and Decision Support System (BankRisk AI) that leverages distributed data engineering, machine learning classification, high-performance REST APIs, and an interactive React dashboard.", bold_prefix="Project Aim: ")
    add_body_p(doc, "Specific Technical Objectives:")
    add_bullet_p(doc, "Design and execute an Apache Spark (PySpark) big-data engineering pipeline for automated raw data ingestion, null filtering, deduplication, and financial ratio derivation (Debt-to-Income and Loan-to-Income).")
    add_bullet_p(doc, "Train, optimize, and cross-validate a Scikit-learn Random Forest classification model with class-weight balancing to classify borrower profiles into LOW, MEDIUM, and HIGH credit-risk categories.")
    add_bullet_p(doc, "Engineer a high-throughput, asynchronous RESTful API backend using Python FastAPI, incorporating strict Pydantic v2 request validation schemas and sub-50ms inference latency.")
    add_bullet_p(doc, "Implement enterprise-grade JWT (JSON Web Token) authentication, BCrypt password hashing, refresh token rotation, and Role-Based Access Control (RBAC) across protected routes.")
    add_bullet_p(doc, "Architect a relational data persistence layer using SQLite and SQLAlchemy ORM to manage user profiles, active authentication sessions, and customer borrower registries.")
    add_bullet_p(doc, "Develop an interactive, modern user interface using React 18, Vite, and Axios, incorporating dynamic visual dashboards, risk probability gauges, financial health analysis cards, and simulation sliders.")
    add_bullet_p(doc, "Integrate advanced analytical decision-support modules: Explainable AI feature attribution, What-if scenario simulation, Counterfactual suggestions, Portfolio-level aggregation, Fraud-risk screening signals, and Model performance monitoring.")
    add_bullet_p(doc, "Conduct rigorous software engineering verification, unit testing, API contract validation, and empirical machine learning evaluation on held-out test datasets.")

    add_styled_heading2(doc, "1.5 Scope of the Project")
    add_body_p(doc, "The scope of BankRisk AI encompasses an academic software engineering prototype developed for institutional demonstration and evaluation. It encompasses automated big-data preprocessing, model training and serialization, REST API service engineering, relational database management, and responsive frontend dashboard development. The prototype operates on a structured credit risk dataset of 1,000 borrower records and models nine core demographic, financial, and credit-history features.")
    add_body_p(doc, "Explicit Boundaries: The prototype does not connect directly to live core banking platforms (such as Finacle or BaNCS), live national credit reporting bureaus (such as CIBIL, Equifax, or Experian), or automated payment settlement gateways. It does not issue binding legal credit decisions or autonomous loan sanctions. The system functions strictly as a decision-support and exploratory intelligence tool under human-in-the-loop oversight.")

    add_styled_heading2(doc, "1.6 Intended Users")
    add_bullet_p(doc, "Academic evaluators, professors, and examiners assessing the integration of data engineering, machine learning pipelines, and modern full-stack web software architecture.", bold_prefix="Academic Evaluators and Faculty: ")
    add_bullet_p(doc, "Junior and senior underwriters utilizing an automated preliminary screening dashboard to inspect applicant risk categories, probability distributions, and debt ratios.", bold_prefix="Credit Risk Analysts and Underwriters: ")
    add_bullet_p(doc, "Software engineers and machine learning practitioners studying the end-to-end operationalization (MLOps) of Scikit-learn models inside asynchronous FastAPI web services.", bold_prefix="System Developers and AI Engineers: ")

    # ==========================================
    # CHAPTER 2: LITERATURE REVIEW
    # ==========================================
    add_styled_heading1(doc, "2. LITERATURE REVIEW AND RESEARCH CONTEXT")
    add_body_p(doc, "Credit risk assessment has formed a foundational subject of quantitative financial research for over six decades. The evolution of credit evaluation methodologies reflects progressive transitions from subjective expert judgment to parametric statistical modeling, non-parametric machine learning, and contemporary Explainable Artificial Intelligence (XAI).")

    add_styled_heading2(doc, "2.1 Traditional Credit Assessment")
    add_body_p(doc, "In the mid-20th century, credit assessment was predominantly grounded in the classical '5 Cs of Credit': Character (reputation and history), Capacity (cash flow and debt-servicing ability), Capital (net worth), Collateral (asset pledging), and Conditions (economic environment). In 1968, Edward Altman pioneered the Z-Score multivariate discriminant analysis model to predict corporate bankruptcy. In consumer retail finance, statistical scorecard development transitioned to Logistic Regression (LR) during the 1980s and 1990s.")
    add_body_p(doc, "Logistic regression models estimate the log-odds of a binary default outcome as a linear combination of predictor features. The primary advantage of logistic regression lies in its intrinsic transparency: model coefficients represent directional feature weights, and odds ratios provide direct interpretability. However, logistic regression enforces strong parametric assumptions: linearity in the logit, absence of severe multicollinearity, and inability to naturally capture high-order feature interactions without manual, domain-intensive feature engineering.")

    add_styled_heading2(doc, "2.2 Machine Learning in Credit Scoring")
    add_body_p(doc, "Over the past decade, financial institutions have increasingly evaluated non-parametric machine learning algorithms for credit scoring, including Support Vector Machines (SVM), Multi-Layer Perceptrons (MLP), Random Forests (RF), and Gradient Boosted Decision Trees (GBDT, XGBoost, LightGBM). Empirical surveys in financial computing demonstrate that ensemble tree algorithms consistently outperform classical linear scorecards on tabular credit data, typically achieving 5% to 15% improvements in Area Under the ROC Curve (ROC-AUC) and Kolmogorov-Smirnov (KS) statistics.")
    add_body_p(doc, "A comprehensive 2025 systematic literature review by Ayari, Guetari, and Kraïem in Artificial Intelligence Review confirms that ensemble decision tree algorithms dominate modern credit scoring research due to their resilience to non-normal distributions, resistance to feature scale discrepancies, and capability to model complex interactions among financial obligations.")

    add_styled_heading2(doc, "2.3 Random Forest for Classification")
    add_body_p(doc, "Random Forest, introduced by Leo Breiman in 2001, is an ensemble learning method constructed from multiple unpruned decision trees trained via bootstrap aggregation (bagging) and random feature subspace selection. For a training dataset D with N observations and M features, each individual tree is grown on a bootstrap sample D_b drawn with replacement from D. At each node split, a random subset of m features (typically m = sqrt(M)) is evaluated to determine the optimal split criterion (Gini impurity or Entropy).")
    add_body_p(doc, "In classification, the ensemble aggregates individual tree predictions via majority voting or averaged probability distributions:")
    add_body_p(doc, "P(y = c | x) = (1 / B) * SUM_{b=1}^{B} P_b(y = c | x)", bold_prefix="Ensemble Probability Formulation: ")
    add_body_p(doc, "where B represents the total number of decision trees in the ensemble (in BankRisk AI, B = 200). Random Forests offer three distinct advantages for credit risk analysis: (1) low variance compared to individual decision trees, avoiding catastrophic overfitting; (2) inherent robustness to tabular outliers and missing values; and (3) built-in calculation of Mean Decrease in Impurity (MDI) feature importances.")

    add_styled_heading2(doc, "2.4 Explainability, Fairness and Governance")
    add_body_p(doc, "Despite predictive excellence, complex machine learning ensembles introduce significant regulatory hurdles under global banking compliance frameworks. The European Union's General Data Protection Regulation (GDPR, Article 22) mandates a 'right to explanation' for automated individual decision-making. In the United States, the Equal Credit Opportunity Act (ECOA) and Fair Credit Reporting Act (FCRA) require financial institutions to issue Adverse Action Notices stating the specific primary reasons for credit denial.")
    add_body_p(doc, "Recent research by Bussmann et al. (2021) and Bahlool et al. (2026) emphasizes that credit risk systems must combine predictive modeling with Explainable AI (XAI) frameworks (such as SHAP values based on cooperative game theory and counterfactual optimization). Furthermore, algorithmic fairness audits must verify that models do not inadvertently replicate historical biases against protected applicant classes.")

    add_styled_heading2(doc, "2.5 Research Gap")
    add_body_p(doc, "Extensive academic literature investigates credit scoring algorithms in isolation within offline research environments. However, a significant research-to-engineering gap exists: few studies provide a complete, integrated software engineering framework that unifies distributed big-data preprocessing (Apache Spark), an asynchronous model-serving microservice (FastAPI), secure relational access control (SQLAlchemy and JWT), and an interactive, user-facing analytical dashboard (React). BankRisk AI directly addresses this engineering gap by realizing a complete, verifiable Decision Support prototype.")

    # ==========================================
    # CHAPTER 3: EXISTING SYSTEM AND PROPOSED SOLUTION
    # ==========================================
    add_styled_heading1(doc, "3. EXISTING SYSTEM AND PROPOSED SOLUTION")
    
    add_styled_heading2(doc, "3.1 Existing System Workflow")
    add_body_p(doc, "In conventional retail lending workflows, the loan origination journey follows a largely linear, paper- or form-intensive pipeline:")
    add_bullet_p(doc, "Applicants complete physical or web application forms, submitting income statements, tax returns, bank passbooks, and identity proofs.")
    add_bullet_p(doc, "Loan processing officers verify physical documentation, check external credit bureau records, and enter summary numbers into internal spreadsheets or core banking terminals.")
    add_bullet_p(doc, "Underwriters apply static policy cutoff rules (e.g., rejecting applicants with credit scores below 650 or debt-to-income exceeding 50%).")
    add_bullet_p(doc, "Applications falling into borderline or ambiguous categories undergo lengthy manual credit committee reviews.")
    add_bullet_p(doc, "Formal approval or rejection notices are manually drafted and dispatched.")

    add_styled_heading2(doc, "3.2 Limitations of Existing Approach")
    add_bullet_p(doc, "Multi-day or multi-week turnaround times introduce severe customer drop-off in competitive digital lending environments.", bold_prefix="High Latency: ")
    add_bullet_p(doc, "Discretionary manual review introduces cognitive bias, inconsistency across underwriting staff, and human computational error.", bold_prefix="Human Inconsistency: ")
    add_bullet_p(doc, "Static cutoffs discard creditworthy borrowers who possess strong compensating factors (such as substantial income offsetting lower employment tenure).", bold_prefix="Rigid Policy Rules: ")
    add_bullet_p(doc, "Spreadsheets and siloed databases fail to provide real-time portfolio risk aggregation or sensitivity simulation.", bold_prefix="Lack of Real-time Simulation: ")

    add_styled_heading2(doc, "3.3 Proposed System Architecture (BankRisk AI)")
    add_body_p(doc, "BankRisk AI resolves these structural deficiencies by establishing a modular, decoupled, and intelligent Decision Support platform. The system ingests raw customer data through an Apache Spark data pipeline, validates input schemas via Pydantic, executes sub-50ms inference against an optimized Random Forest ensemble, persists records in a relational database, and exposes rich analytical capabilities through a React 18 single-page application.")

    add_styled_heading2(doc, "3.4 Problem–Solution Mapping")
    ps_headers = ["Identified Problem Area", "Existing Banking Approach", "BankRisk AI Solution", "Engineered Benefit"]
    ps_data = [
        ["Scattered Borrower Data", "Manual spreadsheets & paper dossiers", "Unified relational customer registry in SQLite/PostgreSQL", "Consolidated, single-pane applicant profile view"],
        ["Subjective Manual Screening", "Discretionary underwriter estimation", "FastAPI endpoint executing 200-tree Random Forest", "Standardized, repeatable sub-50ms preliminary risk scoring"],
        ["Opaque Decisioning", "Unexplained cutoff rejections", "XAI feature importance & calibrated probability breakdown", "Transparent attribution aligned with governance guidelines"],
        ["Absence of Scenario Testing", "Static recalculations in spreadsheets", "Interactive What-if simulation engine with dynamic UI sliders", "Immediate visual feedback on loan terms and income shifts"],
        ["No Applicant Guidance", "Binary rejection without recourse", "Algorithmic counterfactual recommendation suggestions", "Actionable advice on debt reduction and credit improvement"],
        ["Siloed Portfolio Visibility", "Batch monthly database dumps", "Real-time portfolio aggregation and category breakdown", "Instant visibility into institutional credit exposure"],
        ["Model Degradation Blindness", "Unmonitored offline models", "Model monitoring module tracking drift and performance", "Ongoing observability of model reliability and distribution"]
    ]
    add_styled_table(doc, ps_headers, ps_data, col_widths=[Inches(1.2), Inches(1.6), Inches(1.8), Inches(1.6)], center_first_col=False)

    add_styled_heading2(doc, "3.5 Advantages of Proposed System")
    add_bullet_p(doc, "Complete integration of PySpark distributed preprocessing, FastAPI REST microservices, Scikit-learn ML inference, and modern React 18 dashboard architecture.", bold_prefix="End-to-End Synergy: ")
    add_bullet_p(doc, "Independent decoupled tiers for presentation, API routing, business domain logic, database ORM, and model inference.", bold_prefix="Modular Decoupling: ")
    add_bullet_p(doc, "Bcrypt password encryption, JWT authentication, refresh token rotation, and role-based route guards protect administrative functions.", bold_prefix="Enterprise Security: ")
    add_bullet_p(doc, "Transparently labels outputs as decision-support estimations and clearly delineates implemented features from proposed roadmaps.", bold_prefix="Academic Integrity: ")

    add_styled_heading2(doc, "3.6 Use Cases and Application Scenarios")
    add_body_p(doc, "Scenario 1 – Preliminary Loan Screening: An authenticated credit analyst enters applicant demographics, income, loan amount, and existing debt into the React Credit Risk portal. Within 50 milliseconds, the backend validates inputs, derives financial ratios, executes model inference, and renders the risk category (LOW, MEDIUM, or HIGH) alongside class probabilities.")
    add_body_p(doc, "Scenario 2 – What-if Sensitivity Analysis: A loan officer evaluates a borderline applicant. By manipulating interactive UI sliders for loan tenure or loan amount in the What-if module, the analyst observes in real time how altering loan exposure shifts the applicant's default probability.")
    add_body_p(doc, "Scenario 3 – Counterfactual Advisory: For an applicant classified as HIGH risk, the system evaluates model boundaries and suggests actionable financial targets (e.g., 'Reducing existing debt by ₹35,000 lowers risk classification to MEDIUM').")
    add_body_p(doc, "Scenario 4 – Portfolio Risk Aggregation: Credit department leadership accesses the Portfolio Analytics dashboard to inspect aggregate risk distribution across stored customer registries, reviewing high-risk concentrations and debt exposure metrics.")
    add_body_p(doc, "Scenario 5 – Administrative Management: An authenticated administrator accesses the Admin Panel to review registered system users, audit active refresh sessions, and oversee customer records.")

    add_styled_heading2(doc, "3.7 Project Boundaries and Disclosures")
    add_body_p(doc, "BankRisk AI is explicitly designed and evaluated as an academic prototype. The system operates on an illustrative dataset of 1,000 records. Machine learning predictions represent statistical approximations and must never be interpreted as legally certified credit ratings or autonomous lending decisions. The fraud-risk indicators represent screening heuristics, not conclusive fraud verdicts.")

    add_styled_heading2(doc, "3.8 Assumptions and Constraints")
    add_bullet_p(doc, "User input values conform to valid numerical boundaries and currency denominations.", bold_prefix="Input Integrity: ")
    add_bullet_p(doc, "The serialized model file (credit_risk_model.pkl) and Python virtual environment dependencies are accessible at runtime.", bold_prefix="Runtime Dependencies: ")
    add_bullet_p(doc, "The prototype operates within a controlled local workstation environment; public cloud deployment requires managed relational databases and environment secret injection.", bold_prefix="Deployment Environment: ")

    # ==========================================
    # CHAPTER 4: SYSTEM REQUIREMENTS AND FEASIBILITY
    # ==========================================
    add_styled_heading1(doc, "4. SYSTEM REQUIREMENTS AND FEASIBILITY STUDY")
    
    add_styled_heading2(doc, "4.1 Functional Requirements (FR-01 to FR-12)")
    fr_headers = ["Req ID", "Functional Requirement Description", "Verification Method"]
    fr_data = [
        ["FR-01", "The system shall provide secure user registration and login endpoints utilizing BCrypt password hashing and JWT issuance.", "API automated tests & manual auth inspection"],
        ["FR-02", "The system shall enforce JWT authentication headers on protected API routes and frontend dashboard views.", "Accessing protected routes without valid token returns 401"],
        ["FR-03", "The system shall permit authorized users to perform CRUD operations on customer borrower records via SQLAlchemy ORM.", "Customer endpoint testing and database verification"],
        ["FR-04", "The system shall accept multi-attribute borrower inputs (age, income, credit score, loan amount, debt, employment, defaults).", "Pydantic schema validation tests"],
        ["FR-05", "The system shall strictly validate data types, non-negative constraints, and non-zero income rules prior to inference.", "Negative/zero input testing yielding HTTP 422 errors"],
        ["FR-06", "The system shall dynamically derive debt-to-income and loan-to-income ratios and invoke the trained Random Forest model.", "Model predict and predict_proba execution verification"],
        ["FR-07", "The system shall return predicted risk classification (LOW, MEDIUM, HIGH) and rounded percentage probability distributions.", "JSON payload contract verification"],
        ["FR-08", "The frontend dashboard shall render prediction outputs through risk badges, progress meters, and dynamic visual indicators.", "Browser UI inspection and rendering checks"],
        ["FR-09", "The system shall provide financial health analysis summarizing debt burden, savings capacity, and overall financial stability.", "Financial health endpoint validation"],
        ["FR-10", "The system shall provide What-if simulation and Counterfactual recommendation modules to evaluate hypothetical input changes.", "Simulation slider testing and counterfactual API verification"],
        ["FR-11", "The system shall provide portfolio-level aggregation analytics and rule-based fraud screening signals.", "Portfolio endpoint aggregation testing"],
        ["FR-12", "The system shall provide basic model monitoring metrics including feature tracking and status indicators.", "Monitoring dashboard inspection"]
    ]
    add_styled_table(doc, fr_headers, fr_data, col_widths=[Inches(1.0), Inches(4.3), Inches(1.5)], center_first_col=True)

    add_styled_heading2(doc, "4.2 Non-Functional Requirements")
    add_bullet_p(doc, "Sub-50ms API response time for model inference requests under local execution.", bold_prefix="Latency & Performance: ")
    add_bullet_p(doc, "Intuitive single-page navigation, responsive layout across desktop and laptop screens, and accessible contrast ratios.", bold_prefix="Usability: ")
    add_bullet_p(doc, "Controlled JSON error responses for invalid inputs (HTTP 422), unauthenticated requests (HTTP 401), and forbidden actions (HTTP 403).", bold_prefix="Reliability & Error Handling: ")
    add_bullet_p(doc, "No plain-text password storage; secure token hashing; strict CORS middleware policies.", bold_prefix="Security: ")
    add_bullet_p(doc, "Clean separation of presentation, routing, data persistence, and machine learning inference tiers.", bold_prefix="Maintainability: ")

    add_styled_heading2(doc, "4.3 Hardware Requirements")
    hw_headers = ["Hardware Component", "Minimum Academic Specification", "Recommended Production Specification"]
    hw_data = [
        ["Processor (CPU)", "Intel Core i3 / AMD Ryzen 3 (Dual-Core, 2.0 GHz)", "Intel Core i5/i7 / AMD Ryzen 5/7 (Quad-Core+, 2.5 GHz+)"],
        ["System Memory (RAM)", "4 GB DDR4", "8 GB – 16 GB DDR4/DDR5 (for Apache Spark operations)"],
        ["Storage Space", "2 GB free disk space (HDD or SSD)", "10 GB+ NVMe SSD (for big-data parquet files and logs)"],
        ["Display Resolution", "1366 × 768 pixels", "1920 × 1080 Full HD (optimal for multi-panel dashboards)"],
        ["Network Interface", "Standard local loopback network", "Broadband internet connection (for package dependencies)"]
    ]
    add_styled_table(doc, hw_headers, hw_data, col_widths=[Inches(1.8), Inches(2.5), Inches(2.5)], center_first_col=False)

    add_styled_heading2(doc, "4.4 Software Requirements")
    sw_headers = ["Software Layer", "Technology / Framework", "Version", "Role in System Architecture"]
    sw_data = [
        ["Operating System", "Microsoft Windows / Linux / macOS", "Windows 10/11 x64", "Host runtime environment"],
        ["Programming Language", "Python", "3.10 – 3.12", "Backend services, ML inference & PySpark pipelines"],
        ["Web Framework", "FastAPI / Uvicorn", "FastAPI 0.100+", "High-performance asynchronous REST API backend"],
        ["Machine Learning", "Scikit-learn, NumPy, pandas", "Scikit-learn 1.3+", "Random Forest classification & data manipulation"],
        ["Data Engineering", "Apache Spark (PySpark)", "PySpark 3.4+", "Distributed data quality checking & feature derivation"],
        ["Database Layer", "SQLite / SQLAlchemy ORM", "SQLite 3.x / SQLAlchemy 2.0", "Relational persistence for users, tokens, and customers"],
        ["Frontend UI", "React 18, Vite, Axios", "React 18.2 / Vite 4+", "Component-based responsive dashboard presentation layer"],
        ["Version Control", "Git & GitHub", "Git 2.40+", "Source code versioning and collaborative repository"]
    ]
    add_styled_table(doc, sw_headers, sw_data, col_widths=[Inches(1.5), Inches(1.8), Inches(1.2), Inches(2.3)], center_first_col=False)

    add_styled_heading2(doc, "4.5 Feasibility Study")
    add_body_p(doc, "Technical Feasibility: The selected open-source software stack is mature, highly documented, and widely adopted in commercial financial engineering. Python provides superior ML libraries; FastAPI provides automatic OpenAPI documentation and high async performance; React provides component reusability. The project is fully viable on standard computer hardware.")
    add_body_p(doc, "Economic Feasibility: Because all core frameworks (Python, FastAPI, Scikit-learn, PySpark, SQLite, React, Vite) are distributed under permissive open-source licenses (MIT, Apache 2.0, BSD), software licensing costs are zero. Development requires only standard personal computing infrastructure.")
    add_body_p(doc, "Operational Feasibility: The user interface is engineered for non-technical credit officers, presenting intuitive form controls, clear color-coded risk badges, and graphical probability distributions, minimizing the training required to operate the system.")
    add_body_p(doc, "Schedule Feasibility: The project scope is structured into six sequential two-week iterations, permitting systematic milestone completion across design, data engineering, model training, API engineering, UI integration, and documentation.")
    add_body_p(doc, "Legal, Ethical and Data Feasibility: The prototype utilizes anonymized academic data, ensuring full compliance with privacy preservation principles. No proprietary consumer financial records are ingested.")

    add_styled_heading2(doc, "4.6 Project Risk Analysis")
    risk_headers = ["Identified Risk", "Severity", "Likelihood", "Mitigation Strategy Implemented"]
    risk_data = [
        ["Class Imbalance in Training Data", "High", "High", "Implemented class_weight='balanced' in Random Forest, penalizing majority class errors"],
        ["Data Leakage across Splits", "High", "Medium", "Fit all scaling and preprocessing strictly on training folds before evaluating test subsets"],
        ["Missing / Corrupted Model File", "Critical", "Low", "Implemented startup filesystem verification with graceful error raising if file is absent"],
        ["Malformed / Malicious API Payloads", "High", "Medium", "Strict Pydantic v2 type casting, positive boundary checks, and automatic 422 rejection"],
        ["Session Hijacking / Token Theft", "High", "Medium", "Short-lived JWT access tokens coupled with hashed database refresh token rotation"],
        ["Misinterpretation as Final Sanction", "Critical", "Medium", "Prominent user interface disclaimer stating system is an academic decision-support tool"]
    ]
    add_styled_table(doc, risk_headers, risk_data, col_widths=[Inches(1.8), Inches(0.9), Inches(0.9), Inches(3.2)], center_first_col=False)

    # ==========================================
    # CHAPTER 5: SYSTEM DESIGN AND METHODOLOGY
    # ==========================================
    add_styled_heading1(doc, "5. SYSTEM DESIGN AND METHODOLOGY")

    add_styled_heading2(doc, "5.1 Layered System Architecture")
    add_body_p(doc, "BankRisk AI is organized into a four-tier decoupled architecture: Presentation Layer, API Routing Layer, Domain Logic & Persistence Layer, and Machine Learning Inference Layer.")
    arch_headers = ["Architectural Layer", "Primary Technologies", "Core Responsibilities"]
    arch_data = [
        ["Presentation Layer", "React 18, Vite, React Router DOM, Axios", "Renders responsive dashboard UI, handles JWT session state, executes API calls, and visualizes analytical outputs."],
        ["Application / API Layer", "FastAPI, Uvicorn, Pydantic v2, Python 3", "Exposes REST endpoints, validates incoming JSON schemas, enforces JWT authentication, and dispatches requests."],
        ["Domain & Persistence Layer", "SQLAlchemy ORM, SQLite Database Engine", "Manages transactional data persistence for User accounts, RefreshTokens, and Customer borrower registries."],
        ["Machine Learning Layer", "Scikit-learn, joblib, NumPy, pandas", "Deserializes trained Random Forest model (credit_risk_model.pkl), executes vector inference, and computes class probabilities."]
    ]
    add_styled_table(doc, arch_headers, arch_data, col_widths=[Inches(1.8), Inches(2.2), Inches(2.8)], center_first_col=False)

    add_styled_heading2(doc, "5.2 End-to-End Data Flow Overview")
    add_body_p(doc, "The operational prediction lifecycle traverses the following sequence: The user inputs borrower details in the React interface; Axios dispatches a POST request with a Bearer JWT token to `/predict-risk`; FastAPI's Pydantic parser validates data types and ranges; the handler computes dynamic financial ratios; the feature vector is submitted to the pre-loaded Random Forest model; the model executes `predict()` and `predict_proba()`; the API packages the predicted class and rounded probabilities into a JSON response; and React displays the risk classification badge and visual probability charts.")

    add_styled_heading2(doc, "5.3 Dataset Collection and Understanding")
    add_body_p(doc, "The project utilizes a structured banking credit risk dataset comprising 1,000 borrower observations across nine independent variables and one multi-class categorical target (`risk_level`). Features capture three critical borrower dimensions: Demographic (age), Financial (annual income, requested loan amount, existing debt, employment years), and Credit Behavior (credit score, previous default history). Derived financial features include Debt-to-Income (DTI = existing_debt / income) and Loan-to-Income (LTI = loan_amount / income).")

    add_styled_heading2(doc, "5.4 Apache Spark Big-Data Preprocessing Pipeline")
    add_body_p(doc, "To demonstrate enterprise data engineering capabilities, BankRisk AI incorporates an Apache Spark (PySpark) pipeline (`Backend/Data_Engineering/`):")
    add_bullet_p(doc, "Initializes a local distributed PySpark SparkSession configured with 2 GB driver memory.", bold_prefix="SparkSession Builder: ")
    add_bullet_p(doc, "Reads raw CSV datasets into distributed Spark DataFrames, automatically inferring schema types.", bold_prefix="Ingestion Module: ")
    add_bullet_p(doc, "Executes automated null-value detection, eliminates duplicate records (`dropDuplicates()`), and filters out records with negative or invalid values.", bold_prefix="Data Cleaning & Quality: ")
    add_bullet_p(doc, "Utilizes Spark SQL functions to derive debt_to_income, loan_to_income, total_financial_obligation, credit_score_category (EXCELLENT, GOOD, FAIR, POOR), and employment_stability.", bold_prefix="Feature Engineering: ")
    add_bullet_p(doc, "Exports cleaned and engineered records simultaneously to Apache Parquet format (for big-data storage) and CSV format (for Scikit-learn consumption).", bold_prefix="Dual Export: ")

    add_styled_heading2(doc, "5.5 Machine Learning Model Development")
    add_body_p(doc, "The core classification engine uses Scikit-learn's `RandomForestClassifier`. The dataset of 1,000 records was partitioned into an 80% training set (800 records) and a 20% held-out test set (200 records) using stratified sampling (`stratify=y`, `random_state=42`) to preserve class proportions across splits. The model incorporates 200 estimators (`n_estimators=200`), Gini impurity splitting criterion, and balanced class weighting (`class_weight='balanced'`). The trained estimator is serialized to `models/credit_risk_model.pkl` using joblib.")

    add_styled_heading2(doc, "5.6 Empirical Model Evaluation and Verified Metrics")
    add_body_p(doc, "The model was thoroughly evaluated on the held-out 200-record test partition. Model performance was benchmarked across three architectural configurations: Unweighted Original, Balanced Ensemble, and Hyperparameter-Tuned Ensemble.")
    
    # Model comparison table from actual reports
    comp_headers = ["Model Architecture", "Accuracy (%)", "Macro Precision", "Macro Recall", "Macro F1-Score", "Deployment Status"]
    comp_data = [
        ["Original Model (Unweighted RF)", "98.00%", "0.991", "0.967", "0.978", "Rejected (Severe majority-class bias)"],
        ["Balanced Model (RF, class_weight='balanced')", "89.50%", "0.860", "0.835", "0.838", "Accepted & Deployed in Backend"],
        ["Tuned Model (GridSearch RF)", "88.00%", "0.812", "0.816", "0.810", "Benchmark Comparison Model"]
    ]
    add_styled_table(doc, comp_headers, comp_data, col_widths=[Inches(2.2), Inches(1.0), Inches(1.0), Inches(1.0), Inches(1.0), Inches(1.6)], center_first_col=False)

    add_body_p(doc, "Detailed Class-Wise Evaluation of Deployed Balanced Model (200 Test Records):")
    cls_headers = ["Risk Class", "Precision", "Recall", "F1-Score", "Support (Test Records)"]
    cls_data = [
        ["HIGH Risk", "0.9706 (97.06%)", "0.9231 (92.31%)", "0.9462 (94.62%)", "143 records"],
        ["MEDIUM Risk", "0.6863 (68.63%)", "0.8750 (87.50%)", "0.7692 (76.92%)", "40 records"],
        ["LOW Risk", "0.9231 (92.31%)", "0.7059 (70.59%)", "0.8000 (80.00%)", "17 records"],
        ["Accuracy", "0.8950 (89.50%)", "0.8950 (89.50%)", "0.8950 (89.50%)", "200 records"],
        ["Macro Average", "0.8600 (86.00%)", "0.8347 (83.47%)", "0.8385 (83.85%)", "200 records"],
        ["Weighted Average", "0.9097 (90.97%)", "0.8950 (89.50%)", "0.8984 (89.84%)", "200 records"]
    ]
    add_styled_table(doc, cls_headers, cls_data, col_widths=[Inches(1.8), Inches(1.3), Inches(1.3), Inches(1.3), Inches(1.3)], center_first_col=True)

    add_body_p(doc, "Cross-Validation and Discrimination Metrics:")
    add_bullet_p(doc, "Evaluates model generalizability across 5 folds, yielding 87.39% mean F1 with a narrow standard deviation of 3.02%, confirming low model variance.", bold_prefix="Stratified 5-Fold Cross-Validation Mean F1: ")
    add_bullet_p(doc, "Demonstrates exceptional multi-class ranking discrimination across varying threshold cutoffs.", bold_prefix="Macro ROC-AUC (One-vs-Rest): 0.9739 (97.39%): ")

    add_body_p(doc, "Empirical Feature Importance Ranking (Mean Decrease in Impurity):")
    fi_headers = ["Rank", "Borrower Feature", "Feature Importance Score", "Relative Contribution (%)"]
    fi_data = [
        ["1", "credit_score", "0.3753", "37.53% (Dominant credit predictor)"],
        ["2", "debt_to_income (DTI)", "0.1423", "14.23% (Key leverage ratio)"],
        ["3", "loan_to_income (LTI)", "0.1171", "11.71% (Debt burden indicator)"],
        ["4", "income", "0.0870", "8.70% (Cash flow capacity)"],
        ["5", "total_financial_obligation", "0.0766", "7.66% (Aggregate debt volume)"],
        ["6", "existing_debt", "0.0642", "6.42% (Current liability exposure)"],
        ["7", "loan_amount", "0.0502", "5.02% (Requested principal size)"],
        ["8", "employment_years", "0.0458", "4.58% (Income stability factor)"],
        ["9", "age", "0.0312", "3.12% (Demographic variable)"],
        ["10", "previous_default", "0.0102", "1.02% (Historical delinquency)"]
    ]
    add_styled_table(doc, fi_headers, fi_data, col_widths=[Inches(0.8), Inches(2.2), Inches(1.8), Inches(2.2)], center_first_col=True)

    add_styled_heading2(doc, "5.7 Class Imbalance Mitigation and Data Leakage Prevention")
    add_body_p(doc, "Retail credit datasets typically exhibit severe class imbalance, with high-risk cases heavily outnumbering prime low-risk applicants. If trained without correction, models converge to trivial majority-class classifiers. To resolve this, BankRisk AI incorporates `class_weight='balanced'`, which inversely weights class penalties according to training frequencies:")
    add_body_p(doc, "w_j = n_samples / (n_classes * n_samples_j)", bold_prefix="Balanced Weighting Formula: ")
    add_body_p(doc, "To prevent data leakage, all feature engineering parameters, scaling metrics, and stratified splits were strictly computed inside isolated training partitions before test evaluation.")

    add_styled_heading2(doc, "5.8 Model Limitations and Boundaries")
    add_body_p(doc, "Random Forest feature importances reflect statistical associations within the trained dataset, not causal economic relationships. Furthermore, tree ensemble probability estimates can suffer from probability miscalibration in extreme tails, requiring future Platt scaling or Isotonic regression before deployment in real-money credit underwriting.")

    add_styled_heading2(doc, "5.9 FastAPI Backend REST API Design")
    add_body_p(doc, "The backend is implemented using FastAPI and exposes twelve endpoints across ten distinct modular routers:")
    api_headers = ["Router File", "HTTP Method", "Endpoint Path", "Purpose & Architectural Role"]
    api_data = [
        ["app/ml_api.py", "POST", "/predict-risk", "Primary ML inference: receives CustomerInput, derives ratios, runs RF model, returns risk_level & probabilities."],
        ["app/routes/auth.py", "POST", "/auth/register", "Registers new user, hashes password with BCrypt, saves User record."],
        ["app/routes/auth.py", "POST", "/auth/login", "Authenticates credentials, returns JWT access token and refresh token."],
        ["app/routes/auth.py", "POST", "/auth/refresh", "Validates refresh token hash, rotates session, issues new access token."],
        ["app/routes/auth.py", "POST", "/auth/logout", "Revokes active refresh token in database, invalidating session."],
        ["app/routes/customer.py", "GET / POST", "/customers/", "CRUD customer operations: creates, reads, updates, and deletes borrower records."],
        ["app/routes/financial_health.py", "POST", "/financial-health", "Calculates liquidity, savings-to-income, and debt burden indicators."],
        ["app/routes/explainable_ai.py", "POST", "/explain-risk", "Returns feature importance breakdown and attribution insights for submitted profile."],
        ["app/routes/what_if.py", "POST", "/what-if", "Evaluates hypothetical borrower changes without modifying persistent database records."],
        ["app/routes/counterfactual.py", "POST", "/counterfactual", "Computes minimum feature adjustments required to achieve target risk level."],
        ["app/routes/portfolio_risk.py", "POST", "/api/portfolio-risk", "Aggregates risk distribution across borrower portfolios."],
        ["app/routes/fraud_risk.py", "POST", "/api/fraud-risk", "Screens applicant inputs against rule-based fraud signals."],
        ["app/routes/model_monitoring.py", "POST", "/api/model-monitoring", "Returns model version metadata, feature drift observations, and health metrics."]
    ]
    add_styled_table(doc, api_headers, api_data, col_widths=[Inches(1.8), Inches(1.1), Inches(1.7), Inches(2.6)], center_first_col=False)

    add_styled_heading2(doc, "5.10 Frontend Design")
    add_body_p(doc, "The frontend application is constructed using React 18, Vite, and React Router v6. Application components are categorized into Layouts (`DashboardLayout`), Protected Route Guards (`ProtectedRoute`, `AdminRoute`), Reusable UI Elements (`StatCard`, `RiskBadge`, `LoadingSpinner`, `Toast`), and Dedicated Feature Pages (`CreditRisk`, `FinancialHealth`, `ExplainableAI`, `WhatIfSimulation`, `Counterfactual`, `PortfolioAnalytics`, `FraudRisk`, `ModelMonitoring`, `AdminPanel`). API requests are managed through a centralized Axios client with automatic session token injection and HTTP response interceptors.")

    add_styled_heading2(doc, "5.11 Authentication and Access Control")
    add_body_p(doc, "Security is enforced through a stateless JWT access token architecture paired with stateful database refresh token tracking. Passwords are never stored in plain text; instead, they are hashed using BCrypt with salt rounds. Access tokens carry a short expiration window (e.g., 30 minutes), while refresh tokens are stored as SHA-256 hashes in the SQLite `refresh_tokens` table. Role-Based Access Control (RBAC) verifies user roles (`user` vs. `admin`) both on frontend route transitions and server-side endpoint execution.")

    add_styled_heading2(doc, "5.12 Database Design")
    add_body_p(doc, "The relational schema is implemented in SQLite through SQLAlchemy ORM, comprising three verified tables:")
    add_bullet_p(doc, "Stores user accounts with attributes: id (INTEGER, PK), name (VARCHAR(100)), email (VARCHAR(255), UNIQUE), hashed_password (VARCHAR(255)), role (VARCHAR(20), default 'user'), is_active (BOOLEAN), created_at (DATETIME).", bold_prefix="users Table: ")
    add_bullet_p(doc, "Tracks session refresh tokens: id (INTEGER, PK), user_id (INTEGER, FK to users.id), token_hash (VARCHAR(64), UNIQUE), expires_at (DATETIME), revoked_at (DATETIME, nullable), created_at (DATETIME). Enforces a 1:N relationship with users.", bold_prefix="refresh_tokens Table: ")
    add_bullet_p(doc, "Stores borrower registry profiles: id (INTEGER, PK), name (VARCHAR(100)), age (INTEGER), income (FLOAT), credit_score (INTEGER), loan_amount (FLOAT), existing_debt (FLOAT), employment_years (FLOAT), previous_default (BOOLEAN), risk_level (VARCHAR(20)).", bold_prefix="customers Table: ")
    add_body_p(doc, "Architectural Note: The customers table functions as an independent borrower registry and contains no foreign key to users. Furthermore, no prediction-history table is declared in SQLAlchemy; model inferences are returned dynamically in memory, ensuring sub-50ms latency without database write contention.")

    # ==========================================
    # CHAPTER 6: MODULES AND FUNCTIONAL DESCRIPTION
    # ==========================================
    add_styled_heading1(doc, "6. MODULES AND FUNCTIONAL DESCRIPTION (10 MODULES)")
    add_body_p(doc, "BankRisk AI integrates ten cohesive functional modules, each addressing a specialized dimension of credit intelligence, decision support, or system security:")

    add_styled_heading2(doc, "6.1 Authentication and User Management")
    add_body_p(doc, "Manages secure user registration, credential authentication, JWT access token issuance, refresh token rotation, and user role validation. All privileged administrative operations undergo backend role verification via dependency injection (`auth_dependencies.py`).")

    add_styled_heading2(doc, "6.2 Credit Risk Prediction Engine")
    add_body_p(doc, "The core intelligence engine. Receives validated borrower features, computes dynamic financial ratios (DTI and LTI), and executes the 200-tree Random Forest classifier. Returns the predicted risk tier (LOW, MEDIUM, HIGH) alongside multi-class probability scores.")

    add_styled_heading2(doc, "6.3 Risk Probability Visualization")
    add_body_p(doc, "Transforms raw model probability arrays into intuitive visual components, including color-coded probability distribution bars, confidence gauges, and risk severity badges, enabling rapid cognitive comprehension by underwriters.")

    add_styled_heading2(doc, "6.4 Financial Health Analysis")
    add_body_p(doc, "Evaluates applicant liquidity, debt burden, and savings capacity. Computes debt-to-income and loan-to-income ratios against prudent banking benchmarks, providing credit officers with contextual financial health ratings.")

    add_styled_heading2(doc, "6.5 Explainable AI (XAI) Module")
    add_body_p(doc, "De-mystifies black-box ensemble predictions by exposing global and local feature importance scores. Highlights the top positive and negative financial factors that drove an applicant's specific risk classification.")

    add_styled_heading2(doc, "6.6 What-if Scenario Simulation")
    add_body_p(doc, "Enables credit analysts to explore hypothetical loan restructuring scenarios in real time. Analysts adjust income levels, loan amounts, or debt values via UI sliders to observe how alterations shift predicted default probabilities.")

    add_styled_heading2(doc, "6.7 Counterfactual Recommendation Suggestions")
    add_body_p(doc, "Applies algorithmic inverse optimization to determine the minimum actionable changes required for an applicant to transition from a higher risk category (e.g., HIGH) to an acceptable risk tier (e.g., MEDIUM or LOW).")

    add_styled_heading2(doc, "6.8 Portfolio Analytics and Risk Distribution")
    add_body_p(doc, "Aggregates credit records across the borrower database, computing portfolio-level metrics including total exposure volume, risk class distribution percentages, and average portfolio credit scores.")

    add_styled_heading2(doc, "6.9 Fraud-Risk Screening Signals")
    add_body_p(doc, "Screens application data against suspicious heuristic signals, such as inconsistent employment tenure relative to age, abnormal debt-to-income extremes, or contradictory credit score patterns.")

    add_styled_heading2(doc, "6.10 Model Monitoring and Performance Tracking")
    add_body_p(doc, "Tracks model operational health, active model artifact versions, training timestamp metadata, and input feature distribution boundaries to detect data drift and maintain model governance.")

    add_styled_heading2(doc, "6.11 Module Interaction Summary Table")
    mod_headers = ["Module Name", "Primary Input Data", "Primary Output Result", "Integration Tier"]
    mod_data = [
        ["Authentication & Users", "Username, Email, Password", "JWT Access & Refresh Tokens, Role", "FastAPI / SQLAlchemy (users, refresh_tokens)"],
        ["Credit Risk Prediction", "7 Borrower Features", "Risk Category (LOW/MED/HIGH) & Probabilities", "FastAPI / Scikit-learn (credit_risk_model.pkl)"],
        ["Probability Visualization", "Model Probability Vector", "Interactive Visual Gauges & Progress Bars", "React 18 / Dashboard UI Components"],
        ["Financial Health", "Income, Debt, Loan Amount", "Debt Burden & Liquidity Health Cards", "FastAPI (`/financial-health`) / React UI"],
        ["Explainable AI", "Feature Row & Model Weights", "Top Feature Attribution Rankings", "FastAPI (`/explain-risk`) / ChartCard UI"],
        ["What-if Simulation", "Modified Slider Inputs", "Real-Time Simulated Risk Shift", "FastAPI (`/what-if`) / React Sliders"],
        ["Counterfactual Suggestions", "Current Profile & Target Class", "Minimum Required Debt/Income Adjustments", "FastAPI (`/counterfactual`) / Suggestion Box"],
        ["Portfolio Analytics", "All Stored Customer Records", "Aggregate Risk Concentration Metrics", "FastAPI (`/api/portfolio-risk`) / React Charts"],
        ["Fraud-Risk Signals", "Applicant Pattern Heuristics", "Screening Flags & Anomaly Warnings", "FastAPI (`/api/fraud-risk`) / Alert Badges"],
        ["Model Monitoring", "System & Data Metadata", "Model Health & Drift Indicators", "FastAPI (`/api/model-monitoring`) / Status Panel"]
    ]
    add_styled_table(doc, mod_headers, mod_data, col_widths=[Inches(1.8), Inches(1.8), Inches(2.0), Inches(1.6)], center_first_col=False)

print("Chapters 1 to 6 builder initialized.")
