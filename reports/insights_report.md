# Interview Insights Report
## E-commerce Sales Analytics | Superstore Dataset

> **Purpose:** This document is your complete interview preparation guide.
> Use it to confidently explain your project, methodology, findings, and
> business recommendations to any interviewer.

---

## The Business Problem

> **"Why are some products profitable while others generate losses?"**

A US retail company (Superstore) generates **$2.29M in revenue** but only **$286K in profit**
— a 12.47% overall margin. Management suspects aggressive discounting and poor category
management are the root causes. This project was built to prove or disprove that hypothesis
using a structured, data-driven approach.

---

## Project Methodology: Why Each Tool?

| Tool       | Role in This Project                                      | Why Used?                                                    |
|------------|-----------------------------------------------------------|--------------------------------------------------------------|
| **Python** | Data cleaning, feature engineering, EDA, chart generation | Automates repetitive data tasks; reproducible and auditable  |
| **SQL**    | Structured business queries on a relational database       | Industry standard for ad-hoc analysis and reporting          |
| **Power BI**| Executive dashboard and visual storytelling               | Non-technical stakeholders can interact with data visually   |

### The Analyst Workflow (Tell This as a Story)
```
Raw CSV (10,800 rows)
    |
    v
[Python ETL] --> Removed 1,310 bad rows --> 9,994 clean rows
    |
    v
[SQL Analysis] --> 10 targeted queries --> Business insights extracted
    |
    v
[Power BI Dashboard] --> 3-page executive report --> Stakeholder presentation
```

---

## Key Findings (Memorize These — Interviewers Will Ask)

### Finding 1: Discounts Above 30% Are Destroying Profit

| Discount Class   | Avg Discount | Total Profit   | Loss Rate |
|------------------|-------------|----------------|-----------|
| No Discount      | 0%          | +$320,987      | 0.6%      |
| Low (<=10%)      | 10%         | +$9,029        | 4.3%      |
| Medium (11-20%)  | 19.93%      | +$91,756       | 14.6%     |
| High (21-30%)    | 30%         | -$10,369       | **97.4%** |
| Very High (>30%) | 63.84%      | -$125,006      | **97.8%** |

**Business Insight:** When discount exceeds 30%, **97.8% of all orders lose money.**
The company is effectively paying customers to take products. Total loss from high discounts:
**$125,006** — nearly half of all profit earned elsewhere.

---

### Finding 2: Tables Sub-Category is a Loss Leader

| Sub-Category | Total Sales | Total Profit | Margin  |
|--------------|-------------|--------------|---------|
| Copiers      | $149,528    | +$55,618     | +37.2%  |
| Phones       | $330,007    | +$44,516     | +13.5%  |
| Accessories  | $167,380    | +$41,937     | +25.1%  |
| **Tables**   | $206,965    | **-$17,725** | **-8.6%** |
| **Bookcases**| $114,880    | **-$3,473**  | **-3.0%** |

**Business Insight:** Tables generate $207K in revenue but still loses $17.7K.
This is a pricing or cost structure problem — NOT a demand problem.
Recommendation: Either reprice Tables or discontinue heavily discounted SKUs.

---

### Finding 3: The West Region Leads, But Texas is the Biggest Drain

**Top 3 States by Profit:**
1. California — $76,381 profit (16.7% margin)
2. New York — $74,038 profit (23.8% margin)
3. Washington — $33,402 profit (24.1% margin)

**Top 3 Loss States:**
1. Texas — **-$25,729** loss (-15.1% margin)
2. Ohio — **-$16,971** loss (-21.7% margin)
3. Pennsylvania — **-$15,559** loss (-13.4% margin)

**Business Insight:** Texas has $170K in revenue but loses $25K.
Ohio and Pennsylvania combined lose $32K despite $194K in sales.
These states show high discount rates (30-32%) — confirming the discount problem is regional.

---

### Finding 4: Revenue is Growing, But Profit Growth is Slowing

| Year | Revenue   | Profit   | Margin |
|------|-----------|----------|--------|
| 2015 | $484,247  | $49,543  | 10.23% |
| 2016 | $470,532  | $61,618  | 13.10% |
| 2017 | $609,205  | $81,795  | 13.43% |
| 2018 | $733,215  | $93,439  | 12.74% |

**Business Insight:** Revenue grew 51% from 2015-2018, but profit margin
**dropped from 13.43% in 2017 to 12.74% in 2018** — suggesting increased
discounting is eroding gains from higher sales volume.

---

### Finding 5: Home Office Segment Has Highest Margins

| Segment     | Customers | Revenue     | Profit   | Margin  |
|-------------|-----------|-------------|----------|---------|
| Home Office | 148       | $429,653    | $60,298  | **14.03%** |
| Corporate   | 236       | $706,146    | $91,979  | 13.03%  |
| Consumer    | 409       | $1,161,401  | $134,119 | 11.55%  |

**Business Insight:** Despite being the smallest segment, Home Office has the
**highest margin (14.03%)** and lowest average discount. Targeting more
Home Office customers could improve overall profitability without more revenue.

---

## 3 Data-Driven Business Recommendations

### Recommendation 1: Implement a 20% Discount Cap Company-Wide
- **Evidence:** Orders with >30% discount have 97.8% loss rate
- **Impact:** Eliminating Very High discounts would recover ~$125,006 in annual losses
- **Action:** Enforce a hard cap of 20% in the CRM/pricing system for all categories

### Recommendation 2: Audit the Tables Sub-Category Pricing
- **Evidence:** Tables generate $207K revenue but -$17.7K profit (-8.6% margin)
- **Impact:** Fixing margin to even 0% would add $17.7K to bottom line
- **Action:** Audit supplier costs, minimum selling prices, and discount authority for Tables

### Recommendation 3: Reallocate Marketing Budget from Loss States to Top States
- **Evidence:** California + New York generate $150K profit; Texas alone loses $25K
- **Impact:** Shifting 20% of Texas budget to California would add ~$5K profit
- **Action:** Reduce promotional spend in Texas, Ohio, Pennsylvania; invest in expanding
  California and New York customer base

---

## Technical Skills Demonstrated (For Your Resume)

```
Python:
  - pandas    : Data ingestion, cleaning, transformation, feature engineering
  - numpy     : Numerical computations, vectorized operations
  - matplotlib: Custom publication-quality chart generation
  - seaborn   : Statistical visualization (correlation heatmap)

SQL (SQLite):
  - DDL       : CREATE TABLE, CREATE INDEX
  - Aggregations: SUM, AVG, COUNT, ROUND
  - Window functions (conceptual): GROUP BY, HAVING, ORDER BY
  - Conditional logic: CASE WHEN, CAST, DIVIDE
  - Subqueries: DISTINCT, nested aggregations

Power BI:
  - Data modeling  : Column type mapping, relationship setup
  - DAX measures   : SUM, DIVIDE, CALCULATE, PREVIOUSYEAR, FILTER
  - Visuals        : Card, Bar, Scatter, Map, Line, Donut, Table
  - Interactivity  : Slicers, drill-through, conditional formatting
  - Design         : Color theming, layout grids, executive storytelling
```

---

## Common Interview Questions & Answers

**Q: "Walk me through your project."**
> "I built an end-to-end sales analytics project using Python, SQL, and Power BI on the
> US Superstore dataset. I started with Python to clean 10,800 rows of raw data down to 9,994
> usable records. Then I used SQL to run 10 targeted business queries to answer why some
> products are profitable and others aren't. The biggest finding was that any discount
> above 30% results in a 97.8% probability of losing money on that order. I visualized
> everything in a 3-page Power BI executive dashboard."

**Q: "What was your most interesting finding?"**
> "The discount analysis. I classified discounts into five buckets and ran an SQL query
> showing the loss rate at each level. At the 'Very High' discount tier — above 30% —
> the loss rate is 97.8%. The company is generating $260K in sales from these orders
> but losing $125K in profit. It's essentially subsidizing customer purchases."

**Q: "Why did you use SQLite instead of PostgreSQL or MySQL?"**
> "For a portfolio project running locally, SQLite is perfect — zero configuration,
> no server needed, and the SQL syntax is nearly identical to production databases.
> In a real company setting, the same queries would run on PostgreSQL or Snowflake
> with minimal changes."

**Q: "How did you handle missing data?"**
> "The dataset had 806 rows where almost every column was null — likely data entry failures.
> I dropped rows missing Order Date, Sales, and Profit as these are non-imputable core fields.
> I also removed 504 exact duplicate rows. This reduced the dataset from 10,800 to 9,994
> rows — a 7.5% reduction that significantly improved data quality."

**Q: "What would you do differently with more time?"**
> "I would add a customer cohort analysis to track repeat purchase behaviour,
> build a profit forecast using time-series modeling in Python (Prophet or ARIMA),
> and add RLS (Row-Level Security) in Power BI so regional managers only see their data."
