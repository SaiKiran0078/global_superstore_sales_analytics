# 03 - Data Model

The semantic model is a classic **Kimball star schema**: one fact table at order-line grain surrounded by four dimensions, plus a disconnected `_Measures` table that holds all DAX.

```mermaid
erDiagram
    dim_date      ||--o{ fact_sales : "Date = Order Date"
    dim_customer  ||--o{ fact_sales : "Customer ID"
    dim_product   ||--o{ fact_sales : "Product Key"
    dim_geography ||--o{ fact_sales : "Geography Key"

    fact_sales {
        int row_id PK
        string order_id
        date order_date FK
        date ship_date
        string customer_id FK
        int product_key FK
        int geography_key FK
        string ship_mode
        string order_priority
        double sales
        int quantity
        double discount
        double profit
        double shipping_cost
        double cost
        double sales_before_discount
        double discount_amount
        int ship_days
        string discount_band
        int is_loss_making
    }
    dim_date {
        date date PK
        int year
        string quarter
        string month
        string weekday
    }
    dim_customer {
        string customer_id PK
        string customer_name
        string segment
        date first_order_date
        int total_orders
        string rfm_segment
    }
    dim_product {
        int product_key PK
        string product_name
        string category
        string sub_category
        string abc_class
    }
    dim_geography {
        int geography_key PK
        string market
        string region
        string country
        string state
        string city
    }
```

## Relationships

| From (many) | To (one) | Cardinality | Filter direction | Active |
|---|---|---|---|---|
| fact_sales[Order Date] | dim_date[Date] | Many-to-one | Single | Yes |
| fact_sales[Customer ID] | dim_customer[Customer ID] | Many-to-one | Single | Yes |
| fact_sales[Product Key] | dim_product[Product Key] | Many-to-one | Single | Yes |
| fact_sales[Geography Key] | dim_geography[Geography Key] | Many-to-one | Single | Yes |

## Design decisions

| Decision | Reason |
|---|---|
| Star schema, not one flat table | Smaller model, faster DAX, clean slicers, reusable dimensions |
| Surrogate keys for product and geography | Source Product IDs are not unique per name; geography has no natural key |
| Dedicated `dim_date` marked as a date table | Required for reliable time intelligence (`SAMEPERIODLASTYEAR`, `TOTALYTD`, `DATESINPERIOD`) |
| Ship Date left unrelated | Avoids role-playing-dimension ambiguity; delivery analysis uses the numeric `Ship Days` instead |
| Sort-order helper columns (hidden) | Month names, ship modes, priorities and discount bands sort logically, not alphabetically |
| Keys and helper columns hidden | Report authors only see business-friendly fields |
| All logic in `_Measures`, organised in 7 display folders | One place to audit, no implicit measures |
| Customer RFM / product ABC computed upstream in Python, validated in SQL (Q15) | Keeps DAX light; classes stay static and explainable |
| Import mode, CSV source via a single `DataFolder` parameter | Portable: change one path and refresh |

## Power Query

Each table is one query: `Csv.Document` -> `Table.PromoteHeaders` -> `Table.SelectColumns` -> `Table.TransformColumnTypes` (culture `en-US`). The only environment-specific value is the `DataFolder` parameter (see `docs/06_power_bi_guide.md`).
