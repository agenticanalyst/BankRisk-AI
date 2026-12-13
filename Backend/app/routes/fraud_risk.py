from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class FraudRiskInput(BaseModel):
    age: int
    income: float
    credit_score: int
    loan_amount: float
    existing_debt: float
    employment_years: float
    previous_default: int


@router.post("/fraud-risk")
def detect_fraud_risk(data: FraudRiskInput):

    signals = []
    fraud_score = 0

    # Prevent invalid calculation
    if data.income <= 0:
        return {
            "error": "Income must be greater than 0"
        }

    # Ratios
    debt_to_income = data.existing_debt / data.income
    loan_to_income = data.loan_amount / data.income

    # -----------------------------------------
    # 1. Previous Default
    # -----------------------------------------

    if data.previous_default == 1:

        fraud_score += 25

        signals.append({
            "signal": "Previous default detected",
            "severity": "HIGH"
        })

    # -----------------------------------------
    # 2. Very High Loan-to-Income
    # -----------------------------------------

    if loan_to_income > 12:

        fraud_score += 25

        signals.append({
            "signal": "Extremely high loan-to-income ratio",
            "severity": "HIGH"
        })

    elif loan_to_income > 8:

        fraud_score += 15

        signals.append({
            "signal": "High loan-to-income ratio",
            "severity": "MEDIUM"
        })

    # -----------------------------------------
    # 3. High Existing Debt
    # -----------------------------------------

    if debt_to_income > 6:

        fraud_score += 20

        signals.append({
            "signal": "Very high existing debt",
            "severity": "HIGH"
        })

    elif debt_to_income > 4:

        fraud_score += 10

        signals.append({
            "signal": "High existing debt burden",
            "severity": "MEDIUM"
        })

    # -----------------------------------------
    # 4. Low Credit Score
    # -----------------------------------------

    if data.credit_score < 550:

        fraud_score += 15

        signals.append({
            "signal": "Very low credit score",
            "severity": "HIGH"
        })

    elif data.credit_score < 650:

        fraud_score += 5

        signals.append({
            "signal": "Below-average credit score",
            "severity": "LOW"
        })

    # -----------------------------------------
    # 5. Employment Stability
    # -----------------------------------------

    if data.employment_years < 2:

        fraud_score += 10

        signals.append({
            "signal": "Low employment stability",
            "severity": "MEDIUM"
        })

    # -----------------------------------------
    # 6. Large Loan Compared With Income
    # -----------------------------------------

    if data.loan_amount > data.income * 10:

        fraud_score += 10

        signals.append({
            "signal": "Loan amount is unusually high compared with income",
            "severity": "HIGH"
        })

    # -----------------------------------------
    # Limit Score
    # -----------------------------------------

    fraud_score = min(fraud_score, 100)

    # -----------------------------------------
    # Fraud Risk Level
    # -----------------------------------------

    if fraud_score >= 60:

        fraud_risk_level = "HIGH"

    elif fraud_score >= 30:

        fraud_risk_level = "MEDIUM"

    else:

        fraud_risk_level = "LOW"

    # -----------------------------------------
    # Recommendation
    # -----------------------------------------

    if fraud_risk_level == "HIGH":

        recommendation = (
            "Perform enhanced verification before approving the application"
        )

    elif fraud_risk_level == "MEDIUM":

        recommendation = (
            "Perform additional verification of financial information"
        )

    else:

        recommendation = (
            "No major fraud-risk signals detected"
        )

    # -----------------------------------------
    # Response
    # -----------------------------------------

    return {
        "fraud_risk_level": fraud_risk_level,
        "fraud_score": fraud_score,

        "signals": signals,

        "metrics": {
            "debt_to_income": round(debt_to_income, 2),
            "loan_to_income": round(loan_to_income, 2),
            "credit_score": data.credit_score,
            "employment_years": data.employment_years
        },

        "recommendation": recommendation
    }