# Retail Store Sales — Cleaning Results

## Dataset
- Rows before cleaning: 12575
- Rows after cleaning: 12575
- Columns: 11
- Exact duplicate rows removed: 0
- Missing Total Spent values recalculated: 0
- Missing Discount Applied values labelled Unknown: 4199

## Cleaning decisions
- **Remove exact duplicate rows:** 0 rows. Only exact full-row duplicates removed.
- **Convert Price Per Unit to numeric:** 0 rows. Unparseable values converted to missing.
- **Convert Quantity to numeric:** 0 rows. Unparseable values converted to missing.
- **Convert Total Spent to numeric:** 0 rows. Unparseable values converted to missing.
- **Recalculate missing Total Spent:** 0 rows. Only when price and quantity are present and non-negative.
- **Label missing Discount Applied:** 4199 rows. Missing categorical values labelled Unknown, not guessed.

Missing Item values were preserved because the dataset does not provide enough evidence to reconstruct product names. Potential outliers were flagged, not deleted.

## Missing values after cleaning
| Column | Missing | Percent |
|---|---:|---:|
| Transaction ID | 0 | 0.00% |
| Customer ID | 0 | 0.00% |
| Category | 0 | 0.00% |
| Item | 1213 | 9.65% |
| Price Per Unit | 609 | 4.84% |
| Quantity | 604 | 4.80% |
| Total Spent | 604 | 4.80% |
| Payment Method | 0 | 0.00% |
| Location | 0 | 0.00% |
| Transaction Date | 0 | 0.00% |
| Discount Applied | 0 | 0.00% |

## Numeric quality and IQR outliers
| Column | Valid | Median | Mean | Lower bound | Upper bound | Outliers |
|---|---:|---:|---:|---:|---:|---:|
| Price Per Unit | 11966 | 23.00 | 23.37 | -15.25 | 62.75 | 0 |
| Quantity | 11971 | 6.00 | 5.54 | -4.50 | 15.50 | 0 |
| Total Spent | 11971 | 108.50 | 129.65 | -160.50 | 403.50 | 60 |

## Sales by category
| Category | Recorded sales |
|---|---:|
| Butchers | 208118.00 |
| Electric household essentials | 203813.50 |
| Beverages | 197047.50 |
| Furniture | 195310.00 |
| Food | 194812.00 |
| Computers and electric accessories | 190692.50 |
| Patisserie | 182165.50 |
| Milk Products | 180112.00 |

## Transactions by payment method
| Payment method | Transactions |
|---|---:|
| Cash | 4310 |
| Digital Wallet | 4144 |
| Credit Card | 4121 |

## Key figures
- Total recorded sales after permitted recalculation: **1552071.00**
- Average recorded spend per row: **123.43**

## Reproducibility
These outputs were computed directly from the repository CSV using deterministic parsing and cleaning rules. The notebook file itself has not been executed inside a Jupyter kernel in this environment; run it in Colab/Jupyter to generate native notebook outputs.