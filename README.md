# E-commerce Sales Analytics
### Superstore Dataset | Python · SQL · Power BI

> **Business Problem:** *"Why are some products profitable while others generate losses?"*
> An end-to-end data analytics portfolio project using the classic US Superstore Sales dataset.

---

## Project Overview

This project demonstrates a complete, professional data analyst workflow — from raw data
ingestion and cleaning, through SQL-based business analysis, to an executive Power BI dashboard.
It was built to answer a single, focused business question using real-world tools and techniques.

| Metric          | Value         |
|-----------------|---------------|
| Dataset         | US Superstore Sales (9,994 orders) |
| Date Range      | January 2015 – December 2018 |
| Total Revenue   | $2,297,200    |
| Total Profit    | $286,397      |
| Profit Margin   | 12.47%        |
| Tools Used      | Python, SQL (SQLite), Power BI |

---

## Tech Stack

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-SQLite-lightgrey?logo=sqlite&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Wrangling-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c)
![Seaborn](https://img.shields.io/badge/Seaborn-Statistical%20Plots-4c72b0)

---

## Project Structure

```
dataanalytics/
├── data/
│   ├── raw/
│   │   └── superstore.csv              # Original Kaggle dataset (10,800 rows)
│   └── processed/
│       └── superstore_clean.csv        # Cleaned dataset (9,994 rows, 29 cols)
│
├── python/
│   ├── clean_data.py                   # Phase 2: ETL pipeline & feature engineering
│   └── analytics.py                    # Phase 2: EDA charts & business insights
│
├── sql/
│   ├── database_setup.sql              # Phase 3: SQLite schema & indexes
│   ├── business_queries.sql            # Phase 3: 10 structured business queries
│   └── run_queries.py                  # Phase 3: Python-SQLite query runner
│
├── powerbi/
│   ├── design_spec.md                  # Phase 4: Dashboard layout & DAX measures
│   ├── export_powerbi.py               # Phase 4: Power BI data export script
│   └── powerbi_source.csv              # Phase 4: Optimized dataset for Power BI
│
├── reports/
│   ├── insights_report.md              # Phase 5: Interview guide & business findings
│   ├── sql_results.txt                 # Phase 3: All SQL query results (exported)
│   └── charts/                         # Phase 2: 6 Python-generated analysis charts
│       ├── 01_profit_by_category.png
│       ├── 02_sales_profit_by_subcategory.png
│       ├── 03_discount_vs_profit.png
│       ├── 04_correlation_heatmap.png
│       ├── 05_monthly_profit_trend.png
│       └── 06_profit_by_region.png
│
└── README.md
```

---

## How to Run This Project

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn
```

### Step 1 — Data Cleaning & ETL
```bash
python python/clean_data.py
```
Cleans the raw dataset and outputs `data/processed/superstore_clean.csv`

### Step 2 — Exploratory Analysis & Charts
```bash
python python/analytics.py
```
Generates 6 professional charts saved to `reports/charts/`

### Step 3 — SQL Analytics
```bash
python sql/run_queries.py
```
Runs 10 business queries against SQLite and exports results to `reports/sql_results.txt`

### Step 4 — Power BI Export
```bash
python powerbi/export_powerbi.py
```
Exports `powerbi/powerbi_source.csv` — import this file into Power BI Desktop

---

## Key Findings

### 1. Discounts Above 30% Have a 97.8% Loss Rate

| Discount Class   | Total Profit   | Loss Rate  |
|------------------|----------------|------------|
| No Discount      | +$320,987      | 0.6%       |
| Medium (11-20%)  | +$91,756       | 14.6%      |
| High (21-30%)    | -$10,369       | **97.4%**  |
| Very High (>30%) | -$125,006      | **97.8%**  |

### 2. Tables Sub-Category Loses $17,725 Despite $207K Revenue

### 3. West Region is Most Profitable — Texas is the Biggest Drain
- **California:** +$76,381 profit
- **Texas:** -$25,729 loss

### 4. Revenue Grew 51% (2015–2018) but Margin is Declining

---

## Business Recommendations

| # | Recommendation                              | Expected Impact               |
|---|---------------------------------------------|-------------------------------|
| 1 | Cap all discounts at 20% company-wide       | Recover ~$125K in annual loss |
| 2 | Audit Tables sub-category pricing           | Add ~$17.7K to bottom line    |
| 3 | Shift marketing budget from Texas to CA/NY  | Improve regional ROI          |

---

## Analysis Charts

### Profit by Category
![Profit by Category](reports/charts/01_profit_by_category.png)

### Sales vs Profit by Sub-Category
![Sub-Category Analysis](reports/charts/02_sales_profit_by_subcategory.png)

### Discount vs Profit — The Loss Zone
![Discount vs Profit](reports/charts/03_discount_vs_profit.png)

### Correlation Heatmap
![Correlation Heatmap](reports/charts/04_correlation_heatmap.png)

### Monthly Profit Trend
![Monthly Trend](reports/charts/05_monthly_profit_trend.png)

### Sales vs Profit by Region
![Regional Analysis](reports/charts/06_profit_by_region.png)

---

## Power BI Dashboard

Open `powerbi/design_spec.md` for the complete:
- 3-page dashboard layout blueprints
- Color palette (hex codes)
- 14 copy-paste DAX measures
- Slicer configuration
- Formatting best practices
- Interview talking script

---

## About This Project

This project was built as a **Data Analyst Portfolio Project** demonstrating:

- **ETL & Data Cleaning** with Python pandas
- **Exploratory Data Analysis** with matplotlib & seaborn
- **Relational Database Design** with SQL
- **Business Intelligence** with Power BI DAX
- **Storytelling with Data** — translating numbers into business decisions

---

*Dataset Source: Kaggle US Superstore Sales Dataset*
*Tools: Python 3.10+, SQLite, Power BI Desktop*
