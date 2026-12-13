from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score, classification_report

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "credit_risk_dataset.csv"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

# Independently recalculate risk score
recalculated_score = (
    (850 - df["credit_score"]) * 0.35
    + df["debt_to_income"] * 10
    + df["loan_to_income"] * 5
    + df["previous_default"] * 25
    - df["employment_years"] * 1.5
)

# Recreate labels using original thresholds
recalculated_labels = pd.cut(
    recalculated_score,
    bins=[-float("inf"), 80, 140, float("inf")],
    labels=["LOW", "MEDIUM", "HIGH"]
)

# Compare original and recalculated labels
comparison = pd.DataFrame({
    "Original_Label": df["risk_level"],
    "Recalculated_Label": recalculated_labels,
    "Risk_Score": recalculated_score
})

accuracy = accuracy_score(
    comparison["Original_Label"],
    comparison["Recalculated_Label"]
)

print("\n========== TARGET GENERATION AUDIT ==========")

print("Total Records:", len(df))

print("Label Consistency:",
      f"{accuracy * 100:.2f}%")

print("\nClassification Report:")

print(
    classification_report(
        comparison["Original_Label"],
        comparison["Recalculated_Label"],
        zero_division=0
    )
)

print("\nRisk Score Statistics:")

print(recalculated_score.describe())

print("\nOriginal Labels:")
print(df["risk_level"].value_counts())

print("\nRecalculated Labels:")
print(recalculated_labels.value_counts())

# Save audit report
report_path = REPORT_DIR / "target_audit.csv"

comparison.to_csv(report_path, index=False)

print("\nAudit Report Saved:", report_path)
print("\nTarget Audit Completed Successfully!")
