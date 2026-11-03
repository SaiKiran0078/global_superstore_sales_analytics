# 06 - Power BI Guide

The report is stored as a **Power BI Project (`.pbip`)**: plain-text, Git-friendly, and reviewable in pull requests.

```
powerbi/
├── SalesAnalytics.pbip                       <- double-click this
├── SalesAnalytics.SemanticModel/             <- data model (TMDL): 5 tables, 4 relationships, 73 measures
│   ├── definition.pbism
│   └── definition/
│       ├── model.tmdl, database.tmdl, expressions.tmdl, relationships.tmdl
│       └── tables/ fact_sales, dim_date, dim_customer, dim_product, dim_geography, _Measures (.tmdl)
└── SalesAnalytics.Report/                    <- report (PBIR): 7 pages, 201 visual elements
    ├── definition.pbir                       <- points to the semantic model by relative path
    ├── definition/ report.json, pages/<page>/page.json, pages/<page>/visuals/<id>/visual.json
    └── StaticResources/RegisteredResources/GlobalSuperstoreTheme.json
```

## Requirements

- **Power BI Desktop** (current release, Windows).
- If Desktop reports that the project format is not enabled: *File > Options and settings > Options > Preview features* and enable **Power BI Project (.pbip) save option** and the **enhanced report format (PBIR)** / **TMDL** options (names vary slightly between releases), then restart.
- The data are plain CSVs, so no gateway, database or credentials are needed.

## Open the report (3 steps)

1. **Clone/download** the repository (keep the folder structure intact; the CSVs in `data/processed/` are already included).
2. **Open** `powerbi/SalesAnalytics.pbip` in Power BI Desktop.
3. **Point the model at your data folder.**
   *Home > Transform data > Edit parameters* -> set **`DataFolder`** to the absolute path of `data\processed\` **with a trailing backslash**, for example
   `C:\Users\you\projects\global-superstore-sales-analytics\data\processed\`
   Click OK, then **Apply changes / Refresh**.

   (Alternative: edit the `DataFolder` line in `powerbi/SalesAnalytics.SemanticModel/definition/expressions.tmdl` before opening.)

Use **Save** as usual; Desktop writes changes back into these text files, so `git diff` shows exactly what changed.

## Smoke test (confirm DAX matches Python/SQL)

With no slicers selected, *Executive Overview* should show:

| Card | Expected |
|---|---|
| Total Sales | $243,960 |
| Total Profit | $28,009 |
| Profit Margin % | 11.5% |
| Total Orders | 979 |
| Total Customers | 654 |
| Avg Order Value | $249 |

Select **Year = 2014**: Sales $72,872, margin 8.0%, Sales YoY +3.4%, Profit YoY -48.7%. If these match, the model, relationships and time intelligence are working.

## Report pages

All pages share a navigation rail (left), four synchronised slicers (Year, Market, Customer Segment, Product Category) and a consistent colour grammar (navy = neutral, teal = good, amber = watch, coral = loss).

| # | Page | Purpose | Key visuals |
|---|---|---|---|
| 1 | **Executive Overview** | One-glance health check | 6 KPI cards (Sales, Profit, Margin, Orders, Customers, AOV) + 6 YoY cards; monthly sales vs margin combo; sales by category (donut); sales and profit by market; top 10 countries; sales and profit by year; sales by segment |
| 2 | **Sales & Time Trends** | Momentum and seasonality | YTD, PY YTD, Rolling 12M, QTD, YoY, MoM cards; monthly sales with 3-month moving average; cumulative YTD by year (line per year); **year x month heat-map** (conditional colour); quarterly sales and profit; seasonality by month; weekday pattern |
| 3 | **Product Performance** | What makes and loses money | Profit by sub-category; treemap category > sub-category; **sales vs margin scatter** (bubble = orders); top 10 products; 10 least profitable products; sales and profit by ABC class |
| 4 | **Customer Insights** | Who buys and who is slipping | Customers and sales by **RFM segment**; new vs returning customers by year; sales by segment; AOV and margin by segment; top 10 customers table with RFM segment; repeat %, at-risk, sales per customer cards |
| 5 | **Geographic Analysis** | Where we win and lose | Bubble **map** of sales by country (coloured by market); Market > Region > Country **drill-down matrix**; top 10 and 10 least profitable countries; margin by market; countries served and loss-making countries cards |
| 6 | **Discounts & Shipping** | The profit-leak page | Margin by discount band; sales vs loss-making line % by band; **discount creep by year**; discount vs margin scatter by sub-category; ship mode speed vs cost; by order priority matrix; loss amount, discount given, shipping % cards |
| 7 | **Business Insights** | The story and the actions | Key-message banner; 6 KPI cards (sales, profit, margin, loss-making line %, loss amount, shipping %); six insight cards (profit leak, growth vs profit, products, geography, customers, seasonality and shipping), each ending in an action; evidence charts: margin by discount band, profit by sub-category, margin by market. Static narrative figures cover the full dataset (no slicers), so they match this documentation. |

## Theme

`GlobalSuperstoreTheme.json` (registered resource) defines the 8-colour data palette (navy `#0B2545`, teal `#13A89E`, amber `#F5A623`, coral `#E4572E`, blue `#3E7CB1`, slate `#8D99AE`, green `#4CAF7A`, mauve `#B08EA2`), Segoe UI typography and semantic good/neutral/bad colours. The same palette is used in the Python charts so static and interactive visuals look like one product.

## Measures

73 measures in 7 folders - see [`07_dax_measure_catalog.md`](07_dax_measure_catalog.md). Highlights:

- **Time intelligence:** `Sales PY`, `Sales YoY %`, `Sales YTD`, `Sales QTD`, `Sales MoM %`, `Sales 3M Moving Avg`, `Sales Rolling 12M`, `Cumulative Sales`.
- **Customers:** `New Customers`, `Returning Customers`, `Repeat Customer %`, `Champion Customers`, `At-Risk Customers`.
- **Profit and discount:** `Discount Rate % (Value-Weighted)`, `Loss-Making Line %`, `Loss Amount`, `Profit on >30% Discount Lines`.
- **Top-N helpers:** `RANKX`-based `Top 10 Product Sales`, `Bottom 10 Country Profit`, ... so Top/Bottom-N visuals respond to slicers.
- **Conditional formatting:** `Profit Color`, `Margin Color`, `Sales Heat Color` return hex codes bound to visual formatting.

## Screenshots and PDF export

Export the report with *File > Export > Export to PDF*, save it as `reports/Global_Superstore_PowerBI_Report.pdf`, and split it into one PNG per page in `reports/powerbi-pages/` (for example `pdftoppm -r 150 -png report.pdf page`). The README and [`08_report_pages_guide.md`](08_report_pages_guide.md) display these images.

## Troubleshooting

### PBIP fails to open with `Property QueryGroup of object "expression DataFolder" refers to an object which cannot be found`

This project version removes an orphaned `queryGroup: Parameters` declaration from `SalesAnalytics.SemanticModel/definition/expressions.tmdl`. The expression was assigned to a query group that was not defined anywhere in the project, so Power BI Desktop could not deserialize the semantic model. Keep the `DataFolder` parameter expression, but do not add the `queryGroup: Parameters` line back unless a matching query group is defined.


| Symptom | Fix |
|---|---|
| "File not found" / empty tables on refresh | `DataFolder` is wrong or lacks the trailing `\`. Re-enter it under *Edit parameters*. |
| Visuals show "Can't display this visual" | Refresh data first; then check *Model view* that the 4 relationships exist. |
| Month names sort alphabetically | Check that `Month` is sorted by `Month Num` (*Column tools > Sort by column*); the model sets this by default. |
| Map visual is blank | Enable the map visual in *Options > Security > Map and filled map visuals* (organisation policy may disable it). |
| Numbers differ from the smoke test | A slicer or cross-filter is active; clear all slicers. |
| Desktop will not open the `.pbip` | Enable the preview features listed under *Requirements*, or update Desktop. |

## Notes on how this project was produced

The `.pbip` was authored as code (TMDL and PBIR JSON), and its structure was machine-checked: every field referenced by every visual exists in the model, every visual sits inside its page canvas, and slicers/navigation are wired up. Opening it in Power BI Desktop is the final verification - if Desktop flags a formatting property from a newer or older schema, resave the report once and commit the normalised files.
