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


class WhatIfInput(BaseModel):
    age: int
    income: float
    credit_score: int
    loan_amount: float
    existing_debt: float
    employment_years: float
    previous_default: int


def predict_customer(data: WhatIfInput):

    debt_to_income = data.existing_debt / data.income
    loan_to_income = data.loan_amount / data.income

    dataframe = pd.DataFrame([{
        "age": data.age,
        "income": data.income,
        "credit_score": data.credit_score,
        "loan_amount": data.loan_amount,
        "existing_debt": data.existing_debt,
        "employment_years": data.employment_years,
        "previous_default": data.previous_default,
        "debt_to_income": debt_to_income,
        "loan_to_income": loan_to_income
    }])

    prediction = model.predict(dataframe)[0]

    probabilities = model.predict_proba(dataframe)[0]

    probability_dict = {
        str(cls): round(float(prob) * 100, 2)
        for cls, prob in zip(model.classes_, probabilities)
    }

    return prediction, probability_dict


@router.post("/what-if")
def what_if_simulation(data: WhatIfInput):

    prediction, probabilities = predict_customer(data)

    highest_probability = max(probabilities.values())

    return {
        "simulation": "What-If Analysis",
        "risk_level": prediction,
        "risk_probability": highest_probability,
        "probabilities": probabilities,
        "input_used": {
            "credit_score": data.credit_score,
            "income": data.income,
            "loan_amount": data.loan_amount,
            "existing_debt": data.existing_debt,
            "employment_years": data.employment_years
        }
    }