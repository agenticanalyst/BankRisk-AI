from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class FinancialHealthInput(BaseModel):
    income: float
    credit_score: int
    existing_debt: float
    loan_amount: float
    employment_years: float


@router.post("/financial-health")
def calculate_financial_health(data: FinancialHealthInput):

    # -----------------------------
    # 1. Credit Score Component
    # -----------------------------
    credit_score = data.credit_score

    if credit_score >= 750:
        credit_component = 30
    elif credit_score >= 650:
        credit_component = 24
    elif credit_score >= 550:
        credit_component = 16
    else:
        credit_component = 8

    # -----------------------------
    # 2. Debt-to-Income Component
    # -----------------------------
    debt_to_income = data.existing_debt / data.income

    if debt_to_income <= 2:
        debt_component = 25
    elif debt_to_income <= 4:
        debt_component = 18
    elif debt_to_income <= 6:
        debt_component = 10
    else:
        debt_component = 5

    # -----------------------------
    # 3. Loan-to-Income Component
    # -----------------------------
    loan_to_income = data.loan_amount / data.income

    if loan_to_income <= 5:
        loan_component = 20
    elif loan_to_income <= 8:
        loan_component = 15
    elif loan_to_income <= 12:
        loan_component = 8
    else:
        loan_component = 4

    # -----------------------------
    # 4. Employment Stability
    # -----------------------------
    employment_years = data.employment_years

    if employment_years >= 10:
        employment_component = 25
    elif employment_years >= 5:
        employment_component = 20
    elif employment_years >= 2:
        employment_component = 12
    else:
        employment_component = 6

    # -----------------------------
    # Final Score
    # -----------------------------
    score = (
        credit_component
        + debt_component
        + loan_component
        + employment_component
    )

    # -----------------------------
    # Health Status
    # -----------------------------
    if score >= 80:
        health_status = "EXCELLENT"
    elif score >= 65:
        health_status = "GOOD"
    elif score >= 50:
        health_status = "MODERATE"
    else:
        health_status = "POOR"

    return {
        "financial_health_score": score,
        "health_status": health_status,
        "components": {
            "credit_score": credit_component,
            "debt_management": debt_component,
            "loan_burden": loan_component,
            "employment_stability": employment_component
        },
        "ratios": {
            "debt_to_income": round(debt_to_income, 2),
            "loan_to_income": round(loan_to_income, 2)
        }
    }