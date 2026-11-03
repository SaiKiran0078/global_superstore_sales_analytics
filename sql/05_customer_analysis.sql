-- name: Q14 RFM segment summary
SELECT rfm_segment, COUNT(*) AS customers, ROUND(SUM(total_sales),0) AS sales,
       ROUND(100.0*SUM(total_sales)/SUM(SUM(total_sales)) OVER (),1) AS sales_share_pct,
       ROUND(AVG(recency_days),0) AS avg_recency_days
FROM dim_customer GROUP BY rfm_segment ORDER BY sales DESC;

-- name: Q15 Re-compute RFM quintile scores in pure SQL (validation of the Python result)
WITH base AS (
    SELECT customer_id, total_sales, recency_days FROM dim_customer),
scored AS (
    SELECT customer_id,
           NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,
           NTILE(5) OVER (ORDER BY total_sales)       AS m_score
    FROM base)
SELECT r_score, COUNT(*) AS customers FROM scored GROUP BY r_score ORDER BY r_score;

-- name: Q16 Customer concentration - sales share of the top 20% of customers
WITH ranked AS (
    SELECT customer_id, total_sales, ROW_NUMBER() OVER (ORDER BY total_sales DESC) AS rn, COUNT(*) OVER () AS n
    FROM dim_customer)
SELECT ROUND(100.0*SUM(CASE WHEN rn <= 0.2*n THEN total_sales END)/SUM(total_sales),1) AS top20pct_customers_sales_share
FROM ranked;

-- name: Q17 Repeat vs one-time customers
SELECT customer_type, COUNT(*) AS customers, ROUND(SUM(total_sales),0) AS sales,
       ROUND(AVG(total_sales),0) AS avg_lifetime_sales, ROUND(100.0*SUM(total_profit)/SUM(total_sales),1) AS margin_pct
FROM dim_customer GROUP BY customer_type;

-- name: Q18 Annual cohorts - customers active in each year by first-order year
SELECT CAST(strftime('%Y', c.first_order_date) AS INTEGER) AS cohort_year, d.year AS order_year,
       COUNT(DISTINCT f.customer_id) AS active_customers
FROM fact_sales f JOIN dim_customer c USING (customer_id) JOIN dim_date d USING (date_key)
GROUP BY cohort_year, order_year ORDER BY cohort_year, order_year;

-- name: Q19 Top 10 customers by lifetime sales
SELECT customer_name, segment, total_orders, ROUND(total_sales,0) AS sales, ROUND(total_profit,0) AS profit, rfm_segment
FROM dim_customer ORDER BY total_sales DESC LIMIT 10;
