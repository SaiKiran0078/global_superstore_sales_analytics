# Data

| Folder | Contents | Produced by |
|---|---|---|
| `raw/` | `global_superstore_orders_raw.tsv` - original extract, **never edited** | source |
| `interim/` | `orders_clean.csv` - typed, validated, feature-engineered flat table | `src/01_clean_data.py` |
| `processed/` | Star schema: `fact_sales`, `dim_customer`, `dim_product`, `dim_geography`, `dim_date` (.csv) - consumed by SQL and Power BI | `src/02_build_model.py` |

## Provenance

- **Dataset:** Global Superstore - a public retail sales data set (orders of Furniture, Office Supplies and Technology to Consumer, Corporate and Home Office customers worldwide) widely used for analytics training.
- **This extract:** 1,000 order lines from Jan 2011 to Dec 2014 (979 orders, 654 customers, 960 products, 90 countries), kept small so the repository clones and runs in seconds.
- **Raw layout:** tab-separated, decimal comma (`45,06`), `m/d/yy` dates, an unnamed index column and 80% empty `Postal Code` - all handled in `01_clean_data.py`.
- **Licence / usage:** the data originate from a public training data set and are included for educational and portfolio purposes. The repository's MIT licence covers the code and documentation, not the underlying data. If you redistribute, keep this attribution.
- **Not company data:** conclusions illustrate analytical method; they are not statements about a real business.

## Using a different or larger file

The pipeline expects the raw column layout above. To run it on the full Global Superstore (about 51k lines) or your own export: adjust the delimiter, decimal and date format parsing at the top of `src/01_clean_data.py`, keep the same column names, then rerun `python run_pipeline.py`. Everything downstream (star schema, charts, SQL, Power BI) rebuilds from the processed CSVs.

## Regenerating

`python run_pipeline.py` deletes nothing in `raw/` and rewrites `interim/`, `processed/`, `reports/tables/` and `reports/figures/`. Outputs are deterministic.
