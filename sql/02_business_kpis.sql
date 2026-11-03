-- name: Q01 Headline KPIs
SELECT ROUND(SUM(sales),2)                              AS total_sales,
       ROUND(SUM(profit),2)                             AS total_profit,
       ROUND(100.0*SUM(profit)/SUM(sales),2)            AS profit_margin_pct,
       COUNT(DISTINCT order_id)                         AS orders,
       COUNT(DISTINCT customer_id)                      AS customers,
       SUM(quantity)                                    AS units_sold,
       ROUND(SUM(sales)/COUNT(DISTINCT order_id),2)     AS avg_order_value,
       ROUND(100.0*AVG(discount),2)                     AS avg_discount_pct,
       ROUND(100.0*SUM(shipping_cost)/SUM(sales),2)     AS shipping_cost_pct_of_sales,
       ROUND(100.0*AVG(is_loss_making),2)               AS loss_making_lines_pct
FROM fact_sales;

-- name: Q02 Performance by category
SELECT p.category,
       ROUND(SUM(f.sales),0) AS sales, ROUND(SUM(f.profit),0) AS profit,
       ROUND(100.0*SUM(f.profit)/SUM(f.sales),1) AS margin_pct,
       ROUND(100.0*SUM(f.sales)/SUM(SUM(f.sales)) OVER (),1) AS sales_share_pct
FROM fact_sales f JOIN dim_product p USING (product_key)
GROUP BY p.category ORDER BY sales DESC;

-- name: Q03 Performance by customer segment
SELECT c.segment, COUNT(DISTINCT f.customer_id) AS customers, COUNT(DISTINCT f.order_id) AS orders,
       ROUND(SUM(f.sales),0) AS sales, ROUND(SUM(f.profit),0) AS profit,
       ROUND(100.0*SUM(f.profit)/SUM(f.sales),1) AS margin_pct,
       ROUND(SUM(f.sales)/COUNT(DISTINCT f.order_id),0) AS avg_order_value
FROM fact_sales f JOIN dim_customer c USING (customer_id)
GROUP BY c.segment ORDER BY sales DESC;

-- name: Q04 Order-value distribution (quartiles via NTILE)
WITH o AS (SELECT order_id, SUM(sales) AS order_value FROM fact_sales GROUP BY order_id),
     q AS (SELECT order_value, NTILE(4) OVER (ORDER BY order_value) AS quartile FROM o)
SELECT quartile, COUNT(*) AS orders, ROUND(MIN(order_value),0) AS min_value, ROUND(MAX(order_value),0) AS max_value,
       ROUND(SUM(order_value),0) AS total_value
FROM q GROUP BY quartile ORDER BY quartile;
