-- ============================================================
--  Superstore Sales Analytics - Phase 3: Database Setup
-- ============================================================
-- Script  : database_setup.sql
-- Purpose : Create the SQLite database schema for the cleaned
--           Superstore dataset.
-- Engine  : SQLite (compatible with PostgreSQL/MySQL with minor changes)
-- Run via : python sql/run_queries.py
-- ============================================================

-- Drop table if it already exists (for re-runs)
DROP TABLE IF EXISTS superstore;

-- Create the main orders table
CREATE TABLE superstore (
    row_id          INTEGER,
    order_id        TEXT,
    order_date      TEXT,          -- stored as ISO date string YYYY-MM-DD
    ship_date       TEXT,
    ship_mode       TEXT,
    customer_id     TEXT,
    customer_name   TEXT,
    segment         TEXT,          -- Consumer, Corporate, Home Office
    country         TEXT,
    city            TEXT,
    state           TEXT,
    postal_code     TEXT,
    region          TEXT,          -- East, West, Central, South
    product_id      TEXT,
    category        TEXT,          -- Furniture, Office Supplies, Technology
    sub_category    TEXT,
    product_name    TEXT,
    sales           REAL,
    quantity        INTEGER,
    discount        REAL,          -- decimal (0.0 to 1.0)
    profit          REAL,
    shipping_days   INTEGER,       -- derived: ship_date - order_date
    order_year      INTEGER,
    order_month     INTEGER,
    order_quarter   INTEGER,
    order_yearmonth TEXT,
    profit_margin   REAL,          -- (profit / sales) * 100
    discount_class  TEXT,          -- No Discount / Low / Medium / High / Very High
    is_profitable   TEXT           -- Yes / No
);

-- Index for faster query performance on commonly filtered columns
CREATE INDEX idx_category     ON superstore(category);
CREATE INDEX idx_sub_category ON superstore(sub_category);
CREATE INDEX idx_region       ON superstore(region);
CREATE INDEX idx_segment      ON superstore(segment);
CREATE INDEX idx_order_year   ON superstore(order_year);
CREATE INDEX idx_discount     ON superstore(discount);
CREATE INDEX idx_is_profitable ON superstore(is_profitable);
