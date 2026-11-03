"""Step 1 - Data cleaning & validation.

Reads the raw Global Superstore extract, fixes types (European decimal commas,
m/d/yy dates), validates business rules, engineers row-level features and writes
`data/interim/orders_clean.csv` plus a machine-readable data-quality report.
"""
import json
import numpy as np
import pandas as pd
from config import RAW_FILE, CLEAN_FILE, TABLES_DIR, DISCOUNT_BINS, DISCOUNT_LABELS


def load_raw() -> pd.DataFrame:
    return pd.read_csv(RAW_FILE, sep="\t", dtype=str)


def clean(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    report: dict = {"raw_rows": len(df), "raw_columns": df.shape[1]}

    # 1. drop pandas index artefact and trim whitespace -----------------------
    df = df.drop(columns=[c for c in df.columns if c.startswith("Unnamed")])
    df.columns = [c.strip() for c in df.columns]
    for c in df.columns:
        df[c] = df[c].str.strip()

    # 2. missing values -------------------------------------------------------
    report["missing_before"] = {c: int(v) for c, v in df.isna().sum().items() if v}

    # 3. type conversion --------------------------------------------------------
    for c in ["Sales", "Discount", "Profit", "Shipping Cost"]:
        df[c] = pd.to_numeric(df[c].str.replace(",", ".", regex=False), errors="coerce")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce").astype("Int64")
    df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%y")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%m/%d/%y")
    df["Row ID"] = df["Row ID"].astype(int)
    # Postal code is 80% empty (only populated for US rows) -> kept as text, not modelled
    df["Postal Code"] = df["Postal Code"].str.replace(r"\.0$", "", regex=True)

    # 4. duplicates -------------------------------------------------------------
    report["duplicate_row_ids"] = int(df["Row ID"].duplicated().sum())
    report["duplicate_full_rows"] = int(df.drop(columns=["Row ID"]).duplicated().sum())
    df = df.drop_duplicates(subset=["Row ID"]).copy()

    # 5. business-rule validation ----------------------------------------------
    checks = {
        "ship_date_before_order_date": int((df["Ship Date"] < df["Order Date"]).sum()),
        "non_positive_sales": int((df["Sales"] <= 0).sum()),
        "non_positive_quantity": int((df["Quantity"] <= 0).sum()),
        "discount_outside_0_1": int((~df["Discount"].between(0, 1)).sum()),
        "negative_shipping_cost": int((df["Shipping Cost"] < 0).sum()),
        "null_numeric_after_parse": int(df[["Sales", "Discount", "Profit", "Shipping Cost"]].isna().sum().sum()),
    }
    report["validation_failures"] = checks

    # 6. referential consistency ---------------------------------------------------
    report["consistency"] = {
        "customer_id_with_multiple_names": int((df.groupby("Customer ID")["Customer Name"].nunique() > 1).sum()),
        "customer_id_with_multiple_segments": int((df.groupby("Customer ID")["Segment"].nunique() > 1).sum()),
        "product_id_with_multiple_names": int((df.groupby("Product ID")["Product Name"].nunique() > 1).sum()),
        "product_id_with_multiple_subcategories": int((df.groupby("Product ID")["Sub-Category"].nunique() > 1).sum()),
        "country_with_multiple_markets": int((df.groupby("Country")["Market"].nunique() > 1).sum()),
    }

    # 6b. fix: a country mapped to two markets/regions -> use the modal (majority) mapping
    fixed = 0
    # (United States legitimately spans 4 sales regions, so it is excluded for Region)
    for col in ["Market", "Region"]:
        modal = df.groupby("Country")[col].agg(lambda s: s.mode().iloc[0])
        wrong = df[col] != df["Country"].map(modal)
        if col == "Region":
            wrong &= df["Country"] != "United States"
        fixed += int(wrong.sum())
        df.loc[wrong, col] = df.loc[wrong, "Country"].map(modal)
    report["country_market_region_rows_standardised"] = fixed

    # 7. feature engineering --------------------------------------------------------
    df["Ship Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
    df["Cost"] = (df["Sales"] - df["Profit"]).round(4)
    df["Profit Margin"] = (df["Profit"] / df["Sales"]).round(4)
    df["Sales Before Discount"] = (df["Sales"] / (1 - df["Discount"]).replace(0, np.nan)).fillna(df["Sales"]).round(4)
    df.loc[df["Discount"] >= 1, "Sales Before Discount"] = df["Sales"]
    df["Discount Amount"] = (df["Sales Before Discount"] - df["Sales"]).round(4)
    df["Unit Price"] = (df["Sales Before Discount"] / df["Quantity"]).round(4)
    df["Shipping Cost % Sales"] = (df["Shipping Cost"] / df["Sales"]).round(4)
    df["Discount Band"] = pd.cut(df["Discount"], bins=DISCOUNT_BINS, labels=DISCOUNT_LABELS).astype(str)
    df["Is Loss Making"] = (df["Profit"] < 0).astype(int)
    df["Order Year"] = df["Order Date"].dt.year
    df["Order Quarter"] = df["Order Date"].dt.quarter
    df["Order Month"] = df["Order Date"].dt.month
    df["Order Weekday"] = df["Order Date"].dt.day_name()

    # 8. outlier flags (flagged, NOT removed - they are genuine transactions) ---------
    for col in ["Sales", "Profit"]:
        q1, q3 = df[col].quantile([0.25, 0.75])
        iqr = q3 - q1
        df[f"{col} Outlier"] = ((df[col] < q1 - 1.5 * iqr) | (df[col] > q3 + 1.5 * iqr)).astype(int)
    report["outlier_flags"] = {"sales_outliers": int(df["Sales Outlier"].sum()),
                               "profit_outliers": int(df["Profit Outlier"].sum())}

    report["clean_rows"] = len(df)
    report["date_range"] = [str(df["Order Date"].min().date()), str(df["Order Date"].max().date())]
    report["postal_code_missing_pct"] = round(df["Postal Code"].isna().mean() * 100, 1)
    return df.sort_values(["Order Date", "Row ID"]).reset_index(drop=True), report


def main() -> None:
    df, report = clean(load_raw())
    df.to_csv(CLEAN_FILE, index=False)
    (TABLES_DIR / "data_quality_report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    print(f"\nSaved {len(df):,} rows -> {CLEAN_FILE}")


if __name__ == "__main__":
    main()
