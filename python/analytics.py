"""
================================================
 Superstore Sales Analytics - Phase 2: Exploratory Analysis
================================================
Script  : analytics.py
Purpose : Perform profitability analysis, correlation analysis,
          and trend analysis on the cleaned Superstore dataset.
          Generates and saves publication-quality charts.

Run     : python python/analytics.py
Output  : reports/charts/ (PNG charts)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

# ─────────────────────────────────────────────
# STYLE CONFIG
# ─────────────────────────────────────────────
plt.rcParams.update({
    "figure.facecolor"  : "#1e1e2e",
    "axes.facecolor"    : "#1e1e2e",
    "axes.edgecolor"    : "#444466",
    "axes.labelcolor"   : "#cdd6f4",
    "axes.titlecolor"   : "#cdd6f4",
    "xtick.color"       : "#a6adc8",
    "ytick.color"       : "#a6adc8",
    "text.color"        : "#cdd6f4",
    "grid.color"        : "#313244",
    "grid.linestyle"    : "--",
    "grid.linewidth"    : 0.6,
    "font.family"       : "sans-serif",
    "axes.titlesize"    : 13,
    "axes.labelsize"    : 11,
})

PALETTE_MAIN   = ["#89b4fa", "#a6e3a1", "#f38ba8", "#fab387", "#cba6f7", "#94e2d5"]
COLOR_PROFIT   = "#a6e3a1"
COLOR_LOSS     = "#f38ba8"
CHARTS_DIR     = "reports/charts"

os.makedirs(CHARTS_DIR, exist_ok=True)

# ─────────────────────────────────────────────
# LOAD CLEAN DATA
# ─────────────────────────────────────────────
print("=" * 55)
print("  SUPERSTORE SALES ANALYTICS - EXPLORATORY ANALYSIS")
print("=" * 55)
df = pd.read_csv("data/processed/superstore_clean.csv")
print(f"\n[OK] Loaded clean dataset: {df.shape[0]:,} rows x {df.shape[1]} columns\n")

# ─────────────────────────────────────────────
# CHART 1: Profit by Category (Bar Chart)
# ─────────────────────────────────────────────
print("[1] Generating: Profit by Category...")
cat_profit = df.groupby("Category")["Profit"].sum().sort_values(ascending=True)

fig, ax = plt.subplots(figsize=(8, 4))
colors = [COLOR_PROFIT if v >= 0 else COLOR_LOSS for v in cat_profit.values]
bars = ax.barh(cat_profit.index, cat_profit.values, color=colors, edgecolor="#313244", height=0.55)
ax.set_title("Total Profit by Category", fontweight="bold", pad=12)
ax.set_xlabel("Total Profit (USD)")
ax.axvline(0, color="#585b70", lw=1)
for bar, val in zip(bars, cat_profit.values):
    ax.text(val + (500 if val >= 0 else -500), bar.get_y() + bar.get_height()/2,
            f"${val:,.0f}", va="center", ha="left" if val >= 0 else "right",
            fontsize=9, color="#cdd6f4")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
ax.grid(axis="x")
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/01_profit_by_category.png", dpi=150, bbox_inches="tight")
plt.close()
print("    Saved: 01_profit_by_category.png")

# ─────────────────────────────────────────────
# CHART 2: Sales & Profit by Sub-Category
# ─────────────────────────────────────────────
print("\n[2] Generating: Sales & Profit by Sub-Category...")
subcat = df.groupby("Sub-Category")[["Sales","Profit"]].sum().sort_values("Sales", ascending=True).tail(15)

fig, ax = plt.subplots(figsize=(10, 7))
y_pos = np.arange(len(subcat))
bar_w = 0.38
ax.barh(y_pos + bar_w/2, subcat["Sales"],  bar_w, label="Sales",  color="#89b4fa", edgecolor="#313244")
ax.barh(y_pos - bar_w/2, subcat["Profit"], bar_w, label="Profit",
        color=[COLOR_PROFIT if v>=0 else COLOR_LOSS for v in subcat["Profit"]], edgecolor="#313244")
ax.set_yticks(y_pos)
ax.set_yticklabels(subcat.index, fontsize=9)
ax.set_title("Sales vs Profit by Sub-Category (Top 15)", fontweight="bold", pad=12)
ax.set_xlabel("USD")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
ax.axvline(0, color="#585b70", lw=1)
ax.legend(loc="lower right")
ax.grid(axis="x")
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/02_sales_profit_by_subcategory.png", dpi=150, bbox_inches="tight")
plt.close()
print("    Saved: 02_sales_profit_by_subcategory.png")

# ─────────────────────────────────────────────
# CHART 3: Discount vs Profit (Scatter Plot)
# ─────────────────────────────────────────────
print("\n[3] Generating: Discount vs Profit Scatter...")
fig, ax = plt.subplots(figsize=(9, 5))
colors_scatter = [COLOR_PROFIT if p >= 0 else COLOR_LOSS for p in df["Profit"]]
ax.scatter(df["Discount"], df["Profit"], c=colors_scatter, alpha=0.25, s=12, edgecolors="none")
ax.axhline(0, color="#f38ba8", lw=1.2, linestyle="--", label="Break-even line")
ax.set_title("Discount vs Profit - Identifying the Loss Zone", fontweight="bold", pad=12)
ax.set_xlabel("Discount Applied")
ax.set_ylabel("Profit (USD)")
ax.xaxis.set_major_formatter(mticker.PercentFormatter(xmax=1))
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.legend()
ax.grid(True)

# Annotate loss zone
ax.axvspan(0.31, df["Discount"].max() + 0.01, alpha=0.07, color="#f38ba8", label="High Discount Loss Zone")
ax.text(0.38, df["Profit"].min() * 0.6, "Loss Zone\n(Discount > 30%)", color="#f38ba8",
        fontsize=9, ha="center")
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/03_discount_vs_profit.png", dpi=150, bbox_inches="tight")
plt.close()
print("    Saved: 03_discount_vs_profit.png")

# ─────────────────────────────────────────────
# CHART 4: Correlation Heatmap
# ─────────────────────────────────────────────
print("\n[4] Generating: Correlation Heatmap...")
corr_cols = ["Sales","Quantity","Discount","Profit","Profit Margin %","Shipping Days"]
corr_matrix = df[corr_cols].corr()

fig, ax = plt.subplots(figsize=(8, 6))
mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
cmap = sns.diverging_palette(220, 20, as_cmap=True)
sns.heatmap(corr_matrix, mask=mask, annot=True, fmt=".2f", cmap=cmap,
            center=0, square=True, linewidths=0.5, ax=ax,
            annot_kws={"size": 9}, cbar_kws={"shrink": 0.8})
ax.set_title("Correlation Heatmap - Key Business Variables", fontweight="bold", pad=12)
ax.set_xticklabels(ax.get_xticklabels(), rotation=30, ha="right", fontsize=9)
ax.set_yticklabels(ax.get_yticklabels(), rotation=0, fontsize=9)
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/04_correlation_heatmap.png", dpi=150, bbox_inches="tight")
plt.close()
print("    Saved: 04_correlation_heatmap.png")

# ─────────────────────────────────────────────
# CHART 5: Monthly Profit Trend (Line Chart)
# ─────────────────────────────────────────────
print("\n[5] Generating: Monthly Profit Trend...")
df["Order Date"] = pd.to_datetime(df["Order Date"])
monthly = df.groupby(df["Order Date"].dt.to_period("M"))["Profit"].sum().reset_index()
monthly["Order Date"] = monthly["Order Date"].astype(str)

fig, ax = plt.subplots(figsize=(12, 5))
ax.fill_between(monthly["Order Date"], monthly["Profit"], alpha=0.18,
                color=COLOR_PROFIT)
ax.plot(monthly["Order Date"], monthly["Profit"], color=COLOR_PROFIT, lw=2, marker="o", markersize=3)
ax.axhline(0, color="#585b70", lw=1, linestyle="--")
ax.set_title("Monthly Profit Trend (All Years)", fontweight="bold", pad=12)
ax.set_xlabel("Month")
ax.set_ylabel("Profit (USD)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))

# Show only every 4th label to avoid clutter
labels = monthly["Order Date"].tolist()
ax.set_xticks(range(len(labels)))
ax.set_xticklabels([l if i % 4 == 0 else "" for i, l in enumerate(labels)],
                   rotation=45, ha="right", fontsize=8)
ax.grid(axis="y")
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/05_monthly_profit_trend.png", dpi=150, bbox_inches="tight")
plt.close()
print("    Saved: 05_monthly_profit_trend.png")

# ─────────────────────────────────────────────
# CHART 6: Profit by Region
# ─────────────────────────────────────────────
print("\n[6] Generating: Profit by Region...")
region = df.groupby("Region")[["Sales","Profit"]].sum().sort_values("Profit", ascending=False)

fig, ax = plt.subplots(figsize=(7, 4))
x = np.arange(len(region))
bar_w = 0.35
ax.bar(x - bar_w/2, region["Sales"],  bar_w, label="Sales",  color="#89b4fa", edgecolor="#313244")
ax.bar(x + bar_w/2, region["Profit"], bar_w, label="Profit",
       color=[COLOR_PROFIT if v>=0 else COLOR_LOSS for v in region["Profit"]], edgecolor="#313244")
ax.set_xticks(x)
ax.set_xticklabels(region.index)
ax.set_title("Sales vs Profit by Region", fontweight="bold", pad=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
ax.legend()
ax.grid(axis="y")
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/06_profit_by_region.png", dpi=150, bbox_inches="tight")
plt.close()
print("    Saved: 06_profit_by_region.png")

# ─────────────────────────────────────────────
# KEY BUSINESS INSIGHTS SUMMARY (CONSOLE)
# ─────────────────────────────────────────────
print("\n" + "=" * 55)
print("  KEY BUSINESS INSIGHTS")
print("=" * 55)

total_sales  = df["Sales"].sum()
total_profit = df["Profit"].sum()
margin       = (total_profit / total_sales) * 100

print(f"\n  [$$] Total Revenue   : ${total_sales:,.2f}")
print(f"  [^^] Total Profit    : ${total_profit:,.2f}")
print(f"  [%%] Overall Margin  : {margin:.2f}%\n")

# Top & Bottom Sub-Category
subcat_sum = df.groupby("Sub-Category")["Profit"].sum().sort_values(ascending=False)
print(f"  [TOP] Best Sub-Category  : {subcat_sum.index[0]} (${subcat_sum.iloc[0]:,.0f})")
print(f"  [LOW] Worst Sub-Category : {subcat_sum.index[-1]} (${subcat_sum.iloc[-1]:,.0f})")

# Discount insights
loss_at_high = df[df["Discount"] > 0.3]["Profit"].sum()
print(f"\n  [!!] Total Profit lost at >30% discount: ${loss_at_high:,.2f}")

top_region = df.groupby("Region")["Profit"].sum().idxmax()
print(f"  [*]  Most Profitable Region: {top_region}")

print("\n[DONE] Analytics Complete -- All 6 charts saved to reports/charts/\n")
