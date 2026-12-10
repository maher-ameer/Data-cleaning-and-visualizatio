# Retail Store Sales — Data Cleaning & Visualization

A reproducible Python project for cleaning and exploring retail transaction data. The workflow uses **Pandas, NumPy, Matplotlib, and Seaborn**.

## Project structure

```text
.
├── notebooks/
│   └── Retail_Store_Sales_Data_Cleaning_Visualization.ipynb
├── data/
│   ├── raw/          # Place the original CSV here (not committed)
│   └── processed/    # Cleaned CSV and quality reports (not committed)
├── reports/
│   └── figures/      # Exported charts (not committed)
├── requirements.txt
└── README.md
```

## Dataset

The source dataset is intentionally **not included** in this repository. Add your own `retail_store_sales.csv` to `data/raw/`, or upload a CSV/ZIP when running the notebook in Google Colab.

The project was prepared around these expected fields:

`Transaction ID`, `Customer ID`, `Category`, `Item`, `Price Per Unit`, `Quantity`, `Total Spent`, `Payment Method`, `Location`, `Transaction Date`, `Discount Applied`.

The notebook checks the actual columns after loading; verify them before interpreting results.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook
```

Open `notebooks/Retail_Store_Sales_Data_Cleaning_Visualization.ipynb` and run all cells.

## Cleaning principles

- Remove exact duplicate rows only.
- Trim surrounding whitespace in text columns.
- Convert numeric fields and parse transaction dates.
- Recalculate missing `Total Spent` only when price and quantity are available and valid.
- Keep missing discount information as `Unknown`; do not assume it means `False`.
- Do not fabricate missing identifiers or descriptive values.
- Flag IQR outliers for review instead of automatically deleting potentially valid transactions.

## Generated outputs

The notebook saves the cleaned dataset, cleaning log, missing-value report, and outlier report in `data/processed/`.

## Reproducibility note

The raw CSV was not available during repository preparation, so no dataset-specific results are claimed here. Run the notebook against the original data, inspect the reports, and save the executed notebook before submitting the project.
