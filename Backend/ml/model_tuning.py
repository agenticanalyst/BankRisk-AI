import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "processed_data" / "banking_risk_data.csv"
MODEL_DIR = BASE_DIR / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

print("Dataset Loaded:", df.shape)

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

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))

# Hyperparameter grid
param_grid = {
    "n_estimators": [100, 200],
    "max_depth": [10, None],
    "min_samples_split": [2, 5],
    "min_samples_leaf": [1],
    "class_weight": ["balanced"]
}

# Base model
rf = RandomForestClassifier(
    random_state=42,
    n_jobs=-1
)

# GridSearchCV
grid_search = GridSearchCV(
    estimator=rf,
    param_grid=param_grid,
    cv=3,
    scoring="f1_macro",
    n_jobs=-1,
    verbose=1
)

print("\nStarting Hyperparameter Tuning...")

grid_search.fit(X_train, y_train)

# Best model
best_model = grid_search.best_estimator_

print("\nBEST PARAMETERS:")
print(grid_search.best_params_)

print("\nBEST CROSS VALIDATION F1 SCORE:")
print(grid_search.best_score_)

# Save tuned model separately
MODEL_PATH = MODEL_DIR / "credit_risk_model_tuned.pkl"

joblib.dump(best_model, MODEL_PATH)

print("\nTUNED MODEL SAVED:", MODEL_PATH)

# Evaluation
y_pred = best_model.predict(X_test)

print("\nTUNED MODEL ACCURACY:")
print(accuracy_score(y_test, y_pred) * 100)

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, y_pred))

print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_test, y_pred, labels=["LOW", "MEDIUM", "HIGH"]))