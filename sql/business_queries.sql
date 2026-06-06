-- ============================================================
--  Superstore Sales Analytics - Phase 3: Business Queries
-- ============================================================
-- Script  : business_queries.sql
-- Purpose : Answer the core business question:
--           "Why are some products profitable while others
--            generate losses?"
-- Engine  : SQLite
-- Run via : python sql/run_queries.py
-- ============================================================


-- ============================================================
-- QUERY 1: Overall KPI Summary
-- Business: What are the top-line business metrics?
-- ============================================================
-- Q1: OVERALL KPIs
SELECT
    COUNT(DISTINCT order_id)                              AS total_orders,
    COUNT(DISTINCT customer_id)                           AS total_customers,
    ROUND(SUM(sales), 2)                                  AS total_revenue,
    ROUND(SUM(profit), 2)                                 AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)              AS overall_margin_pct,
    ROUND(AVG(discount) * 100, 2)                         AS avg_discount_pct,
    SUM(CASE WHEN is_profitable = 'Yes' THEN 1 ELSE 0 END) AS profitable_orders,
    SUM(CASE WHEN is_profitable = 'No'  THEN 1 ELSE 0 END) AS loss_orders
FROM superstore;


-- ============================================================
-- QUERY 2: Top 10 Most Profitable Products
-- Business: Which specific products should we prioritize?
-- ============================================================
-- Q2: TOP 10 PROFITABLE PRODUCTS
SELECT
    product_name,
    sub_category,
    category,
    ROUND(SUM(sales), 2)                         AS total_sales,
    ROUND(SUM(profit), 2)                        AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)     AS profit_margin_pct,
    SUM(quantity)                                AS units_sold
FROM superstore
GROUP BY product_id, product_name, sub_category, category
ORDER BY total_profit DESC
LIMIT 10;


-- ============================================================
-- QUERY 3: Top 10 Loss-Making Products
-- Business: Which products are bleeding money?
-- ============================================================
-- Q3: TOP 10 LOSS-MAKING PRODUCTS
SELECT
    product_name,
    sub_category,
    category,
    ROUND(SUM(sales), 2)                         AS total_sales,
    ROUND(SUM(profit), 2)                        AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)     AS profit_margin_pct,
    ROUND(AVG(discount) * 100, 2)                AS avg_discount_pct
FROM superstore
GROUP BY product_id, product_name, sub_category, category
ORDER BY total_profit ASC
LIMIT 10;


-- ============================================================
-- QUERY 4: Category & Sub-Category Performance
-- Business: Which product categories are most/least profitable?
-- ============================================================
-- Q4: CATEGORY & SUB-CATEGORY PERFORMANCE
SELECT
    category,
    sub_category,
    ROUND(SUM(sales), 2)                         AS total_sales,
    ROUND(SUM(profit), 2)                        AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)     AS profit_margin_pct,
    ROUND(AVG(discount) * 100, 2)                AS avg_discount_pct,
    COUNT(*)                                     AS total_orders,
    SUM(CASE WHEN is_profitable = 'No' THEN 1 ELSE 0 END) AS loss_orders
FROM superstore
GROUP BY category, sub_category
ORDER BY category, total_profit DESC;


-- ============================================================
-- QUERY 5: Regional Performance
-- Business: Which regions are driving profit vs loss?
-- ============================================================
-- Q5: REGIONAL PERFORMANCE
SELECT
    region,
    state,
    ROUND(SUM(sales), 2)                         AS total_sales,
    ROUND(SUM(profit), 2)                        AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)     AS profit_margin_pct,
    COUNT(DISTINCT customer_id)                  AS unique_customers,
    ROUND(AVG(discount) * 100, 2)                AS avg_discount_pct
FROM superstore
GROUP BY region, state
ORDER BY region, total_profit DESC;


-- ============================================================
-- QUERY 6: Discount Impact Analysis
-- Business: At what discount level do orders turn unprofitable?
-- ============================================================
-- Q6: DISCOUNT THRESHOLD ANALYSIS
SELECT
    discount_class,
    ROUND(AVG(discount) * 100, 2)                AS avg_discount_pct,
    COUNT(*)                                     AS total_orders,
    ROUND(SUM(sales), 2)                         AS total_sales,
    ROUND(SUM(profit), 2)                        AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)     AS avg_profit_margin_pct,
    SUM(CASE WHEN is_profitable = 'No' THEN 1 ELSE 0 END)   AS loss_orders,
    ROUND(
        CAST(SUM(CASE WHEN is_profitable = 'No' THEN 1 ELSE 0 END) AS REAL)
        / COUNT(*) * 100, 1
    )                                            AS loss_rate_pct
FROM superstore
GROUP BY discount_class
ORDER BY avg_discount_pct ASC;


-- ============================================================
-- QUERY 7: Yearly Sales & Profit Trend
-- Business: Is the business growing or declining over time?
-- ============================================================
-- Q7: YEARLY TREND
SELECT
    order_year,
    ROUND(SUM(sales), 2)                         AS total_sales,
    ROUND(SUM(profit), 2)                        AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)     AS profit_margin_pct,
    COUNT(DISTINCT order_id)                     AS total_orders,
    ROUND(AVG(discount) * 100, 2)                AS avg_discount_pct
FROM superstore
GROUP BY order_year
ORDER BY order_year;


-- ============================================================
-- QUERY 8: Customer Segment Analysis
-- Business: Which customer segments are most valuable?
-- ============================================================
-- Q8: SEGMENT ANALYSIS
SELECT
    segment,
    COUNT(DISTINCT customer_id)                  AS unique_customers,
    COUNT(DISTINCT order_id)                     AS total_orders,
    ROUND(SUM(sales), 2)                         AS total_sales,
    ROUND(SUM(profit), 2)                        AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)     AS profit_margin_pct,
    ROUND(SUM(sales) / COUNT(DISTINCT customer_id), 2) AS avg_revenue_per_customer
FROM superstore
GROUP BY segment
ORDER BY total_profit DESC;


-- ============================================================
-- QUERY 9: Shipping Mode Profitability
-- Business: Does faster shipping correlate with higher profit?
-- ============================================================
-- Q9: SHIPPING MODE ANALYSIS
SELECT
    ship_mode,
    COUNT(*)                                     AS total_orders,
    ROUND(AVG(shipping_days), 1)                 AS avg_shipping_days,
    ROUND(SUM(sales), 2)                         AS total_sales,
    ROUND(SUM(profit), 2)                        AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)     AS profit_margin_pct
FROM superstore
GROUP BY ship_mode
ORDER BY avg_shipping_days ASC;


-- ============================================================
-- QUERY 10: Most Profitable States (Top 10 & Bottom 10)
-- Business: Which state markets should we invest in or exit?
-- ============================================================
-- Q10a: TOP 10 STATES BY PROFIT
SELECT
    state,
    region,
    ROUND(SUM(sales), 2)     AS total_sales,
    ROUND(SUM(profit), 2)    AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct
FROM superstore
GROUP BY state, region
ORDER BY total_profit DESC
LIMIT 10;

-- Q10b: BOTTOM 10 STATES BY PROFIT (Loss States)
SELECT
    state,
    region,
    ROUND(SUM(sales), 2)     AS total_sales,
    ROUND(SUM(profit), 2)    AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct
FROM superstore
GROUP BY state, region
ORDER BY total_profit ASC
LIMIT 10;
