-- name: Q10 Sub-category profitability ranking
SELECT p.category, p.sub_category, ROUND(SUM(f.sales),0) AS sales, ROUND(SUM(f.profit),0) AS profit,
       ROUND(100.0*SUM(f.profit)/SUM(f.sales),1) AS margin_pct,
       RANK() OVER (ORDER BY SUM(f.profit) DESC) AS profit_rank
FROM fact_sales f JOIN dim_product p USING (product_key)
GROUP BY p.category, p.sub_category ORDER BY profit_rank;

-- name: Q11 Top 3 products by sales within each category
WITH ranked AS (
    SELECT p.category, p.product_name, SUM(f.sales) AS sales, SUM(f.profit) AS profit,
           ROW_NUMBER() OVER (PARTITION BY p.category ORDER BY SUM(f.sales) DESC) AS rn
    FROM fact_sales f JOIN dim_product p USING (product_key) GROUP BY p.category, p.product_name)
SELECT category, rn AS rank, product_name, ROUND(sales,0) AS sales, ROUND(profit,0) AS profit
FROM ranked WHERE rn <= 3 ORDER BY category, rn;

-- name: Q12 ABC classification summary (A = first 80% of sales, B = next 15%, C = last 5%)
SELECT p.abc_class, COUNT(DISTINCT p.product_key) AS products, ROUND(SUM(f.sales),0) AS sales,
       ROUND(100.0*SUM(f.sales)/SUM(SUM(f.sales)) OVER (),1) AS sales_share_pct,
       ROUND(100.0*SUM(f.profit)/SUM(f.sales),1) AS margin_pct
FROM fact_sales f JOIN dim_product p USING (product_key)
GROUP BY p.abc_class ORDER BY p.abc_class;

-- name: Q13 Loss-making products (negative total profit, 10 worst)
SELECT p.product_name, p.sub_category, ROUND(SUM(f.sales),0) AS sales, ROUND(SUM(f.profit),0) AS profit,
       ROUND(100.0*AVG(f.discount),0) AS avg_discount_pct
FROM fact_sales f JOIN dim_product p USING (product_key)
GROUP BY p.product_key, p.product_name, p.sub_category
HAVING SUM(f.profit) < 0 ORDER BY profit LIMIT 10;
