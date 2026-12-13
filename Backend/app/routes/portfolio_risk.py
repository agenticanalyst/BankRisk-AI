from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import joblib
import pandas as pd
from pathlib import Path

from app.database import get_db
from app.models import Customer

router = APIRouter()

# Load trained ML model
MODEL_PATH = (
    Path(__file__).resolve().parent.parent.parent
    / "models"
    / "credit_risk_model.pkl"
)

model = joblib.load(MODEL_PATH)

MAX_CUSTOMERS = 200


@router.get("/portfolio-risk")
def get_portfolio_analytics(
    db: Session = Depends(get_db)
):
    try:
        # Fetch maximum 200 customers
        customers = (
            db.query(Customer)
            .order_by(Customer.id.desc())
            .limit(MAX_CUSTOMERS)
            .all()
        )

        if not customers:
            return {
                "total_customers": 0,
                "portfolio_risk": "NO DATA",
                "average_risk_probability": 0,
                "average_credit_score": 0,
                "total_loan_exposure": 0,
                "risk_distribution": {
                    "LOW": 0,
                    "MEDIUM": 0,
                    "HIGH": 0
                },
                "risk_percentages": {
                    "LOW": 0,
                    "MEDIUM": 0,
                    
                    "HIGH": 0
                },
                "customers": []
            }

        results = []

        for customer in customers:

            if not customer.income or customer.income <= 0:
                continue

            debt_to_income = (
                customer.existing_debt or 0
            ) / customer.income

            loan_to_income = (
                customer.loan_amount or 0
            ) / customer.income

            data = pd.DataFrame([{
                "age": customer.age or 0,
                "income": customer.income,
                "credit_score": customer.credit_score or 0,
                "loan_amount": customer.loan_amount or 0,
                "existing_debt": customer.existing_debt or 0,
                "employment_years": customer.employment_years or 0,
                "previous_default": int(
                    customer.previous_default or 0
                ),
                "debt_to_income": debt_to_income,
                "loan_to_income": loan_to_income
            }])

            prediction = model.predict(data)[0]
            probabilities = model.predict_proba(data)[0]

            probability_dict = {
                str(cls): round(float(prob) * 100, 2)
                for cls, prob in zip(
                    model.classes_,
                    probabilities
                )
            }

            predicted_probability = probability_dict[
                str(prediction)
            ]

            results.append({
                "customer_id": customer.id,
                "name": customer.name,
                "credit_score": customer.credit_score or 0,
                "loan_amount": customer.loan_amount or 0,
                "risk_level": str(prediction).upper(),
                "risk_probability": predicted_probability,
                "probabilities": probability_dict
            })

        total = len(results)

        risk_distribution = {
            "LOW": 0,
            "MEDIUM": 0,
            "HIGH": 0
        }

        for item in results:
            risk = item["risk_level"]

            if risk in risk_distribution:
                risk_distribution[risk] += 1

        risk_percentages = {
            risk: round((count / total) * 100, 2) if total else 0
            for risk, count in risk_distribution.items()
        }

        average_probability = (
            round(
                sum(x["risk_probability"] for x in results) / total,
                2
            ) if total else 0
        )

        average_credit_score = (
            round(
                sum(x["credit_score"] for x in results) / total,
                2
            ) if total else 0
        )

        total_loan_exposure = round(
            sum(x["loan_amount"] for x in results),
            2
        )

        if total == 0:
            portfolio_risk = "NO DATA"
        elif risk_percentages["HIGH"] >= 40:
            portfolio_risk = "HIGH"
        elif (
            risk_percentages["HIGH"] >= 20
            or risk_percentages["MEDIUM"] >= 50
        ):
            portfolio_risk = "MEDIUM"
        else:
            portfolio_risk = "LOW"

        return {
            "total_customers": total,
            "portfolio_risk": portfolio_risk,
            "average_risk_probability": average_probability,
            "average_credit_score": average_credit_score,
            "total_loan_exposure": total_loan_exposure,
            "risk_distribution": risk_distribution,
            "risk_percentages": risk_percentages,
            "customers": results
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Portfolio Analytics Error: {str(e)}"
        )