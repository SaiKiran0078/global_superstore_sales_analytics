# 08 - Power BI Report Pages Guide

A page-by-page walkthrough of the Power BI report. All screenshots are exported from **Power BI Desktop** (`reports/Global_Superstore_PowerBI_Report.pdf`, split into one PNG per page in `reports/powerbi-pages/`).

**Reading tips**

- Pages 1-6 carry four synced slicers (**Year, Market, Customer Segment, Product Category**). Every visual responds to them. Page 7 has no slicers.
- Colour grammar: navy = neutral, teal = good, amber = watch, coral = loss.
- **Year-over-year cards need a Year selected.** With *Year = All*, "same period last year" is the whole date range shifted back one year, so the cards compare 2011-2014 with 2010-2013 and show inflated growth (for example Sales YoY +42.6%). Select a single year (for example 2014: sales +3.4%, profit -48.7%) to read them correctly.
- Navigation: use the buttons on the left rail.

---

## 1. Executive Overview
![Executive Overview](../reports/powerbi-pages/01_executive-overview.png)

**Question:** How healthy is the business?
**Contents:** six headline KPI cards (sales $244K, profit $28K, margin 11.5%, 979 orders, 654 customers, AOV $249), six year-over-year cards, monthly sales vs profit margin, sales by category, sales and profit by market, top 10 countries by sales, sales and profit by year, and sales by customer segment.
**Read it as:** the United States leads on sales ($41K) yet markets such as EU and APAC convert more of their sales into profit; Consumer is over half of sales.

## 2. Sales & Time Trends
![Sales and Time Trends](../reports/powerbi-pages/02_sales-and-time-trends.png)

**Question:** What is the momentum and seasonality?
**Contents:** YTD, prior-year YTD, rolling-12-month, QTD, YoY and MoM cards; monthly sales with a 3-month moving average; cumulative YTD sales by year; a year x month heat-map; sales and profit by quarter; seasonality by month; weekday pattern.
**Read it as:** compare the four year lines in the cumulative chart to see whether a year is ahead or behind; Q4, and November in particular, is the peak.

## 3. Product Performance
![Product Performance](../reports/powerbi-pages/03_product-performance.png)

**Question:** Which products make and lose money?
**Contents:** products sold (960), units (3,388), average selling price, average discount, loss-making line %, margin; profit by sub-category; category > sub-category treemap; sales-vs-margin bubble chart; top 10 products by sales; 10 least profitable products; sales and profit by ABC class.
**Read it as:** Phones, Chairs and Bookcases lead profit; Binders sit at the bottom; ABC class A (265 products) generates about 80% of sales.

## 4. Customer Insights
![Customer Insights](../reports/powerbi-pages/04_customer-insights.png)

**Question:** Who buys, and who is slipping away?
**Contents:** customers, new customers, repeat %, orders per customer, sales per customer, at-risk customers; customers and sales by RFM segment; new vs returning customers by year; sales and AOV/margin by segment; top 10 customers table.
**Read it as:** Champions (73 customers) drive the largest share of sales ($78K); the largest group by count is Hibernating / Lost (171); only 35% of customers order more than once.

## 5. Geographic Analysis
![Geographic Analysis](../reports/powerbi-pages/05_geographic-analysis.png)

**Question:** Where do we win and lose?
**Contents:** countries served (90), loss-making countries (22), sales, profit, margin and customers; bubble map of sales by country coloured by market; Market > Region > Country drill-down matrix; top 10 countries by profit; 10 least profitable countries; margin by market.
**Read it as:** the US earns a 1.4% margin versus 10-15% in most other markets (Canada's 35.5% rests on few orders); Nigeria, Pakistan and Turkey are the largest loss makers.

## 6. Discounts & Shipping
![Discounts and Shipping](../reports/powerbi-pages/06_discounts-and-shipping.png)

**Question:** Where is profit leaking?
**Contents:** average discount (14.4%), discount given ($51K), loss-making line % (25.5%), loss amount (-$21K), average ship days (3.9), shipping % of sales (11.0%); margin by discount band; sales vs loss-making lines by band; discount creep by year; discount vs margin by sub-category; ship mode speed vs cost; order-priority table.
**Read it as:** margin turns negative above a 20% discount, and the average discount and loss rate both rose between 2011 and 2014.

## 7. Business Insights
![Business Insights](../reports/powerbi-pages/07_business-insights.png)

**Question:** What does it all mean, and what should we do?
**Contents:** a key-message banner, six KPI cards, six insight cards (profit leak, growth vs profit, products, geography, customers, seasonality and shipping) each ending in an action, and three evidence charts.
