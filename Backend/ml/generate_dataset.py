import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(42)

n = 1000

data = pd.DataFrame({
    "age": np.random.randint(21, 60, n),
    "income": np.random.randint(20000, 150000, n),
    "credit_score": np.random.randint(300, 850, n),
    "loan_amount": np.random.randint(50000, 1500000, n),
    "existing_debt": np.random.randint(0, 800000, n),
    "employment_years": np.random.randint(0, 20, n),
    "previous_default": np.random.choice(
        [0, 1], n, p=[0.8, 0.2]
    )
})

# Feature engineering
data["debt_to_income"] = (
    data["existing_debt"] / data["income"]
)

data["loan_to_income"] = (
    data["loan_amount"] / data["income"]
)

# Risk score for prototype label generation
risk_score = (
    (850 - data["credit_score"]) * 0.35
    + data["debt_to_income"] * 10
    + data["loan_to_income"] * 5
    + data["previous_default"] * 25
    - data["employment_years"] * 1.5
)

# Convert score into risk category
data["risk_level"] = pd.cut(
    risk_score,
    bins=[-np.inf, 80, 140, np.inf],
    labels=["LOW", "MEDIUM", "HIGH"]
)

# Save dataset safely
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(exist_ok=True)

data.to_csv(DATA_DIR / "credit_risk_dataset.csv", index=False)

print("DATASET CREATED SUCCESSFULLY")
print(f"Total records: {len(data)}")
print(data.head())

print("\nRisk distribution:")
print(data["risk_level"].value_counts())