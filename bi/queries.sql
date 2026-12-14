-- name: executive_kpis
SELECT COUNT(*) AS records, SUM(revenue) AS revenue, SUM(cost) AS cost,
       SUM(profit) AS profit, ROUND(100 * SUM(profit)/NULLIF(SUM(revenue),0),2) AS margin
FROM sales_metrics;

-- name: monthly_performance
SELECT date_trunc('month', sale_date)::date AS month,
       SUM(revenue) AS revenue, SUM(cost) AS cost, SUM(profit) AS profit
FROM sales_metrics GROUP BY 1 ORDER BY 1;

-- name: annual_change
-- CTE + LAG: compare the full two calendar years.
WITH annual AS (
  SELECT EXTRACT(YEAR FROM sale_date)::int AS year, SUM(profit) AS profit
  FROM sales_metrics GROUP BY 1
), comparison AS (
  SELECT *, LAG(profit) OVER (ORDER BY year) AS previous_profit FROM annual
)
SELECT *, ROUND(100*(profit-previous_profit)/NULLIF(previous_profit,0),2) AS change_pct
FROM comparison ORDER BY year;

-- name: brand_contribution
WITH totals AS (SELECT SUM(profit) AS total_profit FROM sales_metrics)
SELECT b.brand, b.profit, ROUND(100*b.profit/NULLIF(t.total_profit,0),2) AS share_pct
FROM brand_metrics b CROSS JOIN totals t ORDER BY b.profit DESC;

-- name: above_average_products
WITH products AS (
 SELECT product, SUM(profit) AS profit FROM sales_metrics GROUP BY product
)
SELECT * FROM products WHERE profit > (SELECT AVG(profit) FROM products)
ORDER BY profit DESC;

-- name: product_brand_join
-- Join on both product ID and brand; preserve the original fact grain.
WITH products AS (
 SELECT DISTINCT product_id, product, brand FROM sales
), sales_by_product AS (
 SELECT product_id, brand, SUM(quantity) AS units, SUM(profit) AS profit
 FROM sales_metrics GROUP BY product_id, brand
)
SELECT p.product_id, p.product, p.brand, s.units, s.profit
FROM products p INNER JOIN sales_by_product s
  ON p.product_id = s.product_id AND p.brand = s.brand
ORDER BY s.profit DESC;

-- name: product_ranking
WITH products AS (
 SELECT brand, product, SUM(profit) AS profit FROM sales_metrics GROUP BY brand, product
)
SELECT *, DENSE_RANK() OVER (PARTITION BY brand ORDER BY profit DESC) AS brand_rank,
       ROUND(100 * profit / SUM(profit) OVER (), 2) AS profit_share_pct
FROM products ORDER BY brand, brand_rank;

-- name: cumulative_profit
WITH months AS (
 SELECT date_trunc('month',sale_date)::date AS month, SUM(profit) AS profit
 FROM sales_metrics GROUP BY 1
)
SELECT *, SUM(profit) OVER (ORDER BY month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS cumulative_profit
FROM months ORDER BY month;

-- name: shipping_performance
SELECT brand, COUNT(*) AS records, ROUND(AVG(shipping_days),2) AS avg_days,
       MIN(shipping_days) AS min_days, MAX(shipping_days) AS max_days,
       COUNT(*) FILTER (WHERE shipping_days > 10) AS over_10_days
FROM sales_metrics GROUP BY brand ORDER BY brand;
