# 01 - Business Problem, Stakeholders & KPIs

## Context

Global Superstore is a multinational retailer selling **Furniture, Office Supplies and Technology** to Consumer, Corporate and Home Office customers across 7 markets and 90 countries (2011-2014 in this extract). Leadership sees revenue growing but profit that is volatile, and has no single view of *where* money is made or lost.

## Business problem

> Sales are growing (~7% CAGR) but profit is not keeping pace: 2014 margin fell to 8.0% from 16.1% in 2013. Which products, markets, customers and pricing decisions explain this, and what should the business change first?

## Stakeholders and what each needs

| Stakeholder | Decision they make | Where in this project |
|---|---|---|
| CEO / Head of Sales | Growth and margin targets, market priorities | Power BI *Executive Overview*, `05_insights_and_recommendations.md` |
| Commercial / Pricing manager | Discount policy and price floors | *Discounts & Shipping* page, notebook section 8, SQL Q22-Q23 |
| Category / Merchandising manager | Range, de-listing, reprice | *Product Performance* page, ABC analysis |
| Marketing / CRM | Retention, win-back, segmentation | *Customer Insights* page, RFM tables |
| Regional directors | Market investment, loss-making countries | *Geographic Analysis* page |
| Supply chain / Logistics | Shipping mode mix and cost | *Discounts & Shipping* page, SQL Q24-Q25 |

## Business questions answered

| # | Question | Method | Output |
|---|---|---|---|
| 1 | How big is the business and is it growing profitably? | KPIs, YoY, CAGR | Overview page, `yearly_performance.csv` |
| 2 | When do customers buy? Is there seasonality? | Monthly/quarterly trend, seasonality index, weekday | Time Trends page, fig 02-05 |
| 3 | Which categories and sub-categories make or lose money? | Profit/margin ranking, sales-vs-margin scatter | Product page, fig 06-07 |
| 4 | Do a few products carry the business? | Pareto / ABC classification | fig 09, `abc_classification.csv` |
| 5 | Which markets and countries are strong or loss-making? | Market / region / country P&L | Geographic page, fig 10-11 |
| 6 | Who are the best customers and who is slipping away? | RFM segmentation, Pareto, cohort retention | Customer page, fig 13-15 |
| 7 | Is discounting profitable? Where is the break-even? | Discount bands, correlation, hypothesis tests, what-if | Discounts page, fig 16-19 |
| 8 | Does shipping speed or cost affect profitability? | Ship-mode and priority analysis | fig 20-21 |
| 9 | What should we expect in 2015? | Trend x seasonality forecast with back-test | fig 23, forecast CSV |

## KPI definitions

| KPI | Definition | Why it matters |
|---|---|---|
| Net Sales | Sum of `Sales` (already net of discount) | Top-line size |
| Profit | Sum of `Profit` (after COGS, discount and shipping, as supplied in the source) | Bottom-line health |
| Profit Margin % | Profit / Net Sales | Efficiency, comparable across segments |
| Orders / Customers | Distinct `Order ID` / `Customer ID` | Volume and reach |
| Average Order Value | Net Sales / Orders | Basket size |
| Avg Discount % | Mean `Discount` per order line | Pricing discipline |
| Loss-making line % | Share of lines with `Profit < 0` | Leakage indicator |
| Shipping cost % of sales | Shipping cost / Net Sales | Fulfilment efficiency |
| Repeat customer % | Customers with more than one order / all customers | Loyalty |
| YoY % | (Current - same period last year) / same period last year | Growth |

## Success criteria for the project

- Every KPI above defined identically in Python, SQL and DAX; Python and SQL results are verified to match (see `docs/04_methodology_and_limitations.md`).
- Each finding has a quantified size and a recommended action.
- Report usable by a non-technical decision-maker: 7 pages (incl. a Business Insights summary page), 4 global slicers, consistent colour semantics (teal = good, amber = watch, coral = loss).
