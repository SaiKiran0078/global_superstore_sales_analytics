# 05 - Insights & Recommendations

Data: Global Superstore extract, 1,000 order lines, Jan 2011 - Dec 2014. All figures USD. Charts referenced as `reports/figures/NN_*.png`.

> These findings are also summarised on the **Business Insights** page of the Power BI report (page 7) - see `reports/powerbi-pages/07_business-insights.png`.

## Executive summary

- The business earned **$243,960 in net sales and $28,009 in profit (11.5% margin)** over 979 orders and 654 customers.
- Sales grew at a **7.4% CAGR**, but **2014 profit halved** (-49% vs 2013) as margin dropped from 16.1% to 8.0%.
- **Discounting is the single biggest profit leak.** Any discount above 20% turns the line loss-making; 25.5% of lines lose money, and those losses (-$20.7K) equal **74% of total profit**.
- Revenue and profit are concentrated: the top 20% of customers deliver **~70%** of sales, and the top 20% of products **72%**.
- The **US is the largest market by country yet earns only 1.4% margin**; 22 of 90 countries lose money.

## Findings

### 1. Growth is real; profitability is not following (fig 03)

| Year | Sales | YoY | Profit | Margin |
|---|---|---|---|---|
| 2011 | $58.8K | - | $4.8K | 8.2% |
| 2012 | $41.8K | -28.8% | $6.0K | 14.3% |
| 2013 | $70.5K | +68.5% | $11.4K | 16.1% |
| 2014 | $72.9K | +3.4% | $5.8K | 8.0% |

2014 growth was almost flat while profit fell by half. The same period shows discount creep: average discount rose from 12.8% (2011) to 15.0% (2014), the share of lines discounted >30% rose from 15.3% to 23.6%, and the loss-making line rate from 21.6% to 28.5% (fig 16).

### 2. Discounts above 20% destroy margin (fig 16-19)

| Discount band | Lines | Margin | Share of lines losing money |
|---|---|---|---|
| None | 564 | **25.4%** | 0% |
| 1-20% | 208 | 16.1% | 23% |
| 21-40% | 92 | -17.6% | 79% |
| 41-60% | 91 | -59.4% | 98% |
| >60% | 45 | -133.0% | 100% |

Spearman rho between discount and margin is -0.68. The median undiscounted line earns +$17.40; the median discounted line loses $3.39 (Mann-Whitney p < 1e-59). 209 lines discounted above 30% generate 12.6% of sales but **-$18.2K of profit**.

**Recommendation:** introduce a 20-30% discount ceiling with manager approval above it, and a floor-margin rule. Upper-bound profit uplift if those losses were eliminated: **up to +$18K over the four years (about +65% on total profit)**; plan on a fraction of this because some volume would be lost.

### 3. Products: few winners, two problem sub-categories (fig 06-09)

- Most profitable sub-categories: **Phones ($7.6K), Chairs ($4.8K), Bookcases ($4.4K)**.
- **Binders lose $2.1K (-15% margin)** on $13.9K of sales (121 lines, 18% average discount); **Tables break even** ($14.5K sales, ~$0 profit, 21% average discount, 45% of lines lose money).
- ABC: 265 "A" products make 80% of sales at a 13.7% margin; the 283 "B" products earn only a **2.1% margin** - the weak middle of the range.
- Technology has the best category margin (14.7%) and Office Supplies the worst (6.9%).

**Recommendation:** cap discounts on Binders and Tables first (highest discount, lowest margin); review the B-class range for repricing or de-listing; protect A-class availability.

### 4. Seasonality: plan for Q3-Q4 (fig 04-05)

Q4 delivers 31.8% of annual sales. November is the peak month (index 1.81, record $13.9K in Nov 2014), followed by September (1.46) and December (1.32); January-May is soft (index 0.61-0.77).

**Recommendation:** build inventory and fulfilment capacity ahead of September; schedule promotions in the soft Jan-May window instead of discounting in peak months when demand is already strong.

### 5. Geography: the US problem and the loss-making tail (fig 10-11)

| Market | Sales | Margin |
|---|---|---|
| APAC | $61.0K | 10.8% |
| EU | $59.0K | 14.6% |
| LATAM | $43.0K | 13.8% |
| US | $40.7K | **1.4%** |
| EMEA | $17.3K | 10.5% |
| Africa | $16.5K | 13.2% |
| Canada | $6.5K | 35.5% (small base) |

The US is the largest country by sales but earns almost nothing. 22 countries are loss-making; the worst are **Nigeria (-$2.4K), Pakistan (-$1.8K), Turkey (-$1.5K), Honduras (-$0.7K) and Argentina (-$0.5K)**. France ($4.9K profit), India ($3.2K), China ($2.8K) and Germany ($2.5K) are the profit engines.

**Recommendation:** audit US discounting and pricing; set country-level discount ceilings for the loss-making tail; double down on EU and North Asia. Treat Canada's margin cautiously (few orders).

### 6. Customers: protect Champions, win back At-Risk (fig 12-15)

- **Champions: 73 customers (11% of the base) = 32% of sales.** At-Risk plus Can't-Lose-Them: 91 customers = 23% of sales and a ~900-day average gap since their last order for At-Risk.
- Top 20% of customers = 69.9% of sales. Only 35% of customers ever order twice; year-after retention is 15% (2011 cohort), 22% (2012), 20% (2013).
- Consumer is the largest segment ($128K) but the lowest margin (9.2%) vs Corporate 14.5% and Home Office 13.4%; Home Office has the highest order value ($296). The margin differences between segments are **not statistically significant** (Kruskal-Wallis p = 0.13) - do not over-interpret.

**Recommendation:** a win-back campaign targeted at Can't-Lose-Them and At-Risk accounts (about $57K of historical sales); loyalty / second-order incentives for the 65% one-time buyers; key-account treatment for Champions.

### 7. Shipping: faster costs more, margin gap not proven (fig 20-21)

Shipping is 11.0% of sales overall. Same Day costs 17.1% of sales and First Class 16.8%, versus 8.5% for Standard. Critical-priority orders ship in 2.0 days at 22.9% shipping cost vs 8.0% for Medium. Margin differences between ship modes are **not statistically significant** (p = 0.73), and shipping cost correlates strongly with order value.

**Recommendation:** keep expedited shipping for genuinely critical orders; consider a fee or minimum order for Same Day where shipping exceeds 17% of sales.

### 8. Outlook 2015 (fig 23)

The trend x seasonality model projects **~$85.5K** for 2015 (+17% vs 2014): Q1 $15.7K, Q2 $18.6K, Q3 $24.8K, Q4 $26.3K (80% band about +/-$4.3K per quarter). Its back-test accuracy is no better than a seasonal-naive forecast, so use it as a scenario and revisit with more data.

## Priority action list

| Priority | Action | Expected effect | Owner |
|---|---|---|---|
| 1 | Discount ceiling and approval workflow (>20%) | Recover part of the $18K lost on >30%-discount lines (2011-14 total) | Pricing |
| 2 | Reprice / cap discounts on Binders and Tables | Move both to positive margin | Category |
| 3 | US pricing and discount audit | Lift US margin from 1.4% toward the 10-14% of other markets | Regional |
| 4 | Win-back for At-Risk / Can't-Lose-Them | Reactivate ~$57K of historical revenue base | CRM |
| 5 | Pre-season build-up for Sep-Dec | Protect the 32% of sales that falls in Q4 | Supply chain |
| 6 | Shipping policy for Same Day | Reduce 17% shipping-to-sales ratio | Logistics |

## What would make this stronger

- Run on the **full 51,290-line data set** for market/sub-category confidence (the pipeline is modular; adapt the parsers in `01_clean_data.py` to its column layout).
- Add product cost/price lists to separate discount effects from mix effects.
- A/B price test on one sub-category to move from correlation to causation.
