-- name: Q05 Year-over-year growth
WITH y AS (
    SELECT d.year, SUM(f.sales) AS sales, SUM(f.profit) AS profit, COUNT(DISTINCT f.order_id) AS orders
    FROM fact_sales f JOIN dim_date d USING (date_key) GROUP BY d.year)
SELECT year, ROUND(sales,0) AS sales, ROUND(profit,0) AS profit, orders,
       ROUND(100.0*profit/sales,1) AS margin_pct,
       ROUND(100.0*(sales - LAG(sales) OVER (ORDER BY year)) / LAG(sales) OVER (ORDER BY year),1) AS sales_yoy_pct,
       ROUND(100.0*(profit - LAG(profit) OVER (ORDER BY year)) / LAG(profit) OVER (ORDER BY year),1) AS profit_yoy_pct
FROM y ORDER BY year;

-- name: Q06 Monthly sales with MoM %, 3-month moving average and YTD running total
WITH m AS (
    SELECT d.year, d.month_num, d.year_month, SUM(f.sales) AS sales, SUM(f.profit) AS profit
    FROM fact_sales f JOIN dim_date d USING (date_key) GROUP BY d.year, d.month_num, d.year_month)
SELECT year_month, ROUND(sales,0) AS sales, ROUND(profit,0) AS profit,
       ROUND(100.0*(sales - LAG(sales) OVER (ORDER BY year_month))/LAG(sales) OVER (ORDER BY year_month),1) AS mom_pct,
       ROUND(AVG(sales) OVER (ORDER BY year_month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW),0) AS ma_3m,
       ROUND(SUM(sales) OVER (PARTITION BY year ORDER BY month_num),0) AS ytd_sales
FROM m ORDER BY year_month;

-- name: Q07 Quarterly sales and same-quarter-last-year comparison
WITH q AS (
    SELECT d.year, d.quarter_num, SUM(f.sales) AS sales
    FROM fact_sales f JOIN dim_date d USING (date_key) GROUP BY d.year, d.quarter_num)
SELECT year, quarter_num, ROUND(sales,0) AS sales,
       ROUND(LAG(sales,1) OVER (PARTITION BY quarter_num ORDER BY year),0) AS same_qtr_last_year,
       ROUND(100.0*(sales - LAG(sales,1) OVER (PARTITION BY quarter_num ORDER BY year))
                 / LAG(sales,1) OVER (PARTITION BY quarter_num ORDER BY year),1) AS yoy_pct
FROM q ORDER BY year, quarter_num;

-- name: Q08 Seasonality - share of annual sales by calendar month
SELECT d.month_num, d.month_short, ROUND(SUM(f.sales),0) AS sales,
       ROUND(100.0*SUM(f.sales)/SUM(SUM(f.sales)) OVER (),1) AS pct_of_total
FROM fact_sales f JOIN dim_date d USING (date_key)
GROUP BY d.month_num, d.month_short ORDER BY d.month_num;

-- name: Q09 Weekday pattern
SELECT d.weekday_num, d.weekday_name, COUNT(DISTINCT f.order_id) AS orders, ROUND(SUM(f.sales),0) AS sales
FROM fact_sales f JOIN dim_date d USING (date_key)
GROUP BY d.weekday_num, d.weekday_name ORDER BY d.weekday_num;
