-- name: Q20 Market performance
SELECT g.market, ROUND(SUM(f.sales),0) AS sales, ROUND(SUM(f.profit),0) AS profit,
       ROUND(100.0*SUM(f.profit)/SUM(f.sales),1) AS margin_pct, COUNT(DISTINCT f.customer_id) AS customers
FROM fact_sales f JOIN dim_geography g USING (geography_key) GROUP BY g.market ORDER BY sales DESC;

-- name: Q21 Loss-making countries
SELECT g.country, g.market, ROUND(SUM(f.sales),0) AS sales, ROUND(SUM(f.profit),0) AS profit,
       ROUND(100.0*AVG(f.discount),0) AS avg_discount_pct
FROM fact_sales f JOIN dim_geography g USING (geography_key)
GROUP BY g.country, g.market HAVING SUM(f.profit) < 0 ORDER BY profit LIMIT 10;

-- name: Q22 Discount band vs profitability
SELECT discount_band, COUNT(*) AS order_lines, ROUND(SUM(sales),0) AS sales, ROUND(SUM(profit),0) AS profit,
       ROUND(100.0*SUM(profit)/SUM(sales),1) AS margin_pct, ROUND(100.0*AVG(is_loss_making),1) AS loss_rate_pct
FROM fact_sales GROUP BY discount_band, discount_band_order ORDER BY discount_band_order;

-- name: Q23 Discount creep by year
SELECT d.year, ROUND(100.0*AVG(f.discount),1) AS avg_discount_pct,
       ROUND(100.0*AVG(CASE WHEN f.discount > 0.3 THEN 1.0 ELSE 0 END),1) AS lines_over_30pct_discount,
       ROUND(100.0*AVG(f.is_loss_making),1) AS loss_making_lines_pct
FROM fact_sales f JOIN dim_date d USING (date_key) GROUP BY d.year ORDER BY d.year;

-- name: Q24 Shipping mode performance
SELECT ship_mode, COUNT(*) AS order_lines, ROUND(AVG(ship_days),1) AS avg_ship_days,
       ROUND(100.0*SUM(shipping_cost)/SUM(sales),1) AS shipping_cost_pct_of_sales,
       ROUND(100.0*SUM(profit)/SUM(sales),1) AS margin_pct
FROM fact_sales GROUP BY ship_mode, ship_mode_order ORDER BY ship_mode_order;

-- name: Q25 Order priority vs delivery speed
SELECT order_priority, COUNT(*) AS order_lines, ROUND(AVG(ship_days),1) AS avg_ship_days,
       ROUND(100.0*SUM(shipping_cost)/SUM(sales),1) AS shipping_cost_pct_of_sales
FROM fact_sales GROUP BY order_priority, order_priority_order ORDER BY order_priority_order;
