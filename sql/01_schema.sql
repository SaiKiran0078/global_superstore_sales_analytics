-- =====================================================================
-- Global Superstore Sales Analytics | Star schema (ANSI SQL / SQLite-compatible)
-- =====================================================================
DROP TABLE IF EXISTS fact_sales;
DROP TABLE IF EXISTS dim_customer;
DROP TABLE IF EXISTS dim_product;
DROP TABLE IF EXISTS dim_geography;
DROP TABLE IF EXISTS dim_date;

CREATE TABLE dim_date (
    date_key         INTEGER PRIMARY KEY,          -- yyyymmdd
    date             DATE    NOT NULL,
    year             INTEGER NOT NULL,
    quarter_num      INTEGER NOT NULL,
    quarter_name     TEXT    NOT NULL,
    year_quarter     TEXT    NOT NULL,
    month_num        INTEGER NOT NULL,
    month_name       TEXT    NOT NULL,
    month_short      TEXT    NOT NULL,
    year_month       TEXT    NOT NULL,
    year_month_sort  INTEGER NOT NULL,
    week_of_year     INTEGER NOT NULL,
    day_of_month     INTEGER NOT NULL,
    weekday_num      INTEGER NOT NULL,
    weekday_name     TEXT    NOT NULL,
    weekday_short    TEXT    NOT NULL,
    is_weekend       INTEGER NOT NULL
);

CREATE TABLE dim_customer (
    customer_id        TEXT PRIMARY KEY,
    customer_name      TEXT NOT NULL,
    segment            TEXT NOT NULL,              -- Consumer | Corporate | Home Office
    first_order_date   DATE NOT NULL,
    last_order_date    DATE NOT NULL,
    total_orders       INTEGER,
    total_quantity     INTEGER,
    total_sales        REAL,
    total_profit       REAL,
    recency_days       INTEGER,
    avg_order_value    REAL,
    r_score            INTEGER,
    f_score            INTEGER,
    m_score            INTEGER,
    rfm_score          TEXT,
    rfm_segment        TEXT,
    rfm_segment_order  INTEGER,
    customer_type      TEXT
);

CREATE TABLE dim_product (
    product_key      INTEGER PRIMARY KEY,
    product_id       TEXT NOT NULL,
    product_name     TEXT NOT NULL,
    category         TEXT NOT NULL,
    sub_category     TEXT NOT NULL,
    total_sales      REAL,
    total_profit     REAL,
    cum_sales_share  REAL,
    abc_class        TEXT
);

CREATE TABLE dim_geography (
    geography_key INTEGER PRIMARY KEY,
    city    TEXT, state TEXT, country TEXT NOT NULL, region TEXT NOT NULL, market TEXT NOT NULL
);

CREATE TABLE fact_sales (
    row_id                INTEGER PRIMARY KEY,
    order_id              TEXT    NOT NULL,
    order_date            DATE    NOT NULL,
    ship_date             DATE    NOT NULL,
    date_key              INTEGER NOT NULL REFERENCES dim_date(date_key),
    customer_id           TEXT    NOT NULL REFERENCES dim_customer(customer_id),
    product_key           INTEGER NOT NULL REFERENCES dim_product(product_key),
    geography_key         INTEGER NOT NULL REFERENCES dim_geography(geography_key),
    ship_mode             TEXT,
    ship_mode_order       INTEGER,
    order_priority        TEXT,
    order_priority_order  INTEGER,
    sales                 REAL    NOT NULL,
    quantity              INTEGER NOT NULL,
    discount              REAL    NOT NULL,
    profit                REAL    NOT NULL,
    shipping_cost         REAL    NOT NULL,
    cost                  REAL,
    sales_before_discount REAL,
    discount_amount       REAL,
    ship_days             INTEGER,
    discount_band         TEXT,
    discount_band_order   INTEGER,
    is_loss_making        INTEGER
);

CREATE INDEX ix_fact_date     ON fact_sales(date_key);
CREATE INDEX ix_fact_customer ON fact_sales(customer_id);
CREATE INDEX ix_fact_product  ON fact_sales(product_key);
CREATE INDEX ix_fact_geo      ON fact_sales(geography_key);
