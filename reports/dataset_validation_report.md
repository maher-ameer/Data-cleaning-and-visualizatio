# Dataset validation report

- Dataset: Retail Store Sales: Dirty for Data Cleaning (Kaggle)
- Rows: 12575
- Columns: 11
- Exact duplicate rows: 0
- Transaction date range: 2022-01-01 to 2025-01-18

## Missing values

| Column | Missing |
|---|---:|
| Transaction ID | 0 |
| Customer ID | 0 |
| Category | 0 |
| Item | 1213 |
| Price Per Unit | 609 |
| Quantity | 604 |
| Total Spent | 604 |
| Payment Method | 0 |
| Location | 0 |
| Transaction Date | 0 |
| Discount Applied | 4199 |

## Numeric summary

| Column | Valid | Missing/invalid | Negative | Min | Median | Mean | Max |
|---|---:|---:|---:|---:|---:|---:|---:|
| Price Per Unit | 11966 | 609 | 0 | 5 | 23 | 23.37 | 41 |
| Quantity | 11971 | 604 | 0 | 1 | 6 | 5.54 | 10 |
| Total Spent | 11971 | 604 | 0 | 5 | 108.5 | 129.65 | 410 |

## Sales by category

| Category | Total Spent |
|---|---:|
| Butchers | 208118.00 |
| Electric household essentials | 203813.50 |
| Beverages | 197047.50 |
| Furniture | 195310.00 |
| Food | 194812.00 |
| Computers and electric accessories | 190692.50 |
| Patisserie | 182165.50 |
| Milk Products | 180112.00 |

## Payment methods

| Payment Method | Transactions |
|---|---:|
| Cash | 4310 |
| Digital Wallet | 4144 |
| Credit Card | 4121 |

## Important limitation

These descriptive checks were computed directly from the source CSV. The Jupyter notebook has **not** been executed in a Python/Jupyter kernel here, so this report must not be represented as a successful notebook run. Run all notebook cells in Colab or Jupyter to generate the cleaned CSV, cleaning log, and plots.
