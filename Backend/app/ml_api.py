import joblib
import pandas as pd
from pathlib import Path

from fastapi import APIRouter
from pydantic import BaseModel


router = APIRouter()


# Load trained model
MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "credit_risk_model.pkl"

model = joblib.load(MODEL_PATH)


class CustomerInput(BaseModel):
    age: int
    income: float
    credit_score: int
    loan_amount: float
    existing_debt: float
    employment_years: float
    previous_default: int


@router.post("/predict-risk")
def predict_risk(customer: CustomerInput):

    debt_to_income = customer.existing_debt / customer.income

    loan_to_income = customer.loan_amount / customer.income

    data = pd.DataFrame([{
        "age": customer.age,
        "income": customer.income,
        "credit_score": customer.credit_score,
        "loan_amount": customer.loan_amount,
        "existing_debt": customer.existing_debt,
        "employment_years": customer.employment_years,
        "previous_default": customer.previous_default,
        "debt_to_income": debt_to_income,
        "loan_to_income": loan_to_income
    }])

    prediction = model.predict(data)[0]

    probabilities = model.predict_proba(data)[0]

    probability_dict = {
        cls: round(float(prob) * 100, 2)
        for cls, prob in zip(model.classes_, probabilities)
    }

    return {
        "risk_level": prediction,
        "probabilities": probability_dict
    }