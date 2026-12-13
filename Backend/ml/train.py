import pandas as pd
import joblib
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "processed_data" / "banking_risk_data.csv"

MODEL_DIR = BASE_DIR / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)


# Load Spark Processed Dataset
df = pd.read_csv(DATA_PATH)

print("Spark Processed Dataset Loaded:", df.shape)


# Features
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


# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))


# Random Forest Model
model = RandomForestClassifier(
    n_estimators=200,
    class_weight="balanced",
    random_state=42
)

# Training
model.fit(X_train, y_train)

print("\nMODEL TRAINING SUCCESSFUL")


# Save Model
MODEL_PATH = MODEL_DIR / "credit_risk_model_spark_processed.pkl"

joblib.dump(model, MODEL_PATH)

print("MODEL SAVED:", MODEL_PATH)


# Prediction
y_pred = model.predict(X_test)


# Model Evaluation
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))


# Confusion Matrix
labels = ["LOW", "MEDIUM", "HIGH"]

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=labels
)

print("\nConfusion Matrix:")
print(cm)


# Confusion Matrix Visualization
disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=labels
)

disp.plot()

plt.title("Banking Credit Risk Confusion Matrix")


# Save Graph
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

GRAPH_PATH = REPORT_DIR / "confusion_matrix.png"

plt.savefig(
    GRAPH_PATH,
    dpi=300,
    bbox_inches="tight"
)



print("\nConfusion Matrix Saved Successfully!")
print("Graph Location:", GRAPH_PATH)