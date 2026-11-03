# DAX Measure Catalogue

All **73 measures** live in the `_Measures` table of the semantic model (`powerbi/SalesAnalytics.SemanticModel/definition/tables/_Measures.tmdl`), organised into display folders. This page is generated from the TMDL so it always matches the model.

> Conventions: `PY` = same period prior year (`SAMEPERIODLASTYEAR`), every ratio uses `DIVIDE()` to avoid divide-by-zero errors, variables (`VAR`) are used wherever an expression is reused, and colour measures return hex codes for conditional formatting.

## 1 Core KPIs

| Measure | Purpose | Format |
|---|---|---|
| `Total Sales` | Net sales after discount. | `\$#,0` |
| `Total Profit` | Profit after cost of goods, discount and shipping. | `\$#,0` |
| `Profit Margin %` | Total Profit / Total Sales. | `0.0%` |
| `Total Orders` | Distinct order IDs. | `#,0` |
| `Total Customers` | Distinct customers who ordered. | `#,0` |
| `Units Sold` | Total quantity. | `#,0` |
| `Avg Order Value` | Sales per order (AOV). | `\$#,0` |
| `Profit per Order` | Average profit earned per order. | `\$#,0` |
| `Sales per Customer` | Average revenue per active customer. | `\$#,0` |
| `Avg Orders per Customer` | Order frequency. | `0.00` |
| `Avg Selling Price per Unit` | Net sales per unit. | `\$#,0.00` |
| `Total Cost` | Sales minus profit. | `\$#,0` |
| `Products Sold` | Distinct products with sales. | `#,0` |
| `Countries Served` | Countries with at least one sale in the current filter context. | `#,0` |

**Total Sales**
```dax
Total Sales =
SUM(fact_sales[Sales])
```

**Total Profit**
```dax
Total Profit =
SUM(fact_sales[Profit])
```

**Profit Margin %**
```dax
Profit Margin % =
DIVIDE([Total Profit], [Total Sales])
```

**Total Orders**
```dax
Total Orders =
DISTINCTCOUNT(fact_sales[Order ID])
```

**Total Customers**
```dax
Total Customers =
DISTINCTCOUNT(fact_sales[Customer ID])
```

**Units Sold**
```dax
Units Sold =
SUM(fact_sales[Quantity])
```

**Avg Order Value**
```dax
Avg Order Value =
DIVIDE([Total Sales], [Total Orders])
```

**Profit per Order**
```dax
Profit per Order =
DIVIDE([Total Profit], [Total Orders])
```

**Sales per Customer**
```dax
Sales per Customer =
DIVIDE([Total Sales], [Total Customers])
```

**Avg Orders per Customer**
```dax
Avg Orders per Customer =
DIVIDE([Total Orders], [Total Customers])
```

**Avg Selling Price per Unit**
```dax
Avg Selling Price per Unit =
DIVIDE([Total Sales], [Units Sold])
```

**Total Cost**
```dax
Total Cost =
SUM(fact_sales[Cost])
```

**Products Sold**
```dax
Products Sold =
DISTINCTCOUNT(fact_sales[Product Key])
```

**Countries Served**
```dax
Countries Served =
COUNTROWS(FILTER(VALUES(dim_geography[Country]), [Total Sales] > 0))
```

## 2 Time Intelligence

| Measure | Purpose | Format |
|---|---|---|
| `Sales PY` | Sales in the same period last year. | `\$#,0` |
| `Profit PY` | Profit in the same period last year. | `\$#,0` |
| `Orders PY` | Orders in the same period last year. | `#,0` |
| `Customers PY` | Customers in the same period last year. | `#,0` |
| `AOV PY` | Average order value last year. | `\$#,0` |
| `Sales YoY %` | Year-over-year sales growth. | `▲ 0.0%;▼ 0.0%;0.0%` |
| `Profit YoY %` | Year-over-year profit growth (uses |PY| so a negative base does not flip the sign). | `▲ 0.0%;▼ 0.0%;0.0%` |
| `Orders YoY %` | Year-over-year order growth. | `▲ 0.0%;▼ 0.0%;0.0%` |
| `Customers YoY %` | Year-over-year growth in active customers. | `▲ 0.0%;▼ 0.0%;0.0%` |
| `AOV YoY %` | Year-over-year change in average order value. | `▲ 0.0%;▼ 0.0%;0.0%` |
| `Margin Change vs PY (pts)` | Profit-margin change vs last year in percentage points. | `▲ 0.0%;▼ 0.0%;0.0%` |
| `Sales YoY Change` | Absolute sales change vs last year. | `\$#,0;-\$#,0` |
| `Sales YTD` | Year-to-date sales. | `\$#,0` |
| `Sales PY YTD` | Year-to-date sales for the prior year. | `\$#,0` |
| `Sales QTD` | Quarter-to-date sales. | `\$#,0` |
| `Sales MoM %` | Month-over-month sales growth. | `▲ 0.0%;▼ 0.0%;0.0%` |
| `Sales 3M Moving Avg` | Average monthly sales over the trailing 3 months. | `\$#,0` |
| `Sales Rolling 12M` | Trailing-twelve-month sales. | `\$#,0` |
| `Cumulative Sales` | Running total of sales across the selected date range. | `\$#,0` |

**Sales PY**
```dax
Sales PY =
CALCULATE([Total Sales], SAMEPERIODLASTYEAR(dim_date[Date]))
```

**Profit PY**
```dax
Profit PY =
CALCULATE([Total Profit], SAMEPERIODLASTYEAR(dim_date[Date]))
```

**Orders PY**
```dax
Orders PY =
CALCULATE([Total Orders], SAMEPERIODLASTYEAR(dim_date[Date]))
```

**Customers PY**
```dax
Customers PY =
CALCULATE([Total Customers], SAMEPERIODLASTYEAR(dim_date[Date]))
```

**AOV PY**
```dax
AOV PY =
DIVIDE([Sales PY], [Orders PY])
```

**Sales YoY %**
```dax
Sales YoY % =
VAR _py = [Sales PY]
RETURN IF(NOT ISBLANK(_py), DIVIDE([Total Sales] - _py, _py))
```

**Profit YoY %**
```dax
Profit YoY % =
VAR _py = [Profit PY]
RETURN IF(NOT ISBLANK(_py), DIVIDE([Total Profit] - _py, ABS(_py)))
```

**Orders YoY %**
```dax
Orders YoY % =
VAR _py = [Orders PY]
RETURN IF(NOT ISBLANK(_py), DIVIDE([Total Orders] - _py, _py))
```

**Customers YoY %**
```dax
Customers YoY % =
VAR _py = [Customers PY]
RETURN IF(NOT ISBLANK(_py), DIVIDE([Total Customers] - _py, _py))
```

**AOV YoY %**
```dax
AOV YoY % =
VAR _py = [AOV PY]
RETURN IF(NOT ISBLANK(_py), DIVIDE([Avg Order Value] - _py, _py))
```

**Margin Change vs PY (pts)**
```dax
Margin Change vs PY (pts) =
VAR _pm = DIVIDE([Profit PY], [Sales PY])
RETURN IF(NOT ISBLANK(_pm), [Profit Margin %] - _pm)
```

**Sales YoY Change**
```dax
Sales YoY Change =
VAR _py = [Sales PY]
RETURN IF(NOT ISBLANK(_py), [Total Sales] - _py)
```

**Sales YTD**
```dax
Sales YTD =
TOTALYTD([Total Sales], dim_date[Date])
```

**Sales PY YTD**
```dax
Sales PY YTD =
CALCULATE([Sales YTD], SAMEPERIODLASTYEAR(dim_date[Date]))
```

**Sales QTD**
```dax
Sales QTD =
TOTALQTD([Total Sales], dim_date[Date])
```

**Sales MoM %**
```dax
Sales MoM % =
VAR _pm = CALCULATE([Total Sales], DATEADD(dim_date[Date], -1, MONTH))
RETURN IF(NOT ISBLANK(_pm), DIVIDE([Total Sales] - _pm, _pm))
```

**Sales 3M Moving Avg**
```dax
Sales 3M Moving Avg =
VAR _window = DATESINPERIOD(dim_date[Date], MAX(dim_date[Date]), -3, MONTH)
VAR _months = CALCULATE(DISTINCTCOUNT(dim_date[Year-Month]), _window)
RETURN DIVIDE(CALCULATE([Total Sales], _window), _months)
```

**Sales Rolling 12M**
```dax
Sales Rolling 12M =
CALCULATE([Total Sales], DATESINPERIOD(dim_date[Date], MAX(dim_date[Date]), -12, MONTH))
```

**Cumulative Sales**
```dax
Cumulative Sales =
CALCULATE([Total Sales], FILTER(ALLSELECTED(dim_date[Date]), dim_date[Date] <= MAX(dim_date[Date])))
```

## 3 Customers

| Measure | Purpose | Format |
|---|---|---|
| `New Customers` | Customers whose very first order falls inside the selected period. | `#,0` |
| `Returning Customers` | Active customers who first ordered before the selected period. | `#,0` |
| `Repeat Customers (Lifetime)` | Customers with more than one order in the whole data set. | `#,0` |
| `Repeat Customer %` | Share of customers who ordered more than once. | `0.0%` |
| `Champion Customers` | Customers in the RFM Champions segment. | `#,0` |
| `At-Risk Customers` | High-value customers that have not ordered recently. | `#,0` |

**New Customers**
```dax
New Customers =
VAR _start = MIN(dim_date[Date])
VAR _end = MAX(dim_date[Date])
RETURN CALCULATE(DISTINCTCOUNT(fact_sales[Customer ID]), FILTER(dim_customer, dim_customer[First Order Date] >= _start && dim_customer[First Order Date] <= _end))
```

**Returning Customers**
```dax
Returning Customers =
[Total Customers] - [New Customers]
```

**Repeat Customers (Lifetime)**
```dax
Repeat Customers (Lifetime) =
CALCULATE(DISTINCTCOUNT(fact_sales[Customer ID]), dim_customer[Total Orders] > 1)
```

**Repeat Customer %**
```dax
Repeat Customer % =
DIVIDE([Repeat Customers (Lifetime)], [Total Customers])
```

**Champion Customers**
```dax
Champion Customers =
CALCULATE([Total Customers], dim_customer[RFM Segment] = "Champions")
```

**At-Risk Customers**
```dax
At-Risk Customers =
CALCULATE([Total Customers], dim_customer[RFM Segment] IN {"At Risk", "Can't Lose Them"})
```

## 4 Profit & Discount

| Measure | Purpose | Format |
|---|---|---|
| `Avg Discount %` | Simple average discount per order line. | `0.0%` |
| `Gross Sales (Before Discount)` | List-price sales before discounts. | `\$#,0` |
| `Discount Given ($)` | Dollar value of discounts given. | `\$#,0` |
| `Discount Rate % (Value-Weighted)` | Discount dollars as a share of gross sales. | `0.0%` |
| `Order Lines` | Number of order lines. | `#,0` |
| `Loss-Making Lines` | Order lines with negative profit. | `#,0` |
| `Loss-Making Line %` | Share of order lines that lose money. | `0.0%` |
| `Loss Amount` | Total profit on loss-making lines (negative number). | `\$#,0;-\$#,0` |
| `Lines Over 30% Discount` | Order lines discounted by more than 30%. | `#,0` |
| `Profit on >30% Discount Lines` | Profit earned on lines discounted by more than 30%. | `\$#,0;-\$#,0` |
| `Sales Share %` | Share of total sales in the current selection. | `0.0%` |
| `Profit Share %` | Share of total profit in the current selection. | `0.0%` |
| `Loss-Making Countries` | Countries with negative total profit. | `#,0` |

**Avg Discount %**
```dax
Avg Discount % =
AVERAGE(fact_sales[Discount])
```

**Gross Sales (Before Discount)**
```dax
Gross Sales (Before Discount) =
SUM(fact_sales[Sales Before Discount])
```

**Discount Given ($)**
```dax
Discount Given ($) =
SUM(fact_sales[Discount Amount])
```

**Discount Rate % (Value-Weighted)**
```dax
Discount Rate % (Value-Weighted) =
DIVIDE([Discount Given ($)], [Gross Sales (Before Discount)])
```

**Order Lines**
```dax
Order Lines =
COUNTROWS(fact_sales)
```

**Loss-Making Lines**
```dax
Loss-Making Lines =
CALCULATE(COUNTROWS(fact_sales), fact_sales[Is Loss Making] = 1)
```

**Loss-Making Line %**
```dax
Loss-Making Line % =
DIVIDE([Loss-Making Lines], [Order Lines])
```

**Loss Amount**
```dax
Loss Amount =
CALCULATE([Total Profit], fact_sales[Profit] < 0)
```

**Lines Over 30% Discount**
```dax
Lines Over 30% Discount =
CALCULATE(COUNTROWS(fact_sales), fact_sales[Discount] > 0.3)
```

**Profit on >30% Discount Lines**
```dax
Profit on >30% Discount Lines =
CALCULATE([Total Profit], fact_sales[Discount] > 0.3)
```

**Sales Share %**
```dax
Sales Share % =
DIVIDE([Total Sales], CALCULATE([Total Sales], ALLSELECTED()))
```

**Profit Share %**
```dax
Profit Share % =
DIVIDE([Total Profit], CALCULATE([Total Profit], ALLSELECTED()))
```

**Loss-Making Countries**
```dax
Loss-Making Countries =
COUNTROWS(FILTER(VALUES(dim_geography[Country]), [Total Profit] < 0))
```

## 5 Shipping

| Measure | Purpose | Format |
|---|---|---|
| `Avg Ship Days` | Average days between order and shipment. | `0.0` |
| `Shipping Cost` | Total shipping cost. | `\$#,0` |
| `Shipping Cost % of Sales` | Shipping cost as a share of sales. | `0.0%` |
| `Express Share %` | Share of lines shipped Same Day or First Class. | `0.0%` |

**Avg Ship Days**
```dax
Avg Ship Days =
AVERAGE(fact_sales[Ship Days])
```

**Shipping Cost**
```dax
Shipping Cost =
SUM(fact_sales[Shipping Cost])
```

**Shipping Cost % of Sales**
```dax
Shipping Cost % of Sales =
DIVIDE([Shipping Cost], [Total Sales])
```

**Express Share %**
```dax
Express Share % =
DIVIDE(CALCULATE(COUNTROWS(fact_sales), fact_sales[Ship Mode] IN {"Same Day", "First Class"}), COUNTROWS(fact_sales))
```

## 6 Rankings (Top-N helpers)

| Measure | Purpose | Format |
|---|---|---|
| `Product Rank (Sales)` | Rank of the product by sales in the current selection. | `0` |
| `Product Rank (Profit, Worst First)` | Rank of the product by profit, lowest first. | `0` |
| `Country Rank (Sales)` | Rank of the country by sales. | `0` |
| `Country Rank (Profit)` | Rank of the country by profit, highest first. | `0` |
| `Country Rank (Profit, Worst First)` | Rank of the country by profit, lowest first. | `0` |
| `Customer Rank (Sales)` | Rank of the customer by sales. | `0` |
| `Top 10 Product Sales` | Sales for the 10 best-selling products only (others BLANK). | `\$#,0` |
| `Bottom 10 Product Profit` | Profit for the 10 least profitable products only. | `\$#,0;-\$#,0` |
| `Top 10 Country Sales` | Sales for the 10 best-selling countries only. | `\$#,0` |
| `Top 10 Country Profit` | Profit for the 10 most profitable countries only. | `\$#,0;-\$#,0` |
| `Bottom 10 Country Profit` | Profit for the 10 least profitable countries only. | `\$#,0;-\$#,0` |
| `Top 10 Customer Sales` | Sales for the 10 largest customers only. | `\$#,0` |
| `Top 10 Customer Profit` | Profit for the 10 largest customers only. | `\$#,0;-\$#,0` |
| `Top 10 Customer Orders` | Orders for the 10 largest customers only. | `#,0` |

**Product Rank (Sales)**
```dax
Product Rank (Sales) =
RANKX(ALLSELECTED(dim_product[Product Name]), [Total Sales], , DESC, Dense)
```

**Product Rank (Profit, Worst First)**
```dax
Product Rank (Profit, Worst First) =
RANKX(ALLSELECTED(dim_product[Product Name]), [Total Profit], , ASC, Dense)
```

**Country Rank (Sales)**
```dax
Country Rank (Sales) =
RANKX(ALLSELECTED(dim_geography[Country]), [Total Sales], , DESC, Dense)
```

**Country Rank (Profit)**
```dax
Country Rank (Profit) =
RANKX(ALLSELECTED(dim_geography[Country]), [Total Profit], , DESC, Dense)
```

**Country Rank (Profit, Worst First)**
```dax
Country Rank (Profit, Worst First) =
RANKX(ALLSELECTED(dim_geography[Country]), [Total Profit], , ASC, Dense)
```

**Customer Rank (Sales)**
```dax
Customer Rank (Sales) =
RANKX(ALLSELECTED(dim_customer), [Total Sales], , DESC, Dense)
```

**Top 10 Product Sales**
```dax
Top 10 Product Sales =
IF([Product Rank (Sales)] <= 10, [Total Sales])
```

**Bottom 10 Product Profit**
```dax
Bottom 10 Product Profit =
IF([Product Rank (Profit, Worst First)] <= 10, [Total Profit])
```

**Top 10 Country Sales**
```dax
Top 10 Country Sales =
IF([Country Rank (Sales)] <= 10, [Total Sales])
```

**Top 10 Country Profit**
```dax
Top 10 Country Profit =
IF([Country Rank (Profit)] <= 10, [Total Profit])
```

**Bottom 10 Country Profit**
```dax
Bottom 10 Country Profit =
IF([Country Rank (Profit, Worst First)] <= 10, [Total Profit])
```

**Top 10 Customer Sales**
```dax
Top 10 Customer Sales =
IF([Customer Rank (Sales)] <= 10, [Total Sales])
```

**Top 10 Customer Profit**
```dax
Top 10 Customer Profit =
IF([Customer Rank (Sales)] <= 10, [Total Profit])
```

**Top 10 Customer Orders**
```dax
Top 10 Customer Orders =
IF([Customer Rank (Sales)] <= 10, [Total Orders])
```

## 7 Conditional Formatting

| Measure | Purpose | Format |
|---|---|---|
| `Profit Color` | Hex colour: coral for losses, teal for profits. | - |
| `Margin Color` | Hex colour by margin band: <0 coral, <10% amber, otherwise teal. | - |
| `Sales Heat Color` | Five-step teal heat-map colour for the Year x Month matrix. | - |

**Profit Color**
```dax
Profit Color =
IF([Total Profit] < 0, "#E4572E", "#13A89E")
```

**Margin Color**
```dax
Margin Color =
VAR _m = [Profit Margin %]
RETURN IF(ISBLANK(_m), "#8D99AE", IF(_m < 0, "#E4572E", IF(_m < 0.1, "#F5A623", "#13A89E")))
```

**Sales Heat Color**
```dax
Sales Heat Color =
VAR _v = [Total Sales]
VAR _max = CALCULATE(MAXX(VALUES(dim_date[Year-Month]), [Total Sales]), ALLSELECTED(dim_date))
VAR _r = DIVIDE(_v, _max)
RETURN SWITCH(TRUE(), ISBLANK(_v), "#FFFFFF", _r >= 0.8, "#2FB0A5", _r >= 0.6, "#5EC4BB", _r >= 0.4, "#8FD6CF", _r >= 0.2, "#BDE7E3", "#E8F6F5")
```
