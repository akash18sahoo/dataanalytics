"""
================================================
 Superstore Sales Analytics - Phase 4: Power BI Data Export
================================================
Script  : export_powerbi.py
Purpose : Take the cleaned dataset and export an optimized
          version specifically for Power BI import.
          Renames columns to clean, readable names for the
          Power BI field panel.

Run     : python powerbi/export_powerbi.py
Output  : powerbi/powerbi_source.csv
"""

import pandas as pd
import os

INPUT_PATH  = "data/processed/superstore_clean.csv"
OUTPUT_PATH = "powerbi/powerbi_source.csv"

os.makedirs("powerbi", exist_ok=True)

# ─────────────────────────────────────────────
# LOAD CLEAN DATA
# ─────────────────────────────────────────────
df = pd.read_csv(INPUT_PATH)
print(f"[1] Loaded clean dataset: {df.shape[0]:,} rows x {df.shape[1]} columns")

# ─────────────────────────────────────────────
# RENAME TO FRIENDLY POWER BI COLUMN NAMES
# ─────────────────────────────────────────────
col_map = {
    "Row ID"          : "row_id",
    "Order ID"        : "order_id",
    "Order Date"      : "order_date",
    "Ship Date"       : "ship_date",
    "Ship Mode"       : "ship_mode",
    "Customer ID"     : "customer_id",
    "Customer Name"   : "customer_name",
    "Segment"         : "segment",
    "Country"         : "country",
    "City"            : "city",
    "State"           : "state",
    "Postal Code"     : "postal_code",
    "Region"          : "region",
    "Product ID"      : "product_id",
    "Category"        : "category",
    "Sub-Category"    : "sub_category",
    "Product Name"    : "product_name",
    "Sales"           : "sales",
    "Quantity"        : "quantity",
    "Discount"        : "discount",
    "Profit"          : "profit",
    "Shipping Days"   : "shipping_days",
    "Order Year"      : "order_year",
    "Order Month"     : "order_month",
    "Order Quarter"   : "order_quarter",
    "Order YearMonth" : "order_yearmonth",
    "Profit Margin %" : "profit_margin_pct",
    "Discount Class"  : "discount_class",
    "Is Profitable"   : "is_profitable",
}

df = df.rename(columns={k: v for k, v in col_map.items() if k in df.columns})

# ─────────────────────────────────────────────
# ROUND NUMERIC FIELDS FOR CLEANLINESS
# ─────────────────────────────────────────────
df["sales"]            = df["sales"].round(2)
df["profit"]           = df["profit"].round(2)
df["discount"]         = df["discount"].round(4)
df["profit_margin_pct"] = df["profit_margin_pct"].round(2)

# ─────────────────────────────────────────────
# SELECT & ORDER FINAL COLUMNS
# ─────────────────────────────────────────────
final_cols = [
    "row_id", "order_id", "order_date", "ship_date", "ship_mode",
    "customer_id", "customer_name", "segment",
    "country", "city", "state", "postal_code", "region",
    "product_id", "category", "sub_category", "product_name",
    "sales", "quantity", "discount", "profit",
    "shipping_days", "order_year", "order_month", "order_quarter",
    "order_yearmonth", "profit_margin_pct", "discount_class", "is_profitable"
]
df = df[[c for c in final_cols if c in df.columns]]

# ─────────────────────────────────────────────
# EXPORT
# ─────────────────────────────────────────────
df.to_csv(OUTPUT_PATH, index=False, encoding="utf-8-sig")  # utf-8-sig for Excel/Power BI compatibility

print(f"[2] Power BI source exported: {OUTPUT_PATH}")
print(f"    Shape     : {df.shape[0]:,} rows x {df.shape[1]} columns")
print(f"    Columns   : {list(df.columns)}")
print(f"\n[DONE] powerbi/powerbi_source.csv is ready for import into Power BI Desktop!\n")
