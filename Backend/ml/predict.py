import joblib
import pandas as pd
from pathlib import Path


# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent

# Model path
MODEL_PATH = BASE_DIR / "models" / "credit_risk_model.pkl"

# Check model exists
if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model file not found: {MODEL_PATH}"
    )

# Load trained model
model = joblib.load(MODEL_PATH)

print("MODEL LOADED SUCCESSFULLY")


def predict_risk(
    age,
    income,
    credit_score,
    loan_amount,
    existing_debt,
    employment_years,
    previous_default
):

    # Input validation
    if income <= 0:
        raise ValueError("Income must be greater than zero")

    # Feature engineering
    debt_to_income = existing_debt / income
    loan_to_income = loan_amount / income

    # Create input DataFrame
    customer = pd.DataFrame([{
        "age": age,
        "income": income,
        "credit_score": credit_score,
        "loan_amount": loan_amount,
        "existing_debt": existing_debt,
        "employment_years": employment_years,
        "previous_default": previous_default,
        "debt_to_income": debt_to_income,
        "loan_to_income": loan_to_income
    }])

    # Prediction
    prediction = model.predict(customer)[0]

    # Probability
    probabilities = model.predict_proba(customer)[0]

    probability_dict = {
        str(label): float(probability)
        for label, probability in zip(
            model.classes_,
            probabilities
        )
    }

    return prediction, probability_dict


# Test customer
if __name__ == "__main__":

    risk, probabilities = predict_risk(
        age=35,
        income=60000,
        credit_score=680,
        loan_amount=500000,
        existing_debt=100000,
        employment_years=5,
        previous_default=0
    )

    print("\nRISK PREDICTION")
    print("----------------")
    print("Risk Level:", risk)
    print("Probabilities:", probabilities)