from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class ExplainableRiskInput(BaseModel):
    age: int
    income: float
    credit_score: int
    loan_amount: float
    existing_debt: float
    employment_years: float
    previous_default: int


@router.post("/explain-risk")
def explain_risk(data: ExplainableRiskInput):

    reasons = []
    positive_factors = []

    # -----------------------------
    # Credit Score
    # -----------------------------
    if data.credit_score < 600:
        reasons.append({
            "factor": "Credit Score",
            "value": data.credit_score,
            "impact": "HIGH",
            "message": "Credit score is low and increases credit risk."
        })
    elif data.credit_score < 700:
        reasons.append({
            "factor": "Credit Score",
            "value": data.credit_score,
            "impact": "MEDIUM",
            "message": "Credit score is moderate and contributes to risk."
        })
    else:
        positive_factors.append({
            "factor": "Credit Score",
            "value": data.credit_score,
            "impact": "POSITIVE",
            "message": "Good credit score reduces credit risk."
        })

    # -----------------------------
    # Debt-to-Income
    # -----------------------------
    debt_to_income = (
        data.existing_debt / data.income
        if data.income > 0
        else 0
    )

    if debt_to_income > 5:
        reasons.append({
            "factor": "Debt-to-Income Ratio",
            "value": round(debt_to_income, 2),
            "impact": "HIGH",
            "message": "Existing debt is very high compared to income."
        })
    elif debt_to_income > 3:
        reasons.append({
            "factor": "Debt-to-Income Ratio",
            "value": round(debt_to_income, 2),
            "impact": "MEDIUM",
            "message": "Debt is relatively high compared to income."
        })
    else:
        positive_factors.append({
            "factor": "Debt-to-Income Ratio",
            "value": round(debt_to_income, 2),
            "impact": "POSITIVE",
            "message": "Debt level is relatively manageable compared to income."
        })

    # -----------------------------
    # Loan-to-Income
    # -----------------------------
    loan_to_income = (
        data.loan_amount / data.income
        if data.income > 0
        else 0
    )

    if loan_to_income > 15:
        reasons.append({
            "factor": "Loan-to-Income Ratio",
            "value": round(loan_to_income, 2),
            "impact": "HIGH",
            "message": "Requested loan is very high compared to income."
        })
    elif loan_to_income > 8:
        reasons.append({
            "factor": "Loan-to-Income Ratio",
            "value": round(loan_to_income, 2),
            "impact": "MEDIUM",
            "message": "Requested loan is relatively high compared to income."
        })
    else:
        positive_factors.append({
            "factor": "Loan-to-Income Ratio",
            "value": round(loan_to_income, 2),
            "impact": "POSITIVE",
            "message": "Loan amount is relatively manageable compared to income."
        })

    # -----------------------------
    # Previous Default
    # -----------------------------
    if data.previous_default == 1:
        reasons.append({
            "factor": "Previous Default",
            "value": True,
            "impact": "HIGH",
            "message": "Previous loan default is a significant risk factor."
        })
    else:
        positive_factors.append({
            "factor": "Previous Default",
            "value": False,
            "impact": "POSITIVE",
            "message": "No previous default is recorded."
        })

    # -----------------------------
    # Employment Stability
    # -----------------------------
    if data.employment_years < 2:
        reasons.append({
            "factor": "Employment Stability",
            "value": data.employment_years,
            "impact": "MEDIUM",
            "message": "Short employment history may increase financial risk."
        })
    else:
        positive_factors.append({
            "factor": "Employment Stability",
            "value": data.employment_years,
            "impact": "POSITIVE",
            "message": "Employment history provides financial stability."
        })

    # -----------------------------
    # Overall explanation
    # -----------------------------
    if len(reasons) >= 3:
        explanation = "Multiple financial factors are contributing to elevated credit risk."
    elif len(reasons) > 0:
        explanation = "Some financial factors are contributing to credit risk."
    else:
        explanation = "No major negative financial factors were detected."

    return {
        "explanation": explanation,
        "risk_factors": reasons,
        "positive_factors": positive_factors,
        "ratios": {
            "debt_to_income": round(debt_to_income, 2),
            "loan_to_income": round(loan_to_income, 2)
        }
    }