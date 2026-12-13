import joblib
import pandas as pd
from pathlib import Path

from fastapi import APIRouter
from pydantic import BaseModel


router = APIRouter()


# Load trained model
MODEL_PATH = (
    Path(__file__).resolve().parent.parent.parent
    / "models"
    / "credit_risk_model.pkl"
)

model = joblib.load(MODEL_PATH)


class CounterfactualInput(BaseModel):
    age: int
    income: float
    credit_score: int
    loan_amount: float
    existing_debt: float
    employment_years: float
    previous_default: int


def calculate_prediction(data):
    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]

    probabilities = model.predict_proba(df)[0]

    probability_dict = {
        str(cls): round(float(prob) * 100, 2)
        for cls, prob in zip(model.classes_, probabilities)
    }

    return prediction, probability_dict


@router.post("/counterfactual")
def generate_counterfactual(customer: CounterfactualInput):

    base_data = {
        "age": customer.age,
        "income": customer.income,
        "credit_score": customer.credit_score,
        "loan_amount": customer.loan_amount,
        "existing_debt": customer.existing_debt,
        "employment_years": customer.employment_years,
        "previous_default": customer.previous_default,
        "debt_to_income": customer.existing_debt / customer.income,
        "loan_to_income": customer.loan_amount / customer.income
    }

    original_prediction, original_probability = calculate_prediction(base_data)

    suggestions = []

    # Try improving credit score
    for score in [650, 680, 700, 720, 750]:

        modified = base_data.copy()
        modified["credit_score"] = score

        prediction, probability = calculate_prediction(modified)

        if prediction != original_prediction:
            suggestions.append({
                "change": "Increase credit score",
                "from": customer.credit_score,
                "to": score,
                "predicted_risk": str(prediction),
                "probabilities": probability
            })
            break

    # Try reducing existing debt
    for reduction in [0.10, 0.20, 0.30, 0.40]:

        new_debt = customer.existing_debt * (1 - reduction)

        modified = base_data.copy()
        modified["existing_debt"] = new_debt
        modified["debt_to_income"] = new_debt / customer.income

        prediction, probability = calculate_prediction(modified)

        if prediction != original_prediction:
            suggestions.append({
                "change": "Reduce existing debt",
                "from": customer.existing_debt,
                "to": round(new_debt, 2),
                "predicted_risk": str(prediction),
                "probabilities": probability
            })
            break

    # Try reducing loan amount
    for reduction in [0.10, 0.20, 0.30, 0.40]:

        new_loan = customer.loan_amount * (1 - reduction)

        modified = base_data.copy()
        modified["loan_amount"] = new_loan
        modified["loan_to_income"] = new_loan / customer.income

        prediction, probability = calculate_prediction(modified)

        if prediction != original_prediction:
            suggestions.append({
                "change": "Reduce loan amount",
                "from": customer.loan_amount,
                "to": round(new_loan, 2),
                "predicted_risk": str(prediction),
                "probabilities": probability
            })
            break

    return {
        "original_risk": str(original_prediction),
        "original_probabilities": original_probability,
        "counterfactual_suggestions": suggestions
    }