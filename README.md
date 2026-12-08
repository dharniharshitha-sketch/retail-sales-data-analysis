# Retail Sales Data Cleaning & Exploratory Analysis

An end-to-end Python data analysis pipeline that cleans raw transactional data, handles anomalies, computes core business KPIs, and generates visual reports.

## Key Steps Demonstrated
- **Data Cleaning:** Removed duplicate `Order_ID` records, corrected negative unit entry errors, and imputed missing `Unit_Price` values using category-level medians.
- **Feature Engineering:** Calculated order-level `Revenue` and aggregated performance across product categories and sales regions.
- **Reporting:** Automated export of `cleaned_sales_data.csv` and `revenue_by_category.png`.

## Tech Stack
- Python 3
- Pandas (Data manipulation & aggregation)
- Matplotlib (Data visualization)

## How to Run
1. Install dependencies: `pip install pandas matplotlib`
2. Run the script: `python analysis.py`