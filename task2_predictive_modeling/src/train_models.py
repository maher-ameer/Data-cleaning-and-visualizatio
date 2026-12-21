# Predictive Modeling Using Machine Learning
# Binary classification: predict malignant vs benign breast tumors.
# Educational dataset only; not a medical diagnostic tool.

from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_auc_score, roc_curve
)

RANDOM_STATE = 42
OUTPUT = Path("outputs")
FIGURES = OUTPUT / "figures"
FIGURES.mkdir(parents=True, exist_ok=True)
sns.set_theme(style="whitegrid")

# In sklearn's original target: 0 = malignant, 1 = benign.
# We explicitly define malignant as the positive class (1).
dataset = load_breast_cancer(as_frame=True)
X = dataset.data
y = (dataset.target == 0).astype(int)
class_names = ["Benign", "Malignant"]

print("Dataset shape:", X.shape)
print("Class counts:", pd.Series(y.map({0: "Benign", 1: "Malignant"})).value_counts().to_dict())
print("Features:", X.shape[1])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=RANDOM_STATE, stratify=y
)

models = {
    "Logistic Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=5000, random_state=RANDOM_STATE))
    ]),
    "Decision Tree": DecisionTreeClassifier(
        max_depth=5, random_state=RANDOM_STATE
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=300, max_features="sqrt", random_state=RANDOM_STATE,
        class_weight="balanced", n_jobs=-1
    )
}

rows, predictions, probabilities = [], {}, {}
for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    prob = model.predict_proba(X_test)[:, 1]
    predictions[name], probabilities[name] = pred, prob
    rows.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, pred),
        "Precision (Malignant)": precision_score(y_test, pred, zero_division=0),
        "Recall (Malignant)": recall_score(y_test, pred, zero_division=0),
        "F1 (Malignant)": f1_score(y_test, pred, zero_division=0),
        "ROC-AUC": roc_auc_score(y_test, prob)
    })

results = pd.DataFrame(rows).sort_values("ROC-AUC", ascending=False)
print("\nModel comparison:")
print(results.to_string(index=False, float_format=lambda x: f"{x:.4f}"))
results.to_csv(OUTPUT / "model_comparison.csv", index=False)

# Confusion matrices: actual vs predicted, malignant is the positive class.
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for ax, name in zip(axes, models):
    cm = confusion_matrix(y_test, predictions[name], labels=[0, 1])
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", cbar=False,
                xticklabels=["Benign", "Malignant"],
                yticklabels=["Benign", "Malignant"], ax=ax)
    ax.set_title(name)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")
fig.suptitle("Confusion Matrices (Malignant is positive class)")
fig.tight_layout()
fig.savefig(FIGURES / "confusion_matrices.png", dpi=160, bbox_inches="tight")
plt.show()

# ROC curves.
fig, ax = plt.subplots(figsize=(8, 6))
for name in models:
    fpr, tpr, _ = roc_curve(y_test, probabilities[name])
    auc = roc_auc_score(y_test, probabilities[name])
    ax.plot(fpr, tpr, label=f"{name} (AUC = {auc:.3f})")
ax.plot([0, 1], [0, 1], linestyle="--", color="gray", label="Random baseline")
ax.set(title="ROC Curves", xlabel="False Positive Rate", ylabel="True Positive Rate")
ax.legend()
fig.tight_layout()
fig.savefig(FIGURES / "roc_curves.png", dpi=160, bbox_inches="tight")
plt.show()

# Feature importance for Random Forest.
rf = models["Random Forest"]
importance = pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False).head(12)
fig, ax = plt.subplots(figsize=(9, 6))
sns.barplot(x=importance.values, y=importance.index, ax=ax)
ax.set(title="Top 12 Random Forest Feature Importances", xlabel="Importance", ylabel="Feature")
fig.tight_layout()
fig.savefig(FIGURES / "random_forest_feature_importance.png", dpi=160, bbox_inches="tight")
plt.show()

best_name = results.iloc[0]["Model"]
summary = {
    "dataset": "Breast Cancer Wisconsin (Diagnostic), scikit-learn built-in dataset",
    "samples": int(X.shape[0]),
    "features": int(X.shape[1]),
    "test_size": 0.20,
    "random_state": RANDOM_STATE,
    "positive_class": "Malignant",
    "best_model_by_roc_auc": best_name,
    "metrics": results.round(6).to_dict(orient="records"),
    "note": "Educational classification exercise only; not a medical diagnostic tool."
}
(OUTPUT / "results_summary.json").write_text(json.dumps(summary, indent=2))
print("\nBest model by ROC-AUC:", best_name)
print("Saved outputs to:", OUTPUT.resolve())
