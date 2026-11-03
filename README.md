<div align="center">

<img src="docs/images/project-banner.png" alt="Global Superstore Sales Analytics banner" width="100%" />

# 🛒 Global Superstore Sales Analytics

### Turning retail sales data into profit-focused business decisions

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/SQL-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQL" />
  <img src="https://img.shields.io/badge/Power%20BI-PBIP%20%7C%20DAX-F2C811?style=for-the-badge&logo=powerbi&logoColor=222222" alt="Power BI" />
  <img src="https://img.shields.io/badge/pandas-Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas" />
  <img src="https://img.shields.io/badge/License-MIT-2EA44F?style=for-the-badge" alt="MIT license" />
</p>

<p>
  <img src="https://img.shields.io/badge/Report%20pages-7-13A89E" alt="7 pages" />
  <img src="https://img.shields.io/badge/DAX%20measures-73-3E7CB1" alt="73 DAX measures" />
  <img src="https://img.shields.io/badge/SQL%20scripts-6-F5A623" alt="6 SQL scripts" />
  <img src="https://img.shields.io/badge/Figures-23-E4572E" alt="23 figures" />
  <img src="https://img.shields.io/badge/Status-Complete-2EA44F" alt="Status" />
</p>

*An end-to-end retail analytics case study: data preparation ➜ star-schema modelling ➜ SQL & Python analysis ➜ forecasting ➜ a 7-page interactive Power BI report with a dedicated **Business Insights** page.*

[🎯 Overview](#-project-overview) · [📊 Snapshot](#-business-snapshot) · [🖥️ Power BI](#️-power-bi-report) · [💡 Insights](#-key-business-insights) · [📄 PDFs](#-pdf-reports) · [🚀 Quick start](#-quick-start) · [🗂️ Structure](#️-repository-structure)

</div>

---

## 🎯 Project overview

> **The problem:** revenue alone is a misleading scorecard. Sales can rise while profit shrinks because of heavy discounting, unprofitable products, costly shipping or weak markets.

This project analyses a **1,000-row Global Superstore training extract (2011–2014)** to find *where money is made, where it leaks, and what management should do about it*.

| 🧩 Layer | 🔧 What was done | 🧰 Tools |
|---|---|---|
| **Prepare** | Cleaning, validation, data-quality report | Python · pandas |
| **Model** | Fact table + 4 dimensions (star schema) | CSV · SQLite |
| **Analyse** | KPIs, time series, ABC, RFM, cohorts, discount & shipping analysis, forecast, statistical tests | SQL · Python |
| **Visualise** | 7-page report, 73 DAX measures, custom theme | Power BI (PBIP/TMDL/PBIR) |
| **Communicate** | PDF report, insights doc, recommendations | Markdown · PDF |

<div align="center">
  <img src="docs/images/analytics-workflow.png" alt="End-to-end analytics workflow" width="100%" />
</div>

> ⚠️ **Dataset scope:** this is a 1,000-row training extract, not a complete company dataset. Findings are illustrative; see [`data/README.md`](data/README.md) for provenance.

---

## 📊 Business snapshot

| 💰 Net sales | 📈 Net profit | 🎯 Margin | 🧾 Orders | 👥 Customers |
|:---:|:---:|:---:|:---:|:---:|
| **$243,960** | **$28,009** | **11.5%** | **979** | **654** |

| 🌍 Countries | 🛍️ Products | 🧮 Avg order value | 🚨 Loss-making lines | 🚚 Shipping / sales |
|:---:|:---:|:---:|:---:|:---:|
| **90** | **960** | **$249** | **25.5%** | **11.0%** |

<sub>Loss-making *lines* are not the same as loss-making orders or customers.</sub>

---

## 🖥️ Power BI report

The report has **seven pages** that share one navigation rail, four synced slicers (Year · Market · Customer Segment · Product Category) and one colour grammar: 🟦 navy = neutral · 🟩 teal = good · 🟧 amber = watch · 🟥 coral = loss.

<p align="center">
  <a href="reports/Global_Superstore_PowerBI_Report.pdf"><b>📄 View the full Power BI report (PDF)</b></a> &nbsp;·&nbsp;
  <a href="docs/08_report_pages_guide.md"><b>📖 Page-by-page guide</b></a> &nbsp;·&nbsp;
  <a href="powerbi/SalesAnalytics.pbip"><b>📊 Open the .pbip project</b></a>
</p>

| # | Page | Question it answers |
|:-:|---|---|
| 1 | [1 · Executive Overview](#page-1) | How healthy is the business? |
| 2 | [2 · Sales & Time Trends](#page-2) | What is the momentum and seasonality? |
| 3 | [3 · Product Performance](#page-3) | Which products make and lose money? |
| 4 | [4 · Customer Insights](#page-4) | Who buys, and who is slipping away? |
| 5 | [5 · Geographic Analysis](#page-5) | Where do we win and lose? |
| 6 | [6 · Discounts & Shipping](#page-6) | Where is profit leaking? |
| 7 | [💡 7 · Business Insights ✨ *new*](#page-7) | What does it all mean, and what should we do? |

> 📸 All seven pages below are **exported from Power BI Desktop**. Pages are shown with all slicers on *All*. The year-over-year cards need a single Year selected to be meaningful (see the [guide](docs/08_report_pages_guide.md)).

<a id="page-1"></a>
### 🏠 1 · Executive Overview

**How healthy is the business?** Headline KPIs, year-over-year cards, monthly sales vs margin, category / market / segment mix, top countries.

<img src="reports/powerbi-pages/01_executive-overview.png" alt="1 · Executive Overview page" width="100%" />

<a id="page-2"></a>
### 📅 2 · Sales & Time Trends

**What is the momentum and seasonality?** YTD / rolling-12M / QTD cards, 3-month moving average, cumulative YTD by year, year × month heat-map, quarterly, monthly and weekday patterns.

<img src="reports/powerbi-pages/02_sales-and-time-trends.png" alt="2 · Sales & Time Trends page" width="100%" />

<a id="page-3"></a>
### 📦 3 · Product Performance

**Which products make and lose money?** Profit by sub-category, category treemap, sales-vs-margin bubbles, top 10 and 10 least profitable products, ABC classes.

<img src="reports/powerbi-pages/03_product-performance.png" alt="3 · Product Performance page" width="100%" />

<a id="page-4"></a>
### 👥 4 · Customer Insights

**Who buys, and who is slipping away?** RFM segments, new vs returning customers, segment value, repeat rate, top 10 customers.

<img src="reports/powerbi-pages/04_customer-insights.png" alt="4 · Customer Insights page" width="100%" />

<a id="page-5"></a>
### 🌍 5 · Geographic Analysis

**Where do we win and lose?** Bubble map, Market › Region › Country drill-down, top / bottom countries by profit, margin by market.

<img src="reports/powerbi-pages/05_geographic-analysis.png" alt="5 · Geographic Analysis page" width="100%" />

<a id="page-6"></a>
### 🏷️ 6 · Discounts & Shipping

**Where is profit leaking?** Margin by discount band, discount creep, discount vs margin by sub-category, ship-mode speed vs cost, order priority.

<img src="reports/powerbi-pages/06_discounts-and-shipping.png" alt="6 · Discounts & Shipping page" width="100%" />

<a id="page-7"></a>
### 💡 7 · Business Insights ✨ *new*

**What does it all mean, and what should we do?** A key-message banner, six KPI cards, six insight cards (each ending in a concrete **action**) and three evidence charts. This page has no slicers, so its figures always show the full dataset.

<img src="reports/powerbi-pages/07_business-insights.png" alt="Business Insights page" width="100%" />

<details>
<summary><b>🔎 Extra Python-generated analytical previews (not Power BI; click to expand)</b></summary>

<img src="reports/powerbi-preview/01_monthly-sales-trend.png" alt="Monthly trend" width="100%" />
<img src="reports/powerbi-preview/07-sales-forecast-scenario.png" alt="Forecast scenario" width="100%" />
<img src="reports/powerbi-preview/03-profit-by-subcategory.png" alt="Profit by sub-category" width="100%" />
<img src="reports/powerbi-preview/08-loss-by-subcategory.png" alt="Loss-making sub-categories" width="100%" />
<img src="reports/powerbi-preview/05-customer-rfm-segments.png" alt="RFM segments" width="100%" />
<img src="reports/powerbi-preview/06-market-performance.png" alt="Market performance" width="100%" />
<img src="reports/powerbi-preview/04-discount-band-performance.png" alt="Discount bands" width="100%" />

</details>

---

## 💡 Key business insights

| | Insight | Evidence | 🎬 Recommended action |
|:-:|---|---|---|
| 🔥 | **Discounts above 20% destroy margin** | No discount earns **25.4%** margin; 21–40% → **−17.6%**; >60% → **−133%**. 255 loss lines cost **$20.7K ≈ 74% of total profit**. | Cap discounts at 20–30%; manager approval above it. |
| 📉 | **Growth without profit** | 2014 sales **+3.4%**, profit **−48.7%**; margin **16.1% → 8.0%** while average discount rose **12.8% → 15.0%**. | Floor-margin rule and monthly margin tracking. |
| 📦 | **Two problem sub-categories** | **Binders −$2.1K (−15%)**; Tables break even. Phones (+$7.6K), Chairs, Bookcases carry profit. "B" class earns only 2.1%. | Reprice Binders & Tables; review the B-class range. |
| 🇺🇸 | **The US sells most but earns 1.4%** | $40.7K sales → $0.6K profit; **22 of 90** countries lose money (Nigeria −$2.4K, Pakistan −$1.8K, Turkey −$1.5K). | Audit US pricing; set country discount ceilings. |
| 👥 | **Customer value is concentrated** | Top 20% of customers ≈ **70%** of sales; Champions = 32%; only **35%** reorder; at-risk groups hold ~$57K. | Win-back campaign; second-order incentive. |
| 🗓️ | **Strong Q4 seasonality** | Q4 = **31.8%** of sales; November peak (**$13.9K**, Nov 2014). | Build stock and capacity before September. |
| 🚚 | **Speed costs money** | Same Day = **17.1%** of sales vs **8.5%** Standard. | Same Day fee or minimum order. |

> 🧪 **Decision caution:** these are hypotheses from a small extract. Associations are not proof of causation — validate on the full dataset and with controlled tests before rollout. Margin differences by segment and ship mode were **not** statistically significant.

---

## 📄 PDF reports

| Report | What's inside |
|---|---|
| [📊 Power BI report export](reports/Global_Superstore_PowerBI_Report.pdf) | All 7 Power BI pages exactly as rendered in Power BI Desktop |
| [📑 Analytics report](reports/Global_Superstore_Sales_Analytics_Report.pdf) | Methodology, findings, recommendations and limitations |

---

## 🖼️ Analysis gallery

<table>
  <tr>
    <td><img src="reports/figures/03_yearly_performance.png" alt="Yearly performance" /></td>
    <td><img src="reports/figures/16_discount_bands.png" alt="Discount bands" /></td>
  </tr>
  <tr>
    <td><img src="reports/figures/09_product_pareto_abc.png" alt="Product Pareto / ABC" /></td>
    <td><img src="reports/figures/13_rfm_segments.png" alt="RFM segments" /></td>
  </tr>
  <tr>
    <td><img src="reports/figures/15_cohort_retention.png" alt="Cohort retention" /></td>
    <td><img src="reports/figures/23_sales_forecast.png" alt="2015 sales forecast" /></td>
  </tr>
</table>

All 23 figures live in [`reports/figures/`](reports/figures) and 27 result tables in [`reports/tables/`](reports/tables).

---

## 🧱 Data model

<div align="center">
  <img src="docs/images/star-schema.png" alt="Star-schema data model" width="80%" />
</div>

One fact table (`fact_sales`) joined to `dim_date`, `dim_customer`, `dim_product` and `dim_geography`. See [`docs/03_data_model.md`](docs/03_data_model.md) and the [data dictionary](docs/02_data_dictionary.md).

---

## 🧰 Skills demonstrated

| Area | Tools & methods |
|---|---|
| 🧹 Data preparation | Python, pandas, validation rules, data-quality report |
| 🧱 Modelling | Star schema, surrogate keys, SQLite |
| 🧮 SQL | Joins, CTEs, window functions, KPI queries (6 scripts) |
| 📈 Analytics | Profitability, ABC, RFM, cohorts, seasonality, forecasting, Spearman / Mann-Whitney / Kruskal-Wallis tests |
| 📊 BI | Power BI Project (PBIP), DAX time intelligence, drill-down, conditional formatting, custom theme |
| 🗣️ Communication | KPI storytelling, insight → action framing, documentation |

---

## 🚀 Quick start

**Requirements:** Python 3.10+, and Power BI Desktop (Windows) for the interactive report.

```bash
# 1. Clone
git clone https://github.com/SaiKiran0078/global-superstore-sales-analytics.git
cd global-superstore-sales-analytics

# 2. Environment
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

# 3. Run the full pipeline (clean ➜ model ➜ analyse ➜ SQL demo)
python run_pipeline.py          # add --no-sql to skip the SQLite demo
```

### 📊 Open the Power BI report

1. Open `powerbi/SalesAnalytics.pbip` in Power BI Desktop.
2. Set the `DataFolder` parameter to your local `data/processed/` path (with a trailing slash) — see [`docs/06_power_bi_guide.md`](docs/06_power_bi_guide.md).
3. Refresh, then check the smoke-test numbers (Sales $243,960 · Profit $28,009 · Margin 11.5%).
4. Use the left navigation rail to visit all **seven** pages, ending on **Business Insights**.

---

## 🗂️ Repository structure

```text
global-superstore-sales-analytics/
├── 📁 data/
│   ├── raw/                     # source training extract
│   ├── interim/                 # cleaned intermediate data
│   └── processed/               # fact + dimension tables, SQLite DB
├── 📁 .github/                  # CI workflow, issue & PR templates
├── 📁 docs/
│   ├── images/                  # banner, workflow and schema diagrams
│   └── 01…08_*.md               # problem, dictionary, model, method, insights, Power BI, DAX, page guide
├── 📁 notebooks/                # guided walkthrough
├── 📁 powerbi/
│   ├── SalesAnalytics.pbip
│   ├── SalesAnalytics.SemanticModel/   # TMDL model, 73 measures
│   └── SalesAnalytics.Report/          # PBIR report, 7 pages
├── 📁 reports/
│   ├── figures/                 # 23 analytical charts
│   ├── tables/                  # 27 result tables
│   ├── powerbi-pages/           # 🖼️ one PNG per Power BI page (from the PDF export)
│   │   ├── 01_executive-overview.png
│   │   ├── 02_sales-and-time-trends.png
│   │   ├── 03_product-performance.png
│   │   ├── 04_customer-insights.png
│   │   ├── 05_geographic-analysis.png
│   │   ├── 06_discounts-and-shipping.png
│   │   └── 07_business-insights.png
│   ├── powerbi-preview/         # extra Python-generated previews
│   ├── Global_Superstore_PowerBI_Report.pdf        # Power BI export
│   └── Global_Superstore_Sales_Analytics_Report.pdf # analytics report
├── 📁 sql/                      # 6 business-analysis scripts
├── 📁 src/                      # cleaning, modelling, analysis
├── run_pipeline.py · requirements.txt
├── CONTRIBUTING.md · CHANGELOG.md · LICENSE
└── README.md
```

---

## 📖 Documentation

| Doc | Purpose |
|---|---|
| [01 · Business problem & KPIs](docs/01_business_problem_and_kpis.md) | Questions and metric definitions |
| [02 · Data dictionary](docs/02_data_dictionary.md) | Every column explained |
| [03 · Data model](docs/03_data_model.md) | Star schema and relationships |
| [04 · Methodology & limitations](docs/04_methodology_and_limitations.md) | How it was done, and its limits |
| [05 · Insights & recommendations](docs/05_insights_and_recommendations.md) | Findings and action plan |
| [06 · Power BI guide](docs/06_power_bi_guide.md) | Setup, pages, troubleshooting |
| [07 · DAX measure catalog](docs/07_dax_measure_catalog.md) | All 73 measures |
| [08 · Report pages guide](docs/08_report_pages_guide.md) | Every Power BI page explained with screenshots |

---

## ⚠️ Limitations & responsible use

- 📉 1,000-row extract (2011–2014): not a production dataset.
- 🔗 Results are descriptive; correlation is not causation.
- 🔮 The 2015 forecast (~$85.5K) is a scenario; its back-test is no better than a seasonal-naive model.
- 🔬 Small country, product and customer groups give unstable margins (e.g. Canada's 35.5%).
- ✅ Validate on the full source data before commercial decisions.

## 📜 License & data

Code: [MIT License](LICENSE). The dataset may carry separate terms — see [`data/README.md`](data/README.md).

<div align="center">

**⭐ If this project helped you, consider giving it a star!**

*Built by [SaiKiran](https://github.com/SaiKiran0078) · Data Analytics Portfolio*

</div>
