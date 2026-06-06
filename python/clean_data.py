"""
================================================
 Superstore Sales Analytics - Phase 2: Data Cleaning & ETL
================================================
Script  : clean_data.py
Purpose : Load raw Superstore CSV, perform data quality checks,
          engineer useful features, and export a clean dataset
          ready for SQL import and Power BI consumption.

Run     : python python/clean_data.py
Output  : data/processed/superstore_clean.csv
"""

import pandas as pd
import numpy as np
import os

# ─────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────
RAW_PATH     = "data/raw/superstore.csv"
OUTPUT_PATH  = "data/processed/superstore_clean.csv"
DATE_COLS    = ["Order Date", "Ship Date"]

# ─────────────────────────────────────────────
# 1. LOAD
# ─────────────────────────────────────────────
print("=" * 55)
print("  SUPERSTORE SALES ANALYTICS — DATA CLEANING ETL")
print("=" * 55)

df = pd.read_csv(RAW_PATH, encoding="latin-1")
print(f"\n[1] Raw dataset loaded")
print(f"    Shape : {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"    Columns: {list(df.columns)}\n")

# ─────────────────────────────────────────────
# 2. BASIC QUALITY REPORT
# ─────────────────────────────────────────────
print("[2] Data Quality Report")
print("-" * 40)
missing = df.isnull().sum()
print(f"    Missing values:\n{missing[missing > 0].to_string() if missing.any() else '    None — dataset is complete!'}")
dups = df.duplicated().sum()
print(f"    Duplicate rows : {dups}")
print()

# ─────────────────────────────────────────────
# 3. DROP DUPLICATES
# ─────────────────────────────────────────────
before = len(df)
df = df.drop_duplicates()
print(f"[3] Removed {before - len(df)} duplicate rows. Remaining: {len(df):,}")

# ─────────────────────────────────────────────
# 3b. DROP ROWS WITH ALL CRITICAL COLS NULL
# ─────────────────────────────────────────────
before_null = len(df)
df = df.dropna(subset=["Order Date", "Sales", "Profit"])
print(f"    Removed {before_null - len(df)} fully-null rows. Remaining: {len(df):,}")

# ─────────────────────────────────────────────
# 4. PARSE DATES
# ─────────────────────────────────────────────
for col in DATE_COLS:
    df[col] = pd.to_datetime(df[col], dayfirst=False)
print(f"\n[4] Parsed date columns: {DATE_COLS}")

# ─────────────────────────────────────────────
# 5. FEATURE ENGINEERING
# ─────────────────────────────────────────────
# Shipping duration in days
df["Shipping Days"] = (df["Ship Date"] - df["Order Date"]).dt.days

# Time features for trend analysis
df["Order Year"]    = df["Order Date"].dt.year
df["Order Month"]   = df["Order Date"].dt.month
df["Order Quarter"] = df["Order Date"].dt.quarter
df["Order YearMonth"] = df["Order Date"].dt.to_period("M").astype(str)

# Profit Margin per row
df["Profit Margin %"] = np.where(
    df["Sales"] != 0,
    (df["Profit"] / df["Sales"]) * 100,
    0
).round(2)

# Discount classification bucket
def classify_discount(d):
    if d == 0:
        return "No Discount"
    elif d <= 0.10:
        return "Low (<=10%)"
    elif d <= 0.20:
        return "Medium (11-20%)"
    elif d <= 0.30:
        return "High (21-30%)"
    else:
        return "Very High (>30%)"

df["Discount Class"] = df["Discount"].apply(classify_discount)

# Profitability flag
df["Is Profitable"] = df["Profit"].apply(lambda x: "Yes" if x > 0 else "No")

print(f"\n[5] Feature Engineering — New columns added:")
new_cols = ["Shipping Days","Order Year","Order Month","Order Quarter",
            "Order YearMonth","Profit Margin %","Discount Class","Is Profitable"]
for c in new_cols:
    print(f"    + {c}")

# ─────────────────────────────────────────────
# 6. STANDARDIZE STRING COLUMNS
# ─────────────────────────────────────────────
str_cols = df.select_dtypes(include=["object", "string"]).columns
for col in str_cols:
    df[col] = df[col].str.strip()
print(f"\n[6] Stripped whitespace from {len(str_cols)} string columns.")

# ─────────────────────────────────────────────
# 7. FINAL SHAPE & SUMMARY
# ─────────────────────────────────────────────
print(f"\n[7] Final Clean Dataset Summary")
print("-" * 40)
print(f"    Shape         : {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"    Date Range    : {df['Order Date'].min().date()} to {df['Order Date'].max().date()}")
print(f"    Total Sales   : ${df['Sales'].sum():,.2f}")
print(f"    Total Profit  : ${df['Profit'].sum():,.2f}")
print(f"    Avg Margin    : {df['Profit Margin %'].mean():.2f}%")
print(f"    Profitable    : {df['Is Profitable'].value_counts().get('Yes',0):,} orders profitable")
print(f"    Loss-making   : {df['Is Profitable'].value_counts().get('No',0):,} orders at a loss")

# ─────────────────────────────────────────────
# 8. EXPORT
# ─────────────────────────────────────────────
os.makedirs("data/processed", exist_ok=True)
df.to_csv(OUTPUT_PATH, index=False)
print(f"\n[8] Clean dataset exported to: {OUTPUT_PATH}")
print("\n[DONE] ETL Complete -- data/processed/superstore_clean.csv is ready!\n")
