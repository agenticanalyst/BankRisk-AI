from pathlib import Path

import pandas as pd
import numpy as np

from sklearn.feature_selection import mutual_info_classif
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score


# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_PATH = BASE_DIR / "data" / "credit_risk_dataset.csv"
PROCESSED_PATH = BASE_DIR / "processed_data" / "banking_risk_data.csv"


# ==========================================
# 2. LOAD DATASETS
# ==========================================

print("\n========== FEATURE ANALYSIS ==========\n")

raw_df = pd.read_csv(RAW_PATH)
processed_df = pd.read_csv(PROCESSED_PATH)

print("Raw Dataset Shape:", raw_df.shape)
print("Processed Dataset Shape:", processed_df.shape)


# ==========================================
# 3. CHECK TARGET DISTRIBUTION
# ==========================================

print("\n========== RAW TARGET DISTRIBUTION ==========")

print(raw_df["risk_level"].value_counts(normalize=True) * 100)

print("\n========== PROCESSED TARGET DISTRIBUTION ==========")

print(processed_df["risk_level"].value_counts(normalize=True) * 100)


# ==========================================
# 4. CHECK DATA DIFFERENCES
# ==========================================

print("\n========== DATA COMPARISON ==========")

common_columns = [
    col for col in raw_df.columns
    if col in processed_df.columns
]

for col in common_columns:

    if col == "risk_level":
        continue

    if pd.api.types.is_numeric_dtype(raw_df[col]):

        raw_mean = raw_df[col].mean()
        processed_mean = processed_df[col].mean()

        difference = abs(raw_mean - processed_mean)

        print(
            f"{col}: Raw Mean={raw_mean:.2f}, "
            f"Processed Mean={processed_mean:.2f}, "
            f"Difference={difference:.2f}"
        )


# ==========================================
# 5. FEATURE IMPORTANCE
# ==========================================

print("\n========== FEATURE IMPORTANCE ==========")

target = "risk_level"

exclude_columns = [
    "risk_level",
    "credit_score_category",
    "employment_stability",
    "default_history",
    "financial_risk_indicator"
]

feature_columns = [
    col for col in processed_df.columns
    if col not in exclude_columns
    and pd.api.types.is_numeric_dtype(processed_df[col])
]

X = processed_df[feature_columns].copy()
y = processed_df[target].copy()

encoder = LabelEncoder()
y_encoded = encoder.fit_transform(y)

X = X.fillna(X.median())

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)

model.fit(X, y_encoded)

importance_df = pd.DataFrame({
    "Feature": feature_columns,
    "Importance": model.feature_importances_
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

print(importance_df.to_string(index=False))


# ==========================================
# 6. MUTUAL INFORMATION
# ==========================================

print("\n========== MUTUAL INFORMATION ==========")

mi_scores = mutual_info_classif(
    X,
    y_encoded,
    random_state=42
)

mi_df = pd.DataFrame({
    "Feature": feature_columns,
    "MI Score": mi_scores
})

mi_df = mi_df.sort_values(
    by="MI Score",
    ascending=False
)

print(mi_df.to_string(index=False))


# ==========================================
# 7. CHECK MODEL PERFORMANCE
# ==========================================

print("\n========== MODEL PERFORMANCE CHECK ==========")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.20,
    random_state=42,
    stratify=y_encoded
)

check_model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)

check_model.fit(X_train, y_train)

predictions = check_model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

f1 = f1_score(
    y_test,
    predictions,
    average="macro"
)

print(f"Accuracy: {accuracy * 100:.2f}%")
print(f"Macro F1 Score: {f1:.3f}")


# ==========================================
# 8. SAVE FEATURE REPORT
# ==========================================

REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)

importance_path = REPORT_DIR / "feature_importance.csv"
mi_path = REPORT_DIR / "mutual_information.csv"

importance_df.to_csv(importance_path, index=False)
mi_df.to_csv(mi_path, index=False)

print("\n========== REPORTS SAVED ==========")
print("Feature Importance:", importance_path)
print("Mutual Information:", mi_path)

print("\nFeature Analysis Completed Successfully!")
