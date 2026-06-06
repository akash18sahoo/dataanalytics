"""
================================================
 Superstore Sales Analytics - Phase 3: SQL Runner
================================================
Script  : run_queries.py
Purpose : Load cleaned CSV into a local SQLite database,
          execute all 10 business queries, print results
          to console, and export results to reports/sql_results.txt

Run     : python sql/run_queries.py
Output  : data/superstore.db  (SQLite database file)
          reports/sql_results.txt (Query results export)
"""

import sqlite3
import pandas as pd
import os

# ─────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────
DB_PATH      = "data/superstore.db"
CSV_PATH     = "data/processed/superstore_clean.csv"
RESULTS_PATH = "reports/sql_results.txt"

os.makedirs("reports", exist_ok=True)

# ─────────────────────────────────────────────
# BUSINESS QUERIES DICTIONARY
# ─────────────────────────────────────────────
QUERIES = {
    "Q1 - OVERALL KPI SUMMARY": """
        SELECT
            COUNT(DISTINCT order_id)                                          AS total_orders,
            COUNT(DISTINCT customer_id)                                       AS total_customers,
            ROUND(SUM(sales), 2)                                              AS total_revenue,
            ROUND(SUM(profit), 2)                                             AS total_profit,
            ROUND(SUM(profit) / SUM(sales) * 100, 2)                          AS overall_margin_pct,
            ROUND(AVG(discount) * 100, 2)                                     AS avg_discount_pct,
            SUM(CASE WHEN is_profitable = 'Yes' THEN 1 ELSE 0 END)            AS profitable_orders,
            SUM(CASE WHEN is_profitable = 'No'  THEN 1 ELSE 0 END)            AS loss_orders
        FROM superstore
    """,

    "Q2 - TOP 10 PROFITABLE PRODUCTS": """
        SELECT
            product_name,
            sub_category,
            category,
            ROUND(SUM(sales), 2)                     AS total_sales,
            ROUND(SUM(profit), 2)                    AS total_profit,
            ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct,
            SUM(quantity)                            AS units_sold
        FROM superstore
        GROUP BY product_id, product_name, sub_category, category
        ORDER BY total_profit DESC
        LIMIT 10
    """,

    "Q3 - TOP 10 LOSS-MAKING PRODUCTS": """
        SELECT
            product_name,
            sub_category,
            category,
            ROUND(SUM(sales), 2)                     AS total_sales,
            ROUND(SUM(profit), 2)                    AS total_profit,
            ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct,
            ROUND(AVG(discount) * 100, 2)            AS avg_discount_pct
        FROM superstore
        GROUP BY product_id, product_name, sub_category, category
        ORDER BY total_profit ASC
        LIMIT 10
    """,

    "Q4 - CATEGORY AND SUB-CATEGORY PERFORMANCE": """
        SELECT
            category,
            sub_category,
            ROUND(SUM(sales), 2)                                              AS total_sales,
            ROUND(SUM(profit), 2)                                             AS total_profit,
            ROUND(SUM(profit) / SUM(sales) * 100, 2)                          AS profit_margin_pct,
            ROUND(AVG(discount) * 100, 2)                                     AS avg_discount_pct,
            COUNT(*)                                                          AS total_orders,
            SUM(CASE WHEN is_profitable = 'No' THEN 1 ELSE 0 END)             AS loss_orders
        FROM superstore
        GROUP BY category, sub_category
        ORDER BY category, total_profit DESC
    """,

    "Q5 - REGIONAL PERFORMANCE BY STATE": """
        SELECT
            region,
            state,
            ROUND(SUM(sales), 2)                     AS total_sales,
            ROUND(SUM(profit), 2)                    AS total_profit,
            ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct,
            COUNT(DISTINCT customer_id)              AS unique_customers,
            ROUND(AVG(discount) * 100, 2)            AS avg_discount_pct
        FROM superstore
        GROUP BY region, state
        ORDER BY region, total_profit DESC
    """,

    "Q6 - DISCOUNT THRESHOLD ANALYSIS": """
        SELECT
            discount_class,
            ROUND(AVG(discount) * 100, 2)                                     AS avg_discount_pct,
            COUNT(*)                                                          AS total_orders,
            ROUND(SUM(sales), 2)                                              AS total_sales,
            ROUND(SUM(profit), 2)                                             AS total_profit,
            ROUND(SUM(profit) / SUM(sales) * 100, 2)                          AS avg_profit_margin_pct,
            SUM(CASE WHEN is_profitable = 'No' THEN 1 ELSE 0 END)             AS loss_orders,
            ROUND(
                CAST(SUM(CASE WHEN is_profitable = 'No' THEN 1 ELSE 0 END) AS REAL)
                / COUNT(*) * 100, 1
            )                                                                 AS loss_rate_pct
        FROM superstore
        GROUP BY discount_class
        ORDER BY avg_discount_pct ASC
    """,

    "Q7 - YEARLY SALES AND PROFIT TREND": """
        SELECT
            order_year,
            ROUND(SUM(sales), 2)                     AS total_sales,
            ROUND(SUM(profit), 2)                    AS total_profit,
            ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct,
            COUNT(DISTINCT order_id)                 AS total_orders,
            ROUND(AVG(discount) * 100, 2)            AS avg_discount_pct
        FROM superstore
        GROUP BY order_year
        ORDER BY order_year
    """,

    "Q8 - CUSTOMER SEGMENT ANALYSIS": """
        SELECT
            segment,
            COUNT(DISTINCT customer_id)                                       AS unique_customers,
            COUNT(DISTINCT order_id)                                          AS total_orders,
            ROUND(SUM(sales), 2)                                              AS total_sales,
            ROUND(SUM(profit), 2)                                             AS total_profit,
            ROUND(SUM(profit) / SUM(sales) * 100, 2)                          AS profit_margin_pct,
            ROUND(SUM(sales) / COUNT(DISTINCT customer_id), 2)                AS avg_revenue_per_customer
        FROM superstore
        GROUP BY segment
        ORDER BY total_profit DESC
    """,

    "Q9 - SHIPPING MODE PROFITABILITY": """
        SELECT
            ship_mode,
            COUNT(*)                                 AS total_orders,
            ROUND(AVG(shipping_days), 1)             AS avg_shipping_days,
            ROUND(SUM(sales), 2)                     AS total_sales,
            ROUND(SUM(profit), 2)                    AS total_profit,
            ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct
        FROM superstore
        GROUP BY ship_mode
        ORDER BY avg_shipping_days ASC
    """,

    "Q10a - TOP 10 STATES BY PROFIT": """
        SELECT
            state,
            region,
            ROUND(SUM(sales), 2)                     AS total_sales,
            ROUND(SUM(profit), 2)                    AS total_profit,
            ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct
        FROM superstore
        GROUP BY state, region
        ORDER BY total_profit DESC
        LIMIT 10
    """,

    "Q10b - BOTTOM 10 LOSS STATES": """
        SELECT
            state,
            region,
            ROUND(SUM(sales), 2)                     AS total_sales,
            ROUND(SUM(profit), 2)                    AS total_profit,
            ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct
        FROM superstore
        GROUP BY state, region
        ORDER BY total_profit ASC
        LIMIT 10
    """,
}

# ─────────────────────────────────────────────
# STEP 1: CONNECT & LOAD DATA INTO SQLITE
# ─────────────────────────────────────────────
print("=" * 65)
print("  SUPERSTORE SQL ANALYTICS - SQLITE RUNNER")
print("=" * 65)

conn = sqlite3.connect(DB_PATH)
print(f"\n[1] Connected to SQLite: {DB_PATH}")

df = pd.read_csv(CSV_PATH)

col_map = {
    "Row ID": "row_id", "Order ID": "order_id", "Order Date": "order_date",
    "Ship Date": "ship_date", "Ship Mode": "ship_mode", "Customer ID": "customer_id",
    "Customer Name": "customer_name", "Segment": "segment", "Country": "country",
    "City": "city", "State": "state", "Postal Code": "postal_code", "Region": "region",
    "Product ID": "product_id", "Category": "category", "Sub-Category": "sub_category",
    "Product Name": "product_name", "Sales": "sales", "Quantity": "quantity",
    "Discount": "discount", "Profit": "profit", "Shipping Days": "shipping_days",
    "Order Year": "order_year", "Order Month": "order_month",
    "Order Quarter": "order_quarter", "Order YearMonth": "order_yearmonth",
    "Profit Margin %": "profit_margin", "Discount Class": "discount_class",
    "Is Profitable": "is_profitable",
}
df = df.rename(columns=col_map)
df.to_sql("superstore", conn, if_exists="replace", index=False)
print(f"[2] Imported {len(df):,} rows into table 'superstore'")
print(f"[3] Running {len(QUERIES)} business queries...\n")

# ─────────────────────────────────────────────
# STEP 2: EXECUTE & DISPLAY RESULTS
# ─────────────────────────────────────────────
pd.set_option("display.max_columns", 20)
pd.set_option("display.width", 140)
pd.set_option("display.max_rows", 60)
pd.set_option("display.float_format", "{:,.2f}".format)

results_output = ["=" * 65,
                  "  SUPERSTORE ANALYTICS - SQL QUERY RESULTS",
                  "=" * 65]

for label, sql in QUERIES.items():
    header = f"\n{'='*65}\n  {label}\n{'='*65}"
    print(header)
    results_output.append(header)
    try:
        result_df = pd.read_sql_query(sql, conn)
        table_str = result_df.to_string(index=False)
        print(table_str)
        results_output.append(table_str)
        results_output.append(f"\n  [{len(result_df)} rows]")
    except Exception as e:
        err = f"  [ERROR] {e}"
        print(err)
        results_output.append(err)

# ─────────────────────────────────────────────
# STEP 3: EXPORT RESULTS
# ─────────────────────────────────────────────
with open(RESULTS_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(results_output))

conn.close()
print(f"\n{'='*65}")
print(f"[DONE] All {len(QUERIES)} queries executed successfully!")
print(f"       SQLite DB : {DB_PATH}")
print(f"       Results   : {RESULTS_PATH}")
print(f"{'='*65}\n")
