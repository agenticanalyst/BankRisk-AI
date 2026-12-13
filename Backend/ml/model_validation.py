from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_val_score
)
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    roc_auc_score
)


# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "processed_data" / "banking_risk_data.csv"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)


# ==========================================
# 2. LOAD DATASET
# ==========================================

print("\n========== MODEL VALIDATION ==========\n")

df = pd.read_csv(DATA_PATH)

print("Dataset Shape:", df.shape)


# ==========================================
# 3. SELECT FEATURES AND TARGET
# ==========================================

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

X = df[features].copy()
y = df["risk_level"].copy()

X = X.fillna(X.median())

print("\nFeatures:", features)
print("Target Classes:", sorted(y.unique()))


# ==========================================
# 4. TRAIN TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))


# ==========================================
# 5. CREATE MODEL
# ==========================================

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)


# ==========================================
# 6. STRATIFIED CROSS VALIDATION
# ==========================================

print("\n========== CROSS VALIDATION ==========")

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

cv_scores = cross_val_score(
    model,
    X_train,
    y_train,
    cv=cv,
    scoring="f1_macro",
    n_jobs=-1
)

print("Fold F1 Scores:", cv_scores)
print(f"Mean F1 Score: {cv_scores.mean():.4f}")
print(f"Standard Deviation: {cv_scores.std():.4f}")


# ==========================================
# 7. TRAIN MODEL
# ==========================================

model.fit(X_train, y_train)

predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)


# ==========================================
# 8. PERFORMANCE METRICS
# ==========================================

print("\n========== MODEL PERFORMANCE ==========")

accuracy = accuracy_score(y_test, predictions)

print(f"Accuracy: {accuracy * 100:.2f}%")

print("\nClassification Report:")

report = classification_report(
    y_test,
    predictions,
    output_dict=True,
    zero_division=0
)

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)


# ==========================================
# 9. ROC AUC SCORE
# ==========================================

print("\n========== ROC AUC ANALYSIS ==========")

auc_score = roc_auc_score(
    y_test,
    probabilities,
    labels=model.classes_,
    multi_class="ovr",
    average="macro"
)

print(f"Macro ROC-AUC (OVR): {auc_score:.4f}")


# ==========================================
# 10. CONFUSION MATRIX
# ==========================================

print("\n========== CONFUSION MATRIX ==========")

cm = confusion_matrix(
    y_test,
    predictions,
    labels=model.classes_
)

print(cm)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=model.classes_
)

display.plot()

plt.title("Credit Risk Model Confusion Matrix")
plt.tight_layout()

confusion_path = REPORT_DIR / "validation_confusion_matrix.png"

plt.savefig(confusion_path, dpi=300)
plt.close()

print("Confusion Matrix Saved:", confusion_path)


# ==========================================
# 11. SAVE REPORTS
# ==========================================

report_df = pd.DataFrame(report).transpose()

report_path = REPORT_DIR / "validation_classification_report.csv"

report_df.to_csv(report_path)

summary = pd.DataFrame({
    "Metric": [
        "Accuracy",
        "Mean Cross Validation F1",
        "Cross Validation Std",
        "Macro ROC-AUC OVR"
    ],
    "Score": [
        accuracy,
        cv_scores.mean(),
        cv_scores.std(),
        auc_score
    ]
})

summary_path = REPORT_DIR / "model_validation_summary.csv"

summary.to_csv(summary_path, index=False)


# ==========================================
# 12. FINAL OUTPUT
# ==========================================

print("\n========== VALIDATION COMPLETED ==========")

print("Accuracy:", round(accuracy, 4))
print("Cross Validation F1:", round(cv_scores.mean(), 4))
print("ROC-AUC:", round(auc_score, 4))

print("\nReports Saved:")
print(report_path)
print(summary_path)
print(confusion_path)

print("\nModel Validation Completed Successfully!")