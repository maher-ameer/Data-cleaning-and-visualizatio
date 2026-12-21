# Task 2 — Predictive Modeling Using Machine Learning

## Objective
Build supervised machine-learning models that predict whether a breast tumor measurement record is **benign** or **malignant**, then compare their performance.

## Dataset
**Breast Cancer Wisconsin (Diagnostic)**, provided by scikit-learn's `load_breast_cancer` function. It contains 569 samples and 30 numeric features. No separate dataset download is required.

- Source documentation: https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html
- Original dataset: Wisconsin Diagnostic Breast Cancer (WDBC).
- Target mapping in this project: benign = 0, malignant = 1 (positive class).

## Models
1. Logistic Regression (with StandardScaler inside a Pipeline)
2. Decision Tree (max_depth=5)
3. Random Forest (300 trees)

## Workflow
1. Load and inspect the dataset.
2. Split into 80% training and 20% testing using stratification and random_state=42.
3. Train all three classifiers.
4. Evaluate Accuracy, Precision, Recall, F1-score, and ROC-AUC.
5. Plot confusion matrices and ROC curves.
6. Plot the top 12 Random Forest feature importances.
7. Save metrics and figures in `outputs/`.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook
```
Open `notebooks/Predictive_Modeling_Machine_Learning.ipynb` and run all cells.

Alternatively run the script:
```bash
python src/train_models.py
```

## Evaluation notes
- **Precision (Malignant):** among records predicted malignant, the fraction actually malignant.
- **Recall (Malignant):** among truly malignant records, the fraction detected by the model.
- **F1 (Malignant):** harmonic mean of malignant precision and recall.
- **ROC-AUC:** ability to rank malignant records above benign records across thresholds.
- Confusion matrices use Benign and Malignant labels; malignant is the positive class.

## Disclaimer
This is an educational machine-learning exercise using a public benchmark dataset. It is **not** a medical device, clinical decision tool, or substitute for professional diagnosis.

## Files
- `notebooks/Predictive_Modeling_Machine_Learning.ipynb`
- `src/train_models.py`
- `outputs/` (generated metrics and plots)
