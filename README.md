<div align="center">

# BankRisk AI

### AI-Powered Banking Credit Risk Intelligence & Decision Support System

*An academic FinTech prototype combining machine learning, a REST backend, a React analytics dashboard, a relational data layer and a PySpark data-preparation workflow.*

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat&logo=scikitlearn&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-E25A1C?style=flat&logo=apachespark&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat&logo=sqlite&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat)
![React](https://img.shields.io/badge/React_18-61DAFB?style=flat&logo=react&logoColor=black)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=flat&logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=flat&logo=tailwindcss&logoColor=white)
![Status](https://img.shields.io/badge/status-academic_prototype-blue?style=flat)

</div>

> **Important:** BankRisk AI is a learning and demonstration project trained on **synthetic data**. It does not connect to any bank or credit bureau and it **does not approve or reject loans**. See [Limitations and Responsible AI](#14-limitations-and-responsible-ai).

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Problem Statement](#2-problem-statement)
3. [Proposed Solution and Implementation Status](#3-proposed-solution-and-implementation-status)
4. [System Architecture](#4-system-architecture)
5. [Machine Learning Workflow](#5-machine-learning-workflow)
6. [Dataset Description](#6-dataset-description)
7. [Features and Modules](#7-features-and-modules)
8. [Challenges and Problems Solved](#8-challenges-and-problems-solved)
9. [Impact and Benefits](#9-impact-and-benefits)
10. [Installation and Setup](#10-installation-and-setup)
11. [API Documentation](#11-api-documentation)
12. [Database Architecture](#12-database-architecture)
13. [Future Scope](#13-future-scope)
14. [Limitations and Responsible AI](#14-limitations-and-responsible-ai)
15. [Development Methodology](#15-development-methodology)
16. [Repository Structure](#16-repository-structure)
17. [Known Issues](#17-known-issues)
18. [Contributors](#18-contributors)

---

## 1. Project Overview

Lending is a core banking activity, and every loan carries the risk that the borrower will not repay it. Before a loan decision is made, an analyst has to weigh several financial indicators together, including:

- Customer income
- Credit score
- Requested loan amount
- Existing debt
- Employment history
- Previous loan defaults

Reviewing these indicators one at a time is slow and hard to keep consistent. They also interact: a high loan amount may be acceptable for a high income and a strong credit history, but not for a short employment record with an earlier default. Machine learning can help by learning combined patterns across many records and returning a risk estimate for each applicant, which an analyst can then examine.

**BankRisk AI** is an AI-powered credit risk intelligence and decision support prototype. A trained Random Forest classifier predicts a risk category (`LOW`, `MEDIUM` or `HIGH`) with class probabilities. Around that prediction the system provides a financial health score, a rule-based risk explanation, what-if simulation, counterfactual suggestions, portfolio-level analytics, fraud-risk indicators and a model-monitoring view, all in a web dashboard.

## 2. Problem Statement

| Problem | Why it matters |
|---|---|
| Manual financial analysis is time-consuming | Analysts must collect and compare many figures for each applicant. |
| Several indicators must be evaluated together | Single-metric checks miss interactions such as high debt combined with a short employment history. |
| Potentially high-risk borrowers are hard to identify consistently | Judgement can vary between reviewers and over time. |
| Predictions need reasons | A bare label is difficult to review, challenge or communicate. |
| Portfolio-level patterns need organised data | Risk concentration only becomes visible when many customers are analysed together. |

**How BankRisk AI addresses them:** it automates feature calculation (DTI and LTI) and prediction; it returns class probabilities rather than only a label; it adds an explanation layer, what-if and counterfactual tools to examine drivers of risk; and it aggregates predictions across customers into portfolio views. These outputs are intended to support an analyst's review, not to replace it.

## 3. Proposed Solution and Implementation Status

Status below is based on the code in this repository.

| Capability | Status | Notes |
|---|---|---|
| ML credit risk prediction | Implemented | Random Forest served through `POST /predict-risk`. |
| Financial data processing | Implemented | PySpark cleaning, validation and feature engineering; pandas/NumPy elsewhere. |
| Financial health analysis | Implemented | Rule-based 0-100 score (not an ML model). |
| Explainable AI | Implemented (rule-based) | Threshold rules over the inputs. It does **not** use SHAP, LIME or the model's internals. |
| What-If Simulation | Implemented | Re-runs the trained model on modified inputs. |
| Counterfactual Suggestions | Implemented | Searches a fixed set of changes to credit score, debt and loan amount. |
| Portfolio Risk Analytics | Implemented | Batch prediction plus aggregation. |
| Fraud-Risk Indicators | Implemented (heuristic) | Additive rule score. It is not a trained fraud model. |
| Model Monitoring | Implemented (basic) | Checks the share of predicted `HIGH` labels against fixed thresholds. It is not statistical drift detection. |
| Authentication and roles | Implemented | JWT access and refresh tokens, hashed passwords, role checks. Enforcement is partial, see [Known Issues](#17-known-issues). |
| Customer management | Partially implemented | Full CRUD API exists. No dedicated customer-management page was found in the frontend. |
| Admin panel | Demo only | The page states that its user records are sample frontend data. |

## 4. System Architecture

```mermaid
flowchart LR
    subgraph OFFLINE["Offline data and model pipeline"]
        direction TB
        GEN["generate_dataset.py<br/>synthetic dataset"]
        CSV[("credit_risk_dataset.csv")]
        SPARK["PySpark pipeline<br/>ingest, clean, validate,<br/>feature engineering"]
        PROC[("banking_risk_data.csv")]
        TRAIN["scikit-learn training<br/>Random Forest"]
        PKL[("models/*.pkl<br/>Joblib")]
        GEN --> CSV --> SPARK --> PROC --> TRAIN --> PKL
    end

    subgraph RUNTIME["Runtime application"]
        direction LR
        UI["React + Vite SPA<br/>React Router, Axios,<br/>Tailwind CSS, Recharts"]
        API["FastAPI on Uvicorn<br/>REST + JSON"]
        ORM["SQLAlchemy ORM"]
        DB[("SQLite<br/>credit_risk.db")]
        UI -- "HTTP / JSON" --> API
        API --> ORM --> DB
    end

    PKL -. "loaded with joblib at API start" .-> API
    CSV -. "import_customers.py" .-> DB
```

**Role of each technology**

| Layer | Technology | Role in this project |
|---|---|---|
| Frontend | React 18, Vite, JavaScript | Single-page dashboard. |
| | React Router | Client-side routing, including protected and admin-only routes. |
| | Axios | HTTP client with a shared error-handling interceptor (`src/services/api.js`). |
| | Tailwind CSS | Styling. |
| | Recharts | Charts for probabilities, distributions and monitoring. |
| Backend | Python, FastAPI | REST API, request validation (Pydantic) and OpenAPI docs. |
| | Uvicorn | ASGI server. |
| Machine learning | scikit-learn | `RandomForestClassifier` training and evaluation. |
| | Joblib | Saves the trained model to `.pkl` and loads it inside the API process. |
| Database | SQLite + SQLAlchemy ORM | Stores customers, users and refresh tokens. |
| Data engineering | Pandas, NumPy | Dataset generation, feature creation, ML scripts, request-time feature construction. |
| | PySpark | Batch data-preparation workflow only (see note below). |

**How components communicate.** The browser calls the FastAPI service through Axios. In development, Vite proxies `/backend-api/*` to `http://127.0.0.1:8000` (see `vite.config.js`), so the frontend does not call the API origin directly. FastAPI loads the trained model once at import time and calls it in-process. Customer and authentication data go through SQLAlchemy to SQLite.

> **PySpark scope.** PySpark is used in an offline ingestion and preparation workflow that reads the dataset, cleans and validates it, engineers features and exports `processed_data/banking_risk_data.csv`. **Spark does not serve live prediction requests.** Predictions come from the Joblib-loaded scikit-learn model inside FastAPI.

## 5. Machine Learning Workflow

```mermaid
flowchart LR
    A["1. Dataset preparation<br/>generate_dataset.py"] --> B["2. Preprocessing<br/>PySpark cleaning and validation"]
    B --> C["3. Feature engineering<br/>DTI, LTI and extra features"]
    C --> D["4. Training<br/>train/test split 80/20, stratified"]
    D --> E["5. Random Forest<br/>classification"]
    E --> F["6. Serialization<br/>joblib.dump"]
    F --> G["7. Model loading<br/>joblib.load in FastAPI"]
    G --> H["8. Prediction<br/>label + probabilities"]
    H --> I["9. Dashboard<br/>React and Recharts"]
```

| Step | What the code does |
|---|---|
| Dataset preparation | `ml/generate_dataset.py` builds 1,000 synthetic records with NumPy (seed 42) and assigns labels from a weighted risk score (see [Dataset Description](#6-dataset-description)). |
| Preprocessing | `Data_Engineering/Cleaning.py` removes duplicates and invalid financial records and keeps only valid risk labels. `Validation.py` applies range and consistency rules and splits valid from invalid rows. |
| Feature engineering | `Data_Engineering/feature_engineering.py` computes DTI, LTI and extra columns. `ml/preprocessing.py` provides the same ratios in pandas. |
| Training | `ml/train.py` reads `processed_data/banking_risk_data.csv`, uses an 80/20 stratified split (`random_state=42`) and trains `RandomForestClassifier(n_estimators=200, class_weight="balanced")`. |
| Serialization | The model is saved with `joblib.dump` into `Backend/models/`. |
| Loading | Each route module that predicts loads `models/credit_risk_model.pkl` with `joblib.load` when it is imported. |
| Prediction | The API builds the nine model features from the request, then calls `predict` and `predict_proba`. Probabilities are returned as percentages. |
| Visualization | The React pages render the results with Recharts. |

**Model input features (9):** `age`, `income`, `credit_score`, `loan_amount`, `existing_debt`, `employment_years`, `previous_default`, `debt_to_income`, `loan_to_income`.

### Random Forest in plain technical terms

- **Decision tree.** A tree asks a sequence of yes/no questions about the features (for example "credit score below 600?") and ends in a class label.
- **Ensemble learning.** A single tree can overfit. A Random Forest trains many trees, each on a random bootstrap sample of the rows and a random subset of features at each split, so the trees make different mistakes.
- **Majority voting.** For classification, each tree votes for a class and the most-voted class is the prediction. scikit-learn's `predict_proba` averages the trees' class probabilities, which is what BankRisk AI shows as the probability bars.
- **Classification.** The target here is categorical (`LOW`, `MEDIUM`, `HIGH`), not a number.
- **Feature importance.** A trained forest reports how much each feature reduced impurity across its trees. `ml/feature_analysis.py` writes this to `Backend/reports/feature_importance.csv` alongside a mutual-information ranking. In both of those saved reports `credit_score` ranks first. Note that this analysis used the processed dataset's numeric columns, including `total_financial_obligation`, which is not one of the deployed model's nine inputs.

### Financial ratios

| Ratio | Formula as implemented | Why it is useful |
|---|---|---|
| **Debt-to-Income (DTI)** | `existing_debt / income` | Shows how heavy existing obligations are relative to earnings. A higher value suggests less capacity to take on more debt. |
| **Loan-to-Income (LTI)** | `loan_amount / income` | Shows how large the requested loan is relative to earnings. A higher value suggests greater repayment strain. |

Ratios normalise absolute amounts, so a model can compare applicants of very different income levels on a common scale. The units of `income`, `loan_amount` and `existing_debt` (currency, annual or monthly) are **not specified in the repository**.

### Recorded evaluation results

The repository contains evaluation outputs in `Backend/reports/`. They are reproduced here for transparency, with important caveats.

| Model file | Accuracy | Macro precision | Macro recall | Macro F1 |
|---|---|---|---|---|
| `credit_risk_model.pkl` (original) | 98.0% | 0.991 | 0.967 | 0.978 |
| `credit_risk_model_spark_processed.pkl` (balanced) | 89.5% | 0.860 | 0.835 | 0.838 |
| `credit_risk_model_tuned.pkl` (grid-searched) | 88.0% | 0.812 | 0.816 | 0.810 |

Source: `reports/model_comparison.csv`, 200-record held-out split. A separate validation run (`reports/model_validation_summary.csv`) recorded 5-fold cross-validated macro F1 of 0.874 (standard deviation 0.030) and macro one-vs-rest ROC-AUC of 0.974. In that run, recall for the `LOW` class was 0.71 on only 17 test examples, and precision for `MEDIUM` was 0.69.

**How to read these numbers**

- The labels are produced by a formula over the same input features (see [Dataset Description](#6-dataset-description)). High scores therefore show that the model can approximate that synthetic rule. They do **not** show how it would perform on real borrowers.
- The model served by the API is `credit_risk_model.pkl`. The script that produced this file is **not in the repository** (the current `ml/train.py` writes the `_spark_processed` model). Its saved parameters are a 200-tree forest with `class_weight=None` and `random_state=42`. Whether its 98% result was measured on rows it had not seen during training **cannot be verified from the repository**.
- The numbers have not been independently validated.

## 6. Dataset Description

The dataset is **synthetic**, generated by `Backend/ml/generate_dataset.py`.

| Property | Value |
|---|---|
| Records | 1,000 |
| Columns | 10 |
| Location | `Backend/data/credit_risk_dataset.csv` |
| Processed version | `Backend/processed_data/banking_risk_data.csv` (1,000 rows, 15 columns after Spark feature engineering) |

| Column | Type | How it is generated |
|---|---|---|
| `age` | int | Random 21-59 |
| `income` | int | Random 20,000-149,999 |
| `credit_score` | int | Random 300-849 |
| `loan_amount` | int | Random 50,000-1,499,999 |
| `existing_debt` | int | Random 0-799,999 |
| `employment_years` | int | Random 0-19 |
| `previous_default` | 0/1 | Random, 20% probability of 1 |
| `debt_to_income` | float | `existing_debt / income` |
| `loan_to_income` | float | `loan_amount / income` |
| `risk_level` | `LOW` / `MEDIUM` / `HIGH` | Derived from a risk score (below) |

**Label generation.** The generator computes
`risk_score = (850 - credit_score) * 0.35 + debt_to_income * 10 + loan_to_income * 5 + previous_default * 25 - employment_years * 1.5`
and bins it: `<= 80` is `LOW`, `<= 140` is `MEDIUM`, otherwise `HIGH`. `ml/target_audit.py` recomputes the labels with this rule as a consistency check.

**Class counts (verified from the CSV):**

| Risk level | Records |
|---|---|
| HIGH | 716 |
| MEDIUM | 201 |
| LOW | 83 |

> These are **synthetic dataset class counts**. They are **not** model accuracy or performance metrics.

The Spark pipeline adds five derived columns: `total_financial_obligation`, `credit_score_category`, `employment_stability`, `default_history` and `financial_risk_indicator`. The deployed model does not use them.

## 7. Features and Modules

### Authentication
- **Status:** Implemented.
- **What it does:** Registration, login, token refresh, logout and a profile endpoint. Access tokens are JWTs (HS256 by default, 30-minute default lifetime). Refresh tokens are random strings, stored as SHA-256 hashes, valid for 7 days and revoked on use or logout. Passwords are hashed with `pwdlib`. New accounts receive the `user` role. Role dependencies (`require_roles`) exist for `admin` and `analyst`. The frontend keeps tokens in `localStorage`, restores sessions and protects routes with `ProtectedRoute` and `AdminRoute`.
- **Why it is needed:** Risk tools should be restricted to identified staff.
- **Analyst benefit:** Individual accounts and roles are the basis for access control and accountability.
- **Caveat:** Most API routes do not yet require a token ([Known Issues](#17-known-issues)).

### Customer Management
- **Status:** Backend implemented; no dedicated frontend page found.
- **What it does:** CRUD endpoints for customer records, with pagination, filtering (name, risk level, income and credit-score ranges) and sorting.
- **Why it is needed:** Prediction results need to be tied to stored customer data.
- **Analyst benefit:** A searchable record store to review applicants.

### Credit Risk Prediction
- **Status:** Implemented.
- **What it does:** Accepts seven raw inputs, derives DTI and LTI, and returns the predicted risk level with per-class probabilities.
- **Why it is needed:** It is the core decision-support signal.
- **Analyst benefit:** A consistent, repeatable first-pass estimate that considers all indicators together.

### Risk Probability Visualization
- **Status:** Implemented (frontend).
- **What it does:** Presents the class probabilities as charts on the credit-risk page.
- **Why it is needed:** A confidence profile is more informative than a single label.
- **Analyst benefit:** Shows borderline cases, for example a prediction split between `MEDIUM` and `HIGH`.

### Financial Health Score
- **Status:** Implemented (rule-based).
- **What it does:** Scores four components out of 100: credit score (max 30), debt management via DTI (max 25), loan burden via LTI (max 20) and employment stability (max 25). Status bands: `EXCELLENT` (80+), `GOOD` (65+), `MODERATE` (50+), `POOR`.
- **Why it is needed:** Gives a transparent summary of financial condition independent of the ML model.
- **Analyst benefit:** Easy to read and to trace back to the component scores.

### Explainable AI
- **Status:** Implemented (rule-based).
- **What it does:** Applies fixed thresholds to credit score, DTI, LTI, previous default and employment years, and lists risk factors (with `HIGH` or `MEDIUM` impact) and positive factors in plain language.
- **Why it is needed:** Analysts need reasons they can review and discuss.
- **Analyst benefit:** Human-readable factors per customer.
- **Limitation:** These explanations are generated from threshold rules, not from the trained model, so they describe the inputs rather than how the Random Forest reached its decision.

### What-If Simulation
- **Status:** Implemented.
- **What it does:** Runs the model on a user-edited set of inputs and returns the predicted level and probabilities.
- **Why it is needed:** Lets users test how changes in inputs move the prediction.
- **Analyst benefit:** Quick scenario testing during a review.

### Counterfactual Suggestions
- **Status:** Implemented.
- **What it does:** Tries credit scores of 650, 680, 700, 720 and 750; debt reductions of 10-40%; and loan reductions of 10-40%. For each of the three levers it reports the first change that alters the predicted class. The list can be empty.
- **Why it is needed:** Shows what would have to change for a different predicted outcome.
- **Analyst benefit:** Concrete, discussable levers. Suggestions are model outputs on synthetic data, not financial advice.

### Portfolio Risk Dashboard
- **Status:** Implemented.
- **What it does:** Predicts risk for a list of customers and returns counts and percentages per class, the average probability of the predicted class and an overall portfolio level (`HIGH` if at least 40% of customers are `HIGH`; `MEDIUM` if at least 20% are `HIGH` or at least 50% are `MEDIUM`; otherwise `LOW`).
- **Why it is needed:** Risk concentration is visible only at portfolio level.
- **Analyst benefit:** An overview of the customer base.

### Fraud-Risk Signals
- **Status:** Implemented (heuristic).
- **What it does:** Adds points for previous default, high LTI, high DTI, low credit score, short employment and very large loans relative to income. The score is capped at 100 and mapped to `LOW`, `MEDIUM` or `HIGH`, with a suggested verification step.
- **Why it is needed:** Unusual profiles may warrant extra verification.
- **Analyst benefit:** Prioritises records for manual checks.
- **Limitation:** These signals use the same financial inputs as the credit model. They are **indicators, not evidence of fraud**.

### Model Monitoring
- **Status:** Implemented (basic).
- **What it does:** Receives a list of predicted labels, computes the `LOW`/`MEDIUM`/`HIGH` distribution and reports `STABLE`, `WARNING` (at least 25% `HIGH`) or `DRIFT` (at least 40% `HIGH`).
- **Why it is needed:** A sudden change in the output mix can signal a data or model problem.
- **Analyst benefit:** A simple health indicator.
- **Limitation:** It does not compare against a training baseline, measure feature drift or track accuracy against real outcomes.

### Screenshots

No screenshots are included in the repository. Suggested locations once captured (for example in `docs/screenshots/`):

<!--
![Login](docs/screenshots/login.png)
![Overview dashboard](docs/screenshots/overview.png)
![Credit risk prediction](docs/screenshots/credit-risk.png)
![What-if simulation](docs/screenshots/what-if.png)
![Portfolio analytics](docs/screenshots/portfolio.png)
-->

The repository does contain two model evaluation images: `Backend/reports/confusion_matrix.png` and `Backend/reports/validation_confusion_matrix.png`.

## 8. Challenges and Problems Solved

| # | Challenge | Why it matters | How BankRisk AI addresses it |
|---|---|---|---|
| 1 | Analysing multiple financial features together | Risk emerges from combinations, not single values. | A multi-feature Random Forest, plus DTI and LTI ratios that combine amounts with income. |
| 2 | Preparing a synthetic financial dataset | Real banking data is confidential and unavailable for a student project. | `generate_dataset.py` creates a reproducible (seeded) 1,000-row dataset. The labels come from a formula, which limits realism ([Limitations](#14-limitations-and-responsible-ai)). |
| 3 | Feature engineering (DTI, LTI) | The ratios must be calculated identically in training and in serving. | Ratios are computed in PySpark for training data and again in each API route that predicts. They are not shared through one common function, so consistency relies on keeping them in sync. |
| 4 | Integrating a scikit-learn model with FastAPI | The API must build the exact feature columns the model was trained on. | Requests are validated by Pydantic. The API assembles a one-row DataFrame with the nine training columns in training order. |
| 5 | Saving and loading models with Joblib | Training and serving are separate processes. | Models are serialized to `.pkl` and loaded once per process when the route module is imported. Several route modules each load their own copy. |
| 6 | Connecting React to FastAPI with Axios | Browser-to-API calls need a stable base URL and clear errors. | A shared Axios instance with a Vite dev proxy (`/backend-api`), optional `VITE_API_URL`, and an interceptor that turns timeouts, 422 and 500 responses into readable messages. |
| 7 | Managing database operations through SQLAlchemy | Data access should be consistent and safe. | ORM models (`Customer`, `User`, `RefreshToken`), a per-request session dependency, Pydantic schemas and ORM-based filtering, sorting and pagination. |
| 8 | Designing a modular architecture | A growing set of analytics features becomes hard to maintain. | One router module per feature under `app/routes/`, separate `ml/` and `Data_Engineering/` packages, and separate frontend pages, components, context and services. |
| 9 | Making ML predictions understandable | A label alone is hard to review. | Class probabilities, a rule-based explanation, a transparent financial health score, what-if and counterfactual analysis. The explanation layer is rule-based and does not expose the model's internal reasoning. |
| 10 | Data quality and model reliability | Poor inputs or unchecked models give misleading outputs. | Spark validation rules (ranges, label validity, ratio consistency), a label audit script (`target_audit.py`), cross-validation, a confusion matrix, model comparison and a tuning script. Independent validation on real data has **not** been done. |

## 9. Impact and Benefits

**For banking analysts**
- Structured, consistent financial analysis from a single input form.
- Better visibility into which indicators contribute to a risk estimate.
- Easier review of customer information alongside predictions.

**For financial institutions** *(potential, in a production setting)*
- Portfolio-level risk summaries.
- Identification of potentially risky patterns.
- Support for data-driven decisions.

**For technology and learning**
- A practical example of applying AI and ML in FinTech.
- Integration of full-stack development with an ML model.
- A demonstration of data-engineering concepts (ingestion, cleaning, validation, feature engineering).

BankRisk AI is designed to **support human decision-making, not replace banking professionals**.

## 10. Installation and Setup

### Prerequisites

- Python 3 (exact version not specified in the repository)
- Node.js and npm (exact version not specified; the project uses Vite 5 and React 18)
- Java runtime, only if you want to run the PySpark data-engineering scripts

### 1. Clone

```bash
git clone https://github.com/agenticanalyst/<repository-name>.git
cd <repository-name>
```

### 2. Backend

```bash
cd Backend
python -m venv venv
# Windows:  venv\Scripts\activate
# macOS/Linux:  source venv/bin/activate

pip install -r requirements.txt
```

> **`requirements.txt` is incomplete.** It lists FastAPI, Uvicorn, Pydantic, SQLAlchemy, PyMySQL and python-dotenv, but the code also imports packages that are not listed. Based on the imports, you will also need the following (versions not pinned; not tested as an install set):
>
> ```bash
> pip install scikit-learn joblib pandas numpy matplotlib PyJWT "pwdlib[argon2]" email-validator psutil
> # Only for the Spark data-engineering scripts:
> pip install pyspark
> ```
>
> `pwdlib[argon2]` assumes the recommended hasher; confirm against your environment. The author reports using PySpark 4.3.0.

### 3. Environment variables

Create `Backend/.env` (it is excluded by `.gitignore`; never commit it):

```env
JWT_SECRET_KEY=<a-long-random-secret>
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

`JWT_SECRET_KEY` is **required**: the app raises an error at startup without it. The other two are optional and default to the values above. The repository's local `.env` also contains `MYSQL_*` variables, but **no code reads them**; the application is hard-wired to SQLite.

Frontend (optional): set `VITE_API_URL` to override the default API base path (`/backend-api`, proxied to `http://127.0.0.1:8000`).

### 4. Database

The database is SQLite at `Backend/data/credit_risk.db`. The `data/` folder is created automatically, and tables for the ORM models are created on API startup (`Base.metadata.create_all`). No separate database server is needed.

To load the synthetic customers into the `customers` table (skipped if the table is not empty). Run from `Backend/`:

```bash
python import_customers.py
```

### 5. Machine learning model

The API loads `Backend/models/credit_risk_model.pkl` when it starts, so that file must exist. It is included in the repository snapshot. `*.db` files are git-ignored, while the `.pkl` files are not.

Optional scripts (run from `Backend/`):

```bash
python ml/generate_dataset.py     # regenerate the synthetic CSV
python -m Data_Engineering.test_export   # run the Spark pipeline, writes processed_data/banking_risk_data.csv
python ml/train.py                # trains and saves credit_risk_model_spark_processed.pkl + confusion matrix
python ml/model_tuning.py         # grid search, saves credit_risk_model_tuned.pkl
python ml/model_comparison.py     # writes reports/model_comparison.csv
python ml/model_validation.py     # cross-validation, ROC-AUC, validation reports
```

> Running `train.py` does **not** replace the model the API serves. To serve a different model, the model path is set in `app/ml_api.py` and in the route modules `what_if.py`, `counterfactual.py` and `portfolio_risk.py`.

### 6. Start the backend

From `Backend/`:

```bash
uvicorn app.main:app --reload --port 8000
```

- API: `http://127.0.0.1:8000`
- Interactive docs (Swagger UI): `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/health`

### 7. Start the frontend

```bash
cd frontend
npm install
npm run dev
```

The dev server runs at `http://localhost:5173`. Other scripts: `npm run build`, `npm run preview`.

### 8. Create a user

Register through `POST /auth/register` (for example via `/docs`), then sign in on the login page. New users get the `user` role. There is no endpoint for promoting a user to `admin` or `analyst`; roles must be changed directly in the database.

## 11. API Documentation

Base URL (local): `http://127.0.0.1:8000`. Request bodies are JSON. Interactive documentation is generated automatically at `/docs`.

### Endpoint summary

| Method | Path | Auth required | Purpose |
|---|---|---|---|
| GET | `/` | No | Service message |
| GET | `/health` | No | Health check |
| POST | `/predict-risk` | No | Predict risk level |
| POST | `/financial-health` | No | Financial health score |
| POST | `/explain-risk` | No | Rule-based risk explanation |
| POST | `/what-if` | No | What-if simulation |
| POST | `/counterfactual` | No | Counterfactual suggestions |
| POST | `/api/portfolio-risk` | No | Portfolio analytics |
| POST | `/api/fraud-risk` | No | Fraud-risk indicators |
| POST | `/api/model-monitoring` | No | Prediction-distribution monitoring |
| GET | `/customers/` | No | List customers (paginated) |
| GET | `/customers/{customer_id}` | No | Get one customer |
| POST | `/customers/` | No | Create customer |
| PUT | `/customers/{customer_id}` | No | Replace customer |
| PATCH | `/customers/{customer_id}` | No | Partially update customer |
| DELETE | `/customers/{customer_id}` | No | Delete customer |
| POST | `/auth/register` | No | Register a user |
| POST | `/auth/login` | No | Log in |
| POST | `/auth/refresh` | No (refresh token in body) | Rotate tokens |
| POST | `/auth/logout` | No (refresh token in body) | Revoke refresh token |
| GET | `/auth/me` | Bearer token | Current user profile |
| GET | `/auth/admin-test` | Bearer token, `admin` | Role check demo |
| GET | `/auth/analyst-test` | Bearer token, `analyst` or `admin` | Role check demo |

### Common input for the ML endpoints

`/predict-risk`, `/explain-risk`, `/what-if`, `/counterfactual` and `/fraud-risk` take the same seven fields:

| Field | Type | Description |
|---|---|---|
| `age` | integer | Customer age |
| `income` | number | Income (must be non-zero) |
| `credit_score` | integer | Credit score |
| `loan_amount` | number | Requested loan |
| `existing_debt` | number | Existing debt |
| `employment_years` | number | Years of employment |
| `previous_default` | integer | `1` if previously defaulted, else `0` |

`/financial-health` takes `income`, `credit_score`, `existing_debt`, `loan_amount` and `employment_years`.

### `POST /predict-risk`

```json
// Request
{
  "age": 35,
  "income": 60000,
  "credit_score": 680,
  "loan_amount": 500000,
  "existing_debt": 100000,
  "employment_years": 5,
  "previous_default": 0
}
```

```json
// Response 200 (produced by running the repository's model on this input)
{
  "risk_level": "MEDIUM",
  "probabilities": { "HIGH": 10.5, "LOW": 7.5, "MEDIUM": 82.0 }
}
```

### `POST /financial-health`

Illustrative response for the same customer (calculated from the scoring rules in the code):

```json
{
  "financial_health_score": 77,
  "health_status": "GOOD",
  "components": {
    "credit_score": 24,
    "debt_management": 25,
    "loan_burden": 8,
    "employment_stability": 20
  },
  "ratios": { "debt_to_income": 1.67, "loan_to_income": 8.33 }
}
```

### `POST /explain-risk`

Response shape (values illustrative):

```json
{
  "explanation": "Some financial factors are contributing to credit risk.",
  "risk_factors": [
    {
      "factor": "Credit Score",
      "value": 680,
      "impact": "MEDIUM",
      "message": "Credit score is moderate and contributes to risk."
    }
  ],
  "positive_factors": [
    {
      "factor": "Previous Default",
      "value": false,
      "impact": "POSITIVE",
      "message": "No previous default is recorded."
    }
  ],
  "ratios": { "debt_to_income": 1.67, "loan_to_income": 8.33 }
}
```

### `POST /what-if`

Returns `simulation`, `risk_level`, `risk_probability` (highest class probability), `probabilities` and `input_used`.

```json
{
  "simulation": "What-If Analysis",
  "risk_level": "MEDIUM",
  "risk_probability": 82.0,
  "probabilities": { "HIGH": 10.5, "LOW": 7.5, "MEDIUM": 82.0 },
  "input_used": {
    "credit_score": 680, "income": 60000, "loan_amount": 500000,
    "existing_debt": 100000, "employment_years": 5
  }
}
```

### `POST /counterfactual`

Response shape (the suggestion list may be empty; values illustrative):

```json
{
  "original_risk": "HIGH",
  "original_probabilities": { "HIGH": 100.0, "LOW": 0.0, "MEDIUM": 0.0 },
  "counterfactual_suggestions": [
    {
      "change": "Reduce loan amount",
      "from": 600000,
      "to": 360000.0,
      "predicted_risk": "MEDIUM",
      "probabilities": { "HIGH": 12.0, "LOW": 3.0, "MEDIUM": 85.0 }
    }
  ]
}
```

### `POST /api/portfolio-risk`

Request: a JSON **array** of customers. Each has the seven common fields plus `customer_id` (integer). Records with `income <= 0` are skipped.

```json
// Response shape
{
  "total_customers": 2,
  "portfolio_risk": "MEDIUM",
  "average_risk_probability": 91.0,
  "risk_distribution": { "LOW": 0, "MEDIUM": 1, "HIGH": 1 },
  "risk_percentages": { "LOW": 0.0, "MEDIUM": 50.0, "HIGH": 50.0 },
  "customers": [
    {
      "customer_id": 1,
      "risk_level": "MEDIUM",
      "risk_probability": 82.0,
      "probabilities": { "HIGH": 10.5, "LOW": 7.5, "MEDIUM": 82.0 }
    }
  ]
}
```

### `POST /api/fraud-risk`

Response for the sample customer above (calculated from the rules in the code):

```json
{
  "fraud_risk_level": "LOW",
  "fraud_score": 15,
  "signals": [
    { "signal": "High loan-to-income ratio", "severity": "MEDIUM" }
  ],
  "metrics": {
    "debt_to_income": 1.67,
    "loan_to_income": 8.33,
    "credit_score": 680,
    "employment_years": 5
  },
  "recommendation": "No major fraud-risk signals detected"
}
```

### `POST /api/model-monitoring`

```json
// Request
{ "predictions": [ { "risk_level": "HIGH" }, { "risk_level": "LOW" }, { "risk_level": "MEDIUM" } ] }
```

```json
// Response (HIGH share 33.33% is at least 25%, so WARNING)
{
  "model_status": "WARNING",
  "message": "High-risk predictions require monitoring.",
  "total_predictions": 3,
  "prediction_distribution": { "LOW": 1, "MEDIUM": 1, "HIGH": 1 },
  "prediction_percentages": { "LOW": 33.33, "MEDIUM": 33.33, "HIGH": 33.33 }
}
```

### Customers

`GET /customers/` query parameters: `page` (default 1), `limit` (default 10, max 100), `name`, `risk_level`, `min_income`, `max_income`, `min_credit_score`, `max_credit_score` (300-900), `sort_by` (`id`, `name`, `age`, `income`, `credit_score`, `loan_amount`, `risk_level`) and `sort_order` (`asc` or `desc`).

```json
// GET /customers/?page=1&limit=2  (response shape)
{
  "success": true,
  "page": 1,
  "limit": 2,
  "total_records": 1000,
  "total_pages": 500,
  "customers": [
    {
      "id": 1,
      "name": "Synthetic Customer 0001",
      "age": 59,
      "income": 77761.0,
      "credit_score": 848,
      "loan_amount": 232024.0,
      "existing_debt": 251671.0,
      "employment_years": 18.0,
      "previous_default": false,
      "risk_level": "LOW"
    }
  ]
}
```

`POST /customers/` body: `name` (2-100 chars, required) plus optional `age` (0-120), `income` (>=0), `credit_score` (300-900), `loan_amount` (>=0), `existing_debt` (>=0), `employment_years` (>=0), `previous_default` (boolean) and `risk_level` (max 20 chars). Returns `201` with the stored customer. `PUT` requires `name` and replaces all fields. `PATCH` updates only the supplied fields. `DELETE` returns:

```json
{ "success": true, "message": "Customer deleted successfully", "customer_id": 1 }
```

### Authentication

```json
// POST /auth/register   Request
{ "name": "Asha Verma", "email": "asha@example.com", "password": "at-least-8-chars" }
// Response 201
{ "id": 1, "name": "Asha Verma", "email": "asha@example.com", "role": "user", "is_active": true }
```

```json
// POST /auth/login   Request
{ "email": "asha@example.com", "password": "at-least-8-chars" }
// Response 200
{ "access_token": "<jwt>", "refresh_token": "<opaque>", "token_type": "bearer", "expires_in": 1800 }
```

`POST /auth/refresh` and `POST /auth/logout` take `{ "refresh_token": "<token>" }`. Refresh returns a new token pair and revokes the old refresh token. Logout returns `{ "message": "Logged out successfully" }`. `GET /auth/me` (header `Authorization: Bearer <access_token>`) returns `id`, `name`, `email` and `role`.

### Error responses

| Status | When | Body |
|---|---|---|
| 400 | `GET /customers/` with an invalid `sort_by` | `{"detail": "Invalid sort field. Allowed fields: [...]"}` |
| 401 | Bad login, invalid or expired access token, invalid or expired refresh token | `{"detail": "Invalid email or password"}`, `{"detail": "Invalid or expired authentication token"}`, `{"detail": "Invalid refresh token"}` or `{"detail": "Refresh token expired"}` |
| 403 | Inactive account, or role not permitted | `{"detail": "Account is inactive"}` or `{"detail": "You do not have permission to access this resource"}` |
| 404 | Customer not found | `{"detail": "Customer not found"}` |
| 409 | Email already registered | `{"detail": "Email already registered"}` |
| 422 | Pydantic validation failure (missing or wrongly typed fields, out-of-range customer values, `min_income > max_income`, `min_credit_score > max_credit_score`) | Standard FastAPI validation body |
| 200 with `error` key | `/api/fraud-risk` with `income <= 0`; `/api/model-monitoring` with an empty list | `{"error": "Income must be greater than 0"}` or `{"error": "No prediction data provided"}` |
| 500 | `income = 0` sent to `/predict-risk`, `/what-if`, `/counterfactual` or `/financial-health` (division by zero is not guarded in these routes) | Server error |

## 12. Database Architecture

The ORM is SQLAlchemy 2.x with a declarative `Base`, a `sessionmaker` and a `get_db` dependency that opens and closes one session per request. The engine points to `Backend/data/credit_risk.db` (SQLite, `check_same_thread=False`).

### Tables defined in `app/models.py`

| Table | Columns |
|---|---|
| `customers` | `id` (PK), `name` (required), `age`, `income`, `credit_score`, `loan_amount`, `existing_debt`, `employment_years`, `previous_default` (boolean), `risk_level` |
| `users` | `id` (PK), `name`, `email` (unique, indexed), `hashed_password`, `role` (default `user`), `is_active` (default true), `created_at` |
| `refresh_tokens` | `id` (PK), `user_id` (FK to `users.id`), `token_hash` (unique), `expires_at`, `revoked_at` (nullable), `created_at` |

```mermaid
erDiagram
    USERS ||--o{ REFRESH_TOKENS : "has"
    USERS {
        int id PK
        string name
        string email UK
        string hashed_password
        string role
        boolean is_active
        datetime created_at
    }
    REFRESH_TOKENS {
        int id PK
        int user_id FK
        string token_hash UK
        datetime expires_at
        datetime revoked_at
        datetime created_at
    }
    CUSTOMERS {
        int id PK
        string name
        int age
        float income
        int credit_score
        float loan_amount
        float existing_debt
        float employment_years
        boolean previous_default
        string risk_level
    }
```

`customers` has no foreign key relationship to the other tables. The relationship between `users` and `refresh_tokens` is the only one defined in the models.

The database file also contains a `credit_risk_dataset` table (the raw dataset) that `ml/data_loader.py` reads. It is **not defined in the ORM models**, and the code that creates it is not in the repository.

## 13. Future Scope

These are **possible future improvements, not completed features**.

- Larger, properly authorised banking datasets and real-world labels (actual repayment outcomes).
- Comparison with other algorithms (for example gradient boosting or logistic regression) under a common evaluation protocol.
- Stronger model validation: independent test data, calibration checks, time-based splits.
- Model-based explainability (for example SHAP) in place of threshold rules.
- Bias and fairness evaluation across relevant groups.
- Cloud deployment and containerisation.
- A managed PostgreSQL database in place of SQLite.
- Enhanced security: token enforcement on all data and prediction routes, restricted CORS, audit logging.
- Real-time monitoring with feature-drift detection and outcome tracking.
- A frontend customer-management interface and a backend-connected admin panel.

## 14. Limitations and Responsible AI

- **Synthetic training data.** The model has never seen real borrowers. The labels come from a hand-written formula, so the model largely learns that formula.
- **No live integrations.** There is no connection to any bank system or credit bureau.
- **Estimates only.** Predictions are probabilistic estimates, not guaranteed outcomes.
- **Validation required.** Reported scores are from the project's own synthetic split and need independent validation before any real-world consideration.
- **Human review.** Risk predictions should be reviewed by qualified banking professionals.
- **Fraud indicators are not fraud findings.** They are heuristic flags that do not establish confirmed fraud.
- **No automated decisions.** The prototype does not approve or reject loans.
- **Fairness not assessed.** No bias or fairness analysis has been performed. `age` is a model input, which would need careful legal and ethical review in any real lending context.
- **Explanations are approximations.** The explanation layer is rule-based and does not reveal the model's internal reasoning.

## 15. Development Methodology

The project follows an **Iterative and Incremental Development Model**: the system is built as small, self-contained modules, and each increment is tested and integrated before the next is added. The structure of the repository reflects this:

1. **Data and model core:** dataset generation, feature engineering, first Random Forest model.
2. **API layer:** FastAPI service exposing prediction.
3. **Analytics modules:** financial health, explanation, what-if, counterfactual, portfolio, fraud-risk and monitoring routers, each independent and individually testable.
4. **Data engineering:** a PySpark workflow with separate ingestion, cleaning, validation, feature-engineering and export steps, each with its own test script.
5. **Model improvement:** comparison, tuning, cross-validation and a label audit, iterating on the earlier model.
6. **Persistence and security:** SQLAlchemy models, customer CRUD, JWT authentication and roles.
7. **Dashboard:** a React frontend with one page per module, connected through a shared API client.

Because each module has a narrow responsibility, new features can be added, and existing ones refined, without rebuilding the whole system.

## 16. Repository Structure

```text
Banking_credit_risk/
├── Backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI app, router registration
│   │   ├── database.py             # SQLite engine and session
│   │   ├── models.py               # SQLAlchemy models
│   │   ├── security.py             # JWT settings (from .env)
│   │   ├── auth_dependencies.py    # get_current_user
│   │   ├── permissions.py          # require_roles
│   │   ├── ml_api.py               # POST /predict-risk
│   │   └── routes/                 # auth, token, customer, financial_health,
│   │                               # explainable_ai, what_if, counterfactual,
│   │                               # portfolio_risk, fraud_risk, model_monitoring
│   ├── ml/                         # dataset generation, training, tuning, comparison,
│   │                               # validation, feature analysis, target audit
│   ├── Data_Engineering/           # PySpark ingestion, cleaning, validation,
│   │                               # feature engineering, Spark SQL, export (+ tests)
│   ├── models/                     # serialized .pkl models
│   ├── data/                       # synthetic CSV and SQLite database
│   ├── processed_data/             # Spark output
│   ├── reports/                    # evaluation CSVs and confusion matrices
│   ├── import_customers.py
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── pages/                  # Overview, CreditRisk, FinancialHealth, ExplainableAI,
    │   │                           # WhatIfSimulation, Counterfactual, FraudRisk,
    │   │                           # PortfolioAnalytics, ModelMonitoring, Settings,
    │   │                           # AdminPanel, Login
    │   ├── components/  context/  layouts/  services/  utils/
    │   └── App.jsx, main.jsx
    ├── package.json
    └── vite.config.js
```

## 17. Known Issues

These were identified while documenting the code and are listed so readers know the current state.

1. **Dashboard customer loading mismatch.** `GET /customers/` returns a paginated object (`{"customers": [...], ...}`), but the Overview, Portfolio Analytics, Model Monitoring (database preset) and Credit Risk (customer lookup) pages check `Array.isArray(res.data)`. With the current backend response these pages will treat the list as empty. The page-based API also returns at most 100 records per request.
2. **Authentication is not enforced on most routes.** Only `/auth/me` and the two role-test endpoints require a token. Customer CRUD and all prediction and analytics endpoints are open. The frontend gates pages in the browser only.
3. **No CORS middleware** is configured. Development works through the Vite proxy; a separately hosted frontend would need CORS configured.
4. **`requirements.txt` is incomplete** (see [Installation](#2-backend)).
5. **Division by zero** when `income = 0` on several endpoints (see [Error responses](#error-responses)).
6. **Unused configuration.** `MYSQL_*` variables and the `PyMySQL` dependency are present, but the application uses SQLite only.
7. **Admin panel** shows sample data and is not connected to the backend.
8. **Training provenance.** The script that produced the served `credit_risk_model.pkl` is not in the repository.

## 18. Contributors

- **GitHub:** [@agenticanalyst](https://github.com/agenticanalyst)

---

<sub>BankRisk AI is an academic prototype for learning and demonstration. It is not a production credit-decisioning system and must not be used to make real lending decisions.</sub>
