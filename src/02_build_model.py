"""Step 2 - Build the star schema (fact + dimensions) used by SQL and Power BI.

Outputs (data/processed/):
    fact_sales.csv, dim_customer.csv, dim_product.csv, dim_geography.csv, dim_date.csv
Also derives RFM scores / segments and ABC product classes.
"""
import numpy as np
import pandas as pd
from config import (CLEAN_FILE, PROCESSED_DIR, DISCOUNT_LABELS, PRIORITY_ORDER,
                    SHIP_MODE_ORDER, ABC_A, ABC_B)


def snake(s: str) -> str:
    return s.lower().replace("-", "_").replace("%", "pct").replace(" ", "_")


RFM_ORDER = ["Champions", "Loyal Customers", "Potential Loyalists", "New / Recent Customers", "Needs Attention",
             "About to Sleep", "At Risk", "Can't Lose Them", "Hibernating / Lost"]


def rfm_segment(r: int, f: int, m: int) -> str:
    fm = (f + m) / 2
    if r >= 4 and fm >= 4:
        return "Champions"
    if r >= 3 and fm >= 3.5:
        return "Loyal Customers"
    if r >= 4 and fm >= 2.5:
        return "Potential Loyalists"
    if r >= 4:
        return "New / Recent Customers"
    if r == 3 and fm >= 2.5:
        return "Needs Attention"
    if r <= 2 and fm >= 4:
        return "Can't Lose Them"
    if r <= 2 and fm >= 2.5:
        return "At Risk"
    if r == 3:
        return "About to Sleep"
    return "Hibernating / Lost"


def build_customer(df: pd.DataFrame) -> pd.DataFrame:
    snapshot = df["Order Date"].max() + pd.Timedelta(days=1)
    c = (df.groupby(["Customer ID", "Customer Name", "Segment"])
           .agg(first_order_date=("Order Date", "min"), last_order_date=("Order Date", "max"),
                total_orders=("Order ID", "nunique"), total_quantity=("Quantity", "sum"),
                total_sales=("Sales", "sum"), total_profit=("Profit", "sum"))
           .reset_index())
    c["recency_days"] = (snapshot - c["last_order_date"]).dt.days
    c["avg_order_value"] = (c["total_sales"] / c["total_orders"]).round(2)
    # R: 5 = most recent (quintiles on rank to avoid tie errors); F: capped order count; M: quintiles
    c["r_score"] = pd.qcut(c["recency_days"].rank(method="first", ascending=False), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    c["f_score"] = c["total_orders"].map(lambda n: 1 if n == 1 else (3 if n == 2 else 5))
    c["m_score"] = pd.qcut(c["total_sales"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    c["rfm_score"] = c["r_score"].astype(str) + c["f_score"].astype(str) + c["m_score"].astype(str)
    c["rfm_segment"] = [rfm_segment(r, f, m) for r, f, m in zip(c.r_score, c.f_score, c.m_score)]
    c["rfm_segment_order"] = c["rfm_segment"].map({s: i + 1 for i, s in enumerate(RFM_ORDER)})
    c["customer_type"] = np.where(c["total_orders"] > 1, "Repeat", "One-time")
    for col in ["total_sales", "total_profit"]:
        c[col] = c[col].round(2)
    c = c.rename(columns={"Customer ID": "customer_id", "Customer Name": "customer_name", "Segment": "segment"})
    for col in ["first_order_date", "last_order_date"]:
        c[col] = c[col].dt.strftime("%Y-%m-%d")
    return c


def build_product(df: pd.DataFrame) -> pd.DataFrame:
    p = (df.groupby(["Product ID", "Product Name", "Category", "Sub-Category"])
           .agg(total_sales=("Sales", "sum"), total_profit=("Profit", "sum")).reset_index()
           .sort_values("total_sales", ascending=False).reset_index(drop=True))
    p["cum_sales_share"] = p["total_sales"].cumsum() / p["total_sales"].sum()
    prev = p["cum_sales_share"].shift(fill_value=0)
    p["abc_class"] = np.select([prev < ABC_A, prev < ABC_B], ["A", "B"], default="C")
    p = p.sort_values(["Product ID", "Product Name"]).reset_index(drop=True)
    p.insert(0, "product_key", np.arange(1, len(p) + 1))
    p = p.rename(columns={"Product ID": "product_id", "Product Name": "product_name",
                          "Category": "category", "Sub-Category": "sub_category"})
    p["total_sales"] = p["total_sales"].round(2)
    p["total_profit"] = p["total_profit"].round(2)
    p["cum_sales_share"] = p["cum_sales_share"].round(4)
    return p


def build_geography(df: pd.DataFrame) -> pd.DataFrame:
    g = (df[["City", "State", "Country", "Region", "Market"]].drop_duplicates()
         .sort_values(["Market", "Country", "State", "City"]).reset_index(drop=True))
    g.insert(0, "geography_key", np.arange(1, len(g) + 1))
    return g.rename(columns=lambda c: snake(c) if c != "geography_key" else c)


def build_date(start: str, end: str) -> pd.DataFrame:
    d = pd.DataFrame({"date": pd.date_range(start, end, freq="D")})
    d["date_key"] = d["date"].dt.strftime("%Y%m%d").astype(int)
    d["year"] = d["date"].dt.year
    d["quarter_num"] = d["date"].dt.quarter
    d["quarter_name"] = "Q" + d["quarter_num"].astype(str)
    d["year_quarter"] = d["year"].astype(str) + " Q" + d["quarter_num"].astype(str)
    d["month_num"] = d["date"].dt.month
    d["month_name"] = d["date"].dt.month_name()
    d["month_short"] = d["date"].dt.strftime("%b")
    d["year_month"] = d["date"].dt.strftime("%Y-%m")
    d["year_month_sort"] = d["year"] * 100 + d["month_num"]
    d["week_of_year"] = d["date"].dt.isocalendar().week.astype(int)
    d["day_of_month"] = d["date"].dt.day
    d["weekday_num"] = d["date"].dt.weekday + 1
    d["weekday_name"] = d["date"].dt.day_name()
    d["weekday_short"] = d["date"].dt.strftime("%a")
    d["is_weekend"] = (d["weekday_num"] >= 6).astype(int)
    d["date"] = d["date"].dt.strftime("%Y-%m-%d")
    return d[["date_key", "date", "year", "quarter_num", "quarter_name", "year_quarter", "month_num",
              "month_name", "month_short", "year_month", "year_month_sort", "week_of_year",
              "day_of_month", "weekday_num", "weekday_name", "weekday_short", "is_weekend"]]


def main() -> None:
    df = pd.read_csv(CLEAN_FILE, parse_dates=["Order Date", "Ship Date"], dtype={"Postal Code": str})

    dim_customer = build_customer(df)
    dim_product = build_product(df)
    dim_geo = build_geography(df)
    dim_date = build_date(f"{df['Order Date'].dt.year.min()}-01-01", f"{df['Order Date'].dt.year.max()}-12-31")

    # surrogate keys onto the fact table
    f = df.merge(dim_product[["product_key", "product_id", "product_name"]],
                 left_on=["Product ID", "Product Name"], right_on=["product_id", "product_name"], how="left")
    gk = dim_geo.rename(columns={"city": "City", "state": "State", "country": "Country",
                                 "region": "Region", "market": "Market"})
    f = f.merge(gk[["geography_key", "City", "State", "Country", "Region", "Market"]],
                on=["City", "State", "Country", "Region", "Market"], how="left")
    assert f["product_key"].notna().all() and f["geography_key"].notna().all()

    fact = pd.DataFrame({
        "row_id": f["Row ID"], "order_id": f["Order ID"],
        "order_date": f["Order Date"].dt.strftime("%Y-%m-%d"), "ship_date": f["Ship Date"].dt.strftime("%Y-%m-%d"),
        "date_key": f["Order Date"].dt.strftime("%Y%m%d").astype(int),
        "customer_id": f["Customer ID"], "product_key": f["product_key"].astype(int),
        "geography_key": f["geography_key"].astype(int),
        "ship_mode": f["Ship Mode"], "ship_mode_order": f["Ship Mode"].map({m: i + 1 for i, m in enumerate(SHIP_MODE_ORDER)}),
        "order_priority": f["Order Priority"], "order_priority_order": f["Order Priority"].map({m: i + 1 for i, m in enumerate(PRIORITY_ORDER)}),
        "sales": f["Sales"], "quantity": f["Quantity"], "discount": f["Discount"], "profit": f["Profit"],
        "shipping_cost": f["Shipping Cost"], "cost": f["Cost"],
        "sales_before_discount": f["Sales Before Discount"], "discount_amount": f["Discount Amount"],
        "ship_days": f["Ship Days"], "discount_band": f["Discount Band"],
        "discount_band_order": f["Discount Band"].map({m: i + 1 for i, m in enumerate(DISCOUNT_LABELS)}),
        "is_loss_making": f["Is Loss Making"],
    }).sort_values("row_id").reset_index(drop=True)

    out = {"fact_sales": fact, "dim_customer": dim_customer, "dim_product": dim_product,
           "dim_geography": dim_geo, "dim_date": dim_date}
    for name, frame in out.items():
        frame.to_csv(PROCESSED_DIR / f"{name}.csv", index=False)
        print(f"{name:14s} {len(frame):>6,} rows x {frame.shape[1]} cols")

    # referential-integrity checks
    assert set(fact["customer_id"]) <= set(dim_customer["customer_id"])
    assert set(fact["date_key"]) <= set(dim_date["date_key"])
    assert dim_customer["customer_id"].is_unique and dim_product["product_key"].is_unique
    assert abs(fact["sales"].sum() - df["Sales"].sum()) < 1e-6
    print("Integrity checks passed.")
    print(dim_customer["rfm_segment"].value_counts().to_string())
    print(dim_product["abc_class"].value_counts().to_string())


if __name__ == "__main__":
    main()
