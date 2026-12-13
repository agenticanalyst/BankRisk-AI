import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)


# =====================================
# 1. PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "processed_data" / "banking_risk_data.csv"
MODEL_DIR = BASE_DIR / "models"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)


# =====================================
# 2. LOAD DATASET
# =====================================

df = pd.read_csv(DATA_PATH)

print("\nDataset Loaded:", df.shape)

features = [
    "age",
    "income",
    "credit_score",
    "loan_amount",
    "existing_debt",
    "employment_years",
    "previous_default",
    "debt_to_income",
    "loan_to_income"
]

X = df[features]
y = df["risk_level"]


# =====================================
# 3. TRAIN TEST SPLIT
# =====================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))


# =====================================
# 4. LOAD TRAINED MODELS
# =====================================

model_paths = {
    "Original Model": MODEL_DIR / "credit_risk_model.pkl",
    "Balanced Model": MODEL_DIR / "credit_risk_model_spark_processed.pkl",
    "Tuned Model": MODEL_DIR / "credit_risk_model_tuned.pkl"
}

models = {}

for model_label, model_path in model_paths.items():

    if not model_path.exists():
        raise FileNotFoundError(f"Model not found: {model_path}")

    models[model_label] = joblib.load(model_path)

    print(model_label, "Loaded Successfully")


# =====================================
# 5. MODEL PERFORMANCE COMPARISON
# =====================================

results = []

for model_label, current_model in models.items():

    predictions = current_model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(
        y_test,
        predictions,
        average="macro",
        zero_division=0
    )

    recall = recall_score(
        y_test,
        predictions,
        average="macro",
        zero_division=0
    )

    f1 = f1_score(
        y_test,
        predictions,
        average="macro",
        zero_division=0
    )

    results.append({
        "Model": model_label,
        "Accuracy": round(accuracy * 100, 2),
        "Precision": round(precision, 3),
        "Recall": round(recall, 3),
        "F1 Score": round(f1, 3)
    })

    print(f"\n{model_label} Classification Report:")

    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0
        )
    )


# =====================================
# 6. DISPLAY COMPARISON
# =====================================

results_df = pd.DataFrame(results)

print("\n====================================")
print("MODEL PERFORMANCE COMPARISON")
print("====================================")

print(results_df.to_string(index=False))


# =====================================
# 7. SAVE COMPARISON REPORT
# =====================================

REPORT_PATH = REPORT_DIR / "model_comparison.csv"

results_df.to_csv(REPORT_PATH, index=False)

print("\nComparison Report Saved:", REPORT_PATH)


# =====================================
# 8. SELECT BEST MODEL
# =====================================

best_row = results_df.sort_values(
    by="F1 Score",
    ascending=False
).iloc[0]

best_model_name = best_row["Model"]
best_f1_score = best_row["F1 Score"]
best_accuracy = best_row["Accuracy"]

print("\n====================================")
print("BEST MODEL SELECTION")
print("====================================")

print("Best Model:", best_model_name)
print("Best F1 Score:", best_f1_score)
print("Best Accuracy:", best_accuracy, "%")


# =====================================
# 9. COMPLETION
# =====================================

print("\nMODEL COMPARISON COMPLETED SUCCESSFULLY!")