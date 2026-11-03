# 04 - Methodology & Limitations

## Pipeline

```
data/raw/*.tsv --01_clean_data.py--> data/interim/orders_clean.csv --02_build_model.py--> data/processed/*.csv (star schema)
                                                                                                 |
                                   03_analysis.py -> reports/figures + reports/tables <----------+----> sql/*.sql (SQLite)
                                                                                                 +----> powerbi/ (PBIP, DAX)
```

All steps are deterministic: re-running them produces byte-identical tables.

## 1. Cleaning & validation (`src/01_clean_data.py`)

1. Remove the stray index column, trim whitespace.
2. Parse decimal commas (`45,06` -> 45.06) and `m/d/yy` dates; cast IDs and quantities.
3. Drop duplicate `Row ID`s (none found).
4. Hard business-rule checks: ship >= order date, sales > 0, quantity > 0, discount in [0,1], shipping cost >= 0, no nulls after parsing - **all pass**.
5. Consistency checks: one name/segment per customer; one market per country. Two rows with a conflicting market/region were standardised to the country's modal mapping (US excluded for region because it legitimately spans four sales regions).
6. Feature engineering: ship days, cost, margin, pre-discount sales, discount amount, discount band, loss flag, calendar attributes.
7. Outliers flagged by the 1.5 x IQR rule but **kept** - large orders and big losses are real business events.

## 2. Star-schema build (`src/02_build_model.py`)

Surrogate keys, dimension tables, a full calendar table, and referential-integrity assertions (every fact key exists in its dimension; fact sales total equals the cleaned total).

### RFM segmentation

| Score | Rule |
|---|---|
| Recency (R) | Quintile rank of days since last order (5 = most recent) |
| Frequency (F) | 1 order = 1, 2 orders = 3, 3+ orders = 5 (the sample is too sparse for quintiles; most customers order once or twice) |
| Monetary (M) | Quintile rank of lifetime sales (5 = highest) |

Segments (9): **Champions** (R>=4, avg F/M>=4), **Loyal** (R>=3, F/M>=3.5), **Potential Loyalists** (R>=4, F/M>=2.5), **New / Recent** (R>=4), **Needs Attention** (R=3, F/M>=2.5), **Can't Lose Them** (R<=2, F/M>=4), **At Risk** (R<=2, F/M>=2.5), **About to Sleep** (R=3), **Hibernating / Lost** (rest). The same scores are recomputed in pure SQL (Q15) as an independent check.

### ABC classification

Products ranked by sales; **A** = products up to 80% cumulative sales, **B** = next 15%, **C** = last 5%.

## 3. Analysis (`src/03_analysis.py`, notebook, SQL)

| Area | Techniques |
|---|---|
| KPIs | Totals, ratios, medians (order value is right-skewed, so the median is reported next to the mean) |
| Time | Monthly/quarterly/yearly aggregation, YoY, CAGR, 3-month moving average, seasonality index (calendar-month mean / overall monthly mean), year x month heat map, weekday pattern, anomaly month detection |
| Product | Sub-category profit and margin, sales-vs-margin scatter, top/bottom products, Pareto/ABC |
| Geography | Market, region, country ranking, loss-making countries |
| Customer | Segment comparison, RFM, Pareto concentration, new vs returning, annual cohort retention, top customers |
| Discount | Discount bands, discount creep by year, margin by category x band, Spearman correlation, **what-if cap at 30%** |
| Shipping | Mode and priority vs days, cost % of sales, margin |
| Statistics | Spearman correlation matrix; Kruskal-Wallis (margin by segment, by ship mode); Mann-Whitney U (profit of discounted vs undiscounted lines) |
| Forecast | Quarterly linear trend x seasonal index, 80% interval, **back-tested** against seasonal-naive and flat-mean benchmarks |

## 4. Cross-tool reconciliation

KPIs are computed independently in Python (`key_metrics.json`) and SQL (`sql/02_business_kpis.sql`) and **match exactly**: Net Sales $243,960, Profit $28,009, margin 11.5%, 979 orders, 654 customers; year, discount-band and other cuts also match. The SQL suite (25 queries) executes end to end via `python sql/run_sql_demo.py`. The DAX measures (`_Measures.tmdl`) use the same definitions; DAX cannot be executed outside Power BI Desktop, so after opening the report confirm that the Executive Overview cards show these same figures (see `docs/06_power_bi_guide.md`, section *Smoke test*).

## Limitations (read before quoting a number)

1. **Sample size.** The extract has 1,000 order lines. Large effects (discount vs margin, rho = -0.68, p < 1e-100) are robust. Small-cell estimates (a single country, a sub-category with ~20 lines such as Tables, Canada's 35% margin from a handful of orders) are noisy and should be treated as directional.
2. **Forecast is a planning range, not a promise.** On the 2014 back-test the trend x seasonality model (MAPE 24.5%) did **not** beat the simple seasonal-naive benchmark (23.6%), though it beat a flat average (32.4%). With only 16 quarters of history, treat the 2015 figure (about $85K, with an 80% band of roughly +/-$4-5K per quarter) as a scenario. Monthly forecasting was rejected: the series is too noisy (back-test error above 50%).
3. **Profit is as supplied.** The source `Profit` already nets COGS, discount and shipping; we cannot decompose it further or audit it.
4. **Discount what-if is an upper bound.** The "+$18K" from capping discounts at 30% assumes those lines would still sell at a non-negative margin; in reality some volume would be lost.
5. **Association, not causation.** Heavier discounts coincide with losses; some products may be discounted *because* they were already unprofitable. A controlled price test is the next step.
6. **Cohort/retention** uses annual cohorts on a short window; later cohorts have less time to repeat.
7. **Public demo dataset.** Global Superstore is a published training dataset, not live company data; conclusions illustrate method and business reasoning.
8. **Statistical tests**: Kruskal-Wallis found **no significant** margin difference across segments (p = 0.13) or ship modes (p = 0.73). We report these as non-findings rather than over-reading the descriptive gaps.
