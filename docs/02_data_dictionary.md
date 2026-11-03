# 02 - Data Dictionary

## Source dataset

| Item | Detail |
|---|---|
| Name | Global Superstore (public retail sales data set widely used for BI training) |
| Grain | One row per **order line** (a product on an order) |
| Rows in this repo | **1,000** order lines (979 orders, 654 customers, 960 products) |
| Period | 1 Jan 2011 - 30 Dec 2014 |
| Geography | 90 countries, 7 markets, 3 product categories |
| Currency | USD |
| File | `data/raw/global_superstore_orders_raw.tsv` (tab-separated, decimal comma, `m/d/yy` dates) |

> See `data/README.md` for provenance, licensing note and limitations. The 1,000-line extract keeps the repository small and fast to clone; totals in this project describe the extract, not the entire company.

## Raw columns (as shipped)

| Column | Type | Description |
|---|---|---|
| (unnamed first column) | int | pandas index artefact - dropped |
| Row ID | int | Unique order-line identifier |
| Order ID | text | Order number, format `CC-YYYY-NNNNNN` (country code, year) |
| Order Date / Ship Date | date | `m/d/yy` |
| Ship Mode | text | Same Day, First Class, Second Class, Standard Class |
| Customer ID / Customer Name | text | Customer identity |
| Segment | text | Consumer, Corporate, Home Office |
| City / State / Country / Postal Code | text | Delivery location (postal code only populated for the US, 80% null) |
| Market / Region | text | Sales hierarchy: 7 markets (APAC, EU, US, LATAM, EMEA, Africa, Canada) |
| Product ID / Category / Sub-Category / Product Name | text | Product hierarchy: 3 categories, 17 sub-categories |
| Sales | decimal | Net sales amount after discount |
| Quantity | int | Units |
| Discount | decimal | Line discount, 0-1 |
| Profit | decimal | Line profit (can be negative) |
| Shipping Cost | decimal | Shipping cost allocated to the line |
| Order Priority | text | Critical, High, Medium, Low |

## Cleaning layer - `data/interim/orders_clean.csv`

Typed, validated, deduplicated and feature-engineered (script `src/01_clean_data.py`).

| Added column | Formula | Purpose |
|---|---|---|
| Ship Days | Ship Date - Order Date | Delivery speed |
| Cost | Sales - Profit | Total cost incl. shipping |
| Profit Margin | Profit / Sales | Row-level margin |
| Sales Before Discount | Sales / (1 - Discount) (Sales if no discount or 100%) | List-price value |
| Discount Amount | Sales Before Discount - Sales | Value given away |
| Unit Price | Sales Before Discount / Quantity | Pre-discount price per unit |
| Shipping Cost % Sales | Shipping Cost / Sales | Fulfilment intensity |
| Discount Band | No discount, 1-20%, 21-40%, 41-60%, >60% | Pricing analysis |
| Is Loss Making | 1 if Profit < 0 | Leakage flag |
| Order Year / Quarter / Month / Weekday | From Order Date | Time slicing |
| Sales Outlier / Profit Outlier | 1.5 x IQR rule (flagged, **not** removed) | Outlier awareness |

## Star schema - `data/processed/`

### `fact_sales` (1,000 rows) - grain: order line

| Column | Key | Description |
|---|---|---|
| row_id | PK | Order-line id |
| order_id | | Order number (979 distinct) |
| order_date | FK -> dim_date.date | Order date (active relationship) |
| ship_date | | Ship date (not related to avoid role-playing ambiguity) |
| date_key | | yyyymmdd integer (SQL join key) |
| customer_id | FK -> dim_customer | |
| product_key | FK -> dim_product | Surrogate key |
| geography_key | FK -> dim_geography | Surrogate key |
| ship_mode, ship_mode_order | | Text + sort order |
| order_priority, order_priority_order | | Text + sort order |
| sales, quantity, discount, profit, shipping_cost, cost | | Measures |
| sales_before_discount, discount_amount | | Derived measures |
| ship_days | | Delivery days |
| discount_band, discount_band_order | | Text + sort order |
| is_loss_making | | 0/1 flag |

### `dim_customer` (654 rows)

| Column | Description |
|---|---|
| customer_id (PK), customer_name, segment | Identity |
| first_order_date, last_order_date | Lifecycle dates (drive New vs Returning) |
| total_orders, total_quantity, total_sales, total_profit, avg_order_value | Lifetime value metrics |
| recency_days | Days from last order to snapshot (last order date + 1) |
| r_score, f_score, m_score, rfm_score | RFM scores (see methodology) |
| rfm_segment, rfm_segment_order | One of 9 named segments |
| customer_type | Repeat / One-time |

### `dim_product` (960 rows)

| Column | Description |
|---|---|
| product_key (PK), product_id, product_name | Identity (the source reuses some Product IDs for differently named items, so the key is ID + name) |
| category, sub_category | Hierarchy |
| total_sales, total_profit | Lifetime totals |
| cum_sales_share, abc_class | Pareto position and A/B/C class |

### `dim_geography` (645 rows)

geography_key (PK), city, state, country, region, market. The hierarchy Market > Region > Country > State > City supports drill-down in Power BI.

### `dim_date` (1,461 rows, 2011-01-01 to 2014-12-31)

Full calendar: date, year, quarter (number/name), year_quarter, month (number/name/short), year_month, week_of_year, day_of_month, weekday (number/name/short), is_weekend. Marked as the model date table, with a Calendar Hierarchy.

## Data quality results (`reports/tables/data_quality_report.json`)

| Check | Result |
|---|---|
| Raw rows / columns | 1,000 / 25 |
| Duplicate Row IDs / duplicate rows | 0 / 0 |
| Ship date before order date | 0 |
| Non-positive sales or quantity | 0 |
| Discount outside 0-1 | 0 |
| Negative shipping cost | 0 |
| Missing values | Postal Code only (804 rows, 80.4%) - non-US rows; column not used in analysis |
| Customer ID with multiple names / segments | 0 / 0 |
| Product IDs with multiple names | 3 - handled by keying products on ID + name |
| Country mapped to more than one market | 1 - 2 rows standardised to the modal mapping |
| Outliers flagged (not removed) | 106 sales, 207 profit - genuine transactions |
