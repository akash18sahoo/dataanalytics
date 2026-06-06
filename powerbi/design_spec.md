# Power BI Dashboard Design Specification
## E-commerce Sales Analytics | Superstore Dataset

---

## 1. Data Source Setup

### Import File
- **File**: `powerbi/powerbi_source.csv`
- **Steps**:
  1. Open Power BI Desktop
  2. Click **Get Data** → **Text/CSV**
  3. Select `powerbi_source.csv`
  4. Click **Transform Data** → verify column types → **Close & Apply**

### Column Types to Set in Power Query
| Column            | Type          |
|-------------------|---------------|
| order_date        | Date          |
| ship_date         | Date          |
| sales             | Decimal Number|
| profit            | Decimal Number|
| discount          | Decimal Number|
| quantity          | Whole Number  |
| shipping_days     | Whole Number  |
| order_year        | Whole Number  |
| profit_margin     | Decimal Number|
| All text columns  | Text          |

---

## 2. Theme & Color Palette

Use a **clean, executive light theme** with high contrast accent colors.

| Purpose               | Color Code | Usage                              |
|-----------------------|------------|------------------------------------|
| Background (main)     | `#F8F9FA`  | Page background                    |
| Background (cards)    | `#FFFFFF`  | KPI cards, chart backgrounds       |
| Accent Primary        | `#1A73E8`  | Sales bars, primary elements       |
| Accent Profit (Green) | `#1E8449`  | Profit bars, positive indicators   |
| Accent Loss (Red)     | `#C0392B`  | Loss bars, negative indicators     |
| Accent Neutral        | `#5D6D7E`  | Labels, secondary text             |
| Border / Divider      | `#E0E0E0`  | Card borders, dividers             |
| Dark Text             | `#1A1A2E`  | Title text                         |
| Subtitle Text         | `#7F8C8D`  | Subtitle and description text      |

### Typography
- **Title Font**: Segoe UI Bold, 18–22pt
- **Sub-headers**: Segoe UI Semibold, 12–14pt
- **Card Values**: Segoe UI Bold, 28–36pt
- **Labels/Axis**: Segoe UI Regular, 9–11pt

---

## 3. Dashboard Layout (3-Page Structure)

### Page 1: Executive Overview

```
+---------------------------------------------------------------+
|  SUPERSTORE SALES ANALYTICS                    [Filter Panel] |
|  "Why are some products profitable while others generate loss" |
+-------------+-------------+-------------+---------------------+
|  KPI CARD   |  KPI CARD   |  KPI CARD   |      KPI CARD       |
| Total Sales | Tot. Profit | Profit Marg | Avg. Discount       |
| $2.29M      | $286K       |  12.47%     |  15.62%             |
+-------------+-------------+-------------+---------------------+
|                                          |                     |
|   BAR CHART: Sales & Profit              |  DONUT CHART:       |
|   by Category                            |  Orders by Segment  |
|                                          |                     |
+------------------------------------------+---------------------+
|                                                                |
|   LINE CHART: Monthly Profit Trend (2015-2018)                 |
|                                                                |
+---------------------------------------------------------------+
```

### Page 2: Product & Category Deep Dive

```
+---------------------------------------------------------------+
|  PRODUCT & CATEGORY ANALYSIS          [Category Slicer]       |
+-----------------------------------+---------------------------+
|                                   |                           |
|  CLUSTERED BAR CHART:             |  SCATTER PLOT:            |
|  Sales vs Profit by Sub-Category  |  Discount vs Profit       |
|  (Color code: green=profit,       |  (X=Discount, Y=Profit    |
|   red=loss)                       |   Color by Category)      |
|                                   |                           |
+-----------------------------------+---------------------------+
|                                   |                           |
|  TABLE VISUAL:                    |  BAR CHART:               |
|  Top 10 Profitable Products       |  Profit by Discount Class |
|  (product, category, profit,      |  (shows loss at >30%)     |
|   margin %)                       |                           |
|                                   |                           |
+-----------------------------------+---------------------------+
```

### Page 3: Regional & Time Analysis

```
+---------------------------------------------------------------+
|  REGIONAL & TREND ANALYSIS        [Region Slicer] [Year]      |
+-------------------------------+-------------------------------+
|                               |                               |
|  FILLED MAP:                  |  CLUSTERED BAR CHART:         |
|  Profit by State              |  Sales & Profit by Region     |
|  (Green = profitable,         |                               |
|   Red = loss)                 |                               |
|                               |                               |
+-------------------------------+-------------------------------+
|                               |                               |
|  LINE CHART:                  |  TABLE:                       |
|  Yearly Profit Trend          |  Top Loss States              |
|  with Data Labels             |  (State, Region, Profit, %)   |
|                               |                               |
+-------------------------------+-------------------------------+
```

---

## 4. KPI Cards — Exact Configuration

### Card 1: Total Sales
- **Visual**: Card
- **Field**: `[Total Sales]` (DAX measure)
- **Format**: `$#,##0.00`
- **Conditional Icon**: Up arrow (green)
- **Title**: "Total Revenue"

### Card 2: Total Profit
- **Visual**: Card
- **Field**: `[Total Profit]` (DAX measure)
- **Format**: `$#,##0.00`
- **Title**: "Total Profit"

### Card 3: Profit Margin %
- **Visual**: Card
- **Field**: `[Profit Margin %]` (DAX measure)
- **Format**: `0.00%`
- **Title**: "Overall Profit Margin"

### Card 4: Average Discount
- **Visual**: Card
- **Field**: `[Avg Discount %]` (DAX measure)
- **Format**: `0.00%`
- **Title**: "Avg Discount Applied"

---

## 5. DAX Measures (Copy-Paste Ready)

Create these measures in your Power BI model under a dedicated **"_Measures"** table:

```dax
-- ─────────────────────────────────────────────
-- CORE MEASURES
-- ─────────────────────────────────────────────

Total Sales =
    SUM(powerbi_source[sales])

Total Profit =
    SUM(powerbi_source[profit])

Total Orders =
    DISTINCTCOUNT(powerbi_source[order_id])

Total Customers =
    DISTINCTCOUNT(powerbi_source[customer_id])

Total Quantity =
    SUM(powerbi_source[quantity])

-- ─────────────────────────────────────────────
-- RATIO MEASURES
-- ─────────────────────────────────────────────

Profit Margin % =
    DIVIDE([Total Profit], [Total Sales], 0)

Avg Discount % =
    AVERAGE(powerbi_source[discount])

Avg Order Value =
    DIVIDE([Total Sales], [Total Orders], 0)

-- ─────────────────────────────────────────────
-- CONDITIONAL MEASURES
-- ─────────────────────────────────────────────

Profitable Orders =
    COUNTROWS(
        FILTER(powerbi_source, powerbi_source[is_profitable] = "Yes")
    )

Loss Orders =
    COUNTROWS(
        FILTER(powerbi_source, powerbi_source[is_profitable] = "No")
    )

Loss Rate % =
    DIVIDE([Loss Orders], [Total Orders], 0)

-- ─────────────────────────────────────────────
-- YEAR-OVER-YEAR MEASURES
-- ─────────────────────────────────────────────

Sales PY =
    CALCULATE([Total Sales], PREVIOUSYEAR(powerbi_source[order_date]))

Profit PY =
    CALCULATE([Total Profit], PREVIOUSYEAR(powerbi_source[order_date]))

Sales YoY % =
    DIVIDE([Total Sales] - [Sales PY], [Sales PY], 0)

Profit YoY % =
    DIVIDE([Total Profit] - [Profit PY], [Profit PY], 0)

-- ─────────────────────────────────────────────
-- DYNAMIC TITLE (for slicer-driven titles)
-- ─────────────────────────────────────────────

Dynamic Title =
    "Sales & Profit Analysis | " &
    IF(
        ISFILTERED(powerbi_source[category]),
        SELECTEDVALUE(powerbi_source[category], "All Categories"),
        "All Categories"
    )
```

---

## 6. Slicers & Filters

Add these slicers to the **Filter Panel** on every page using a vertical slicer pane:

| Slicer       | Field              | Type         |
|--------------|--------------------|--------------|
| Year         | `order_year`       | Dropdown     |
| Category     | `category`         | List         |
| Region       | `region`           | List         |
| Segment      | `segment`          | List         |
| Ship Mode    | `ship_mode`        | Dropdown     |

- Sync all slicers across pages via **View → Sync Slicers**

---

## 7. Visual Formatting Best Practices

### Bar / Column Charts
- Turn off gridlines for a cleaner look
- Use **data labels** (outside end) for top values only
- Add **constant line** at Profit = 0 to highlight loss zone
- Set **bar colors conditionally**: use a "Profit" measure with conditional color rules:
  - Profit >= 0 → `#1E8449` (green)
  - Profit < 0 → `#C0392B` (red)

### Scatter Plot (Discount vs Profit)
- X-axis: `discount` (format as %)
- Y-axis: `profit`
- Legend: `category`
- Add **Analytics → Constant Line** at Y=0 (the break-even line)
- Title: *"The Discount-Profit Relationship: Finding the Loss Zone"*

### Map Visual (Filled Map)
- Location: `state`
- Color saturation: `[Profit Margin %]`
- Color scale: Red (negative) → White (0%) → Green (positive)

### Line Chart (Trend)
- X-axis: `order_yearmonth` or `order_date` (Month/Year hierarchy)
- Y-axis: `[Total Profit]`
- Add **Analytics → Trend Line**
- Secondary Y-axis: `[Total Sales]` (optional)

---

## 8. Interview Talking Points for the Dashboard

When explaining this dashboard in an interview, use this narrative structure:

**1. The Business Problem (30 seconds)**
> "The business was generating $2.29M in revenue but only $286K in profit — a 12.47% margin.
> I was tasked with finding out why some products are profitable while others generate losses."

**2. The Python ETL Process (1 minute)**
> "I started by cleaning and transforming the raw data using Python pandas —
> fixing dates, removing 806 null rows and 504 duplicates, and engineering new features
> like Profit Margin %, Shipping Days, and Discount Class for better analysis."

**3. The SQL Analysis (1 minute)**
> "I then loaded the clean data into SQLite and ran 10 targeted business queries.
> The key finding from Q6 was that orders with more than 30% discount have a 97.8% loss rate —
> nearly every single discounted order loses money."

**4. The Power BI Dashboard (1 minute)**
> "Finally, I built this executive dashboard in Power BI. The three pages cover:
> an overall KPI summary, a product/category deep-dive showing the loss-making sub-categories,
> and a regional map showing which states are dragging down profitability."

**5. Business Recommendations (30 seconds)**
> "Based on the data, I recommend three actions:
> First — cap discounts at 20% company-wide.
> Second — review the Tables sub-category pricing strategy (currently -$17K loss).
> Third — focus marketing investment in California, New York, and Washington
> which generate 63% of total profits."
