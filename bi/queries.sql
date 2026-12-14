-- Executive KPIs
SELECT COUNT(*) AS records, SUM(revenue) AS revenue, SUM(cost) AS cost,
       SUM(profit) AS profit, ROUND(100 * SUM(profit)/NULLIF(SUM(revenue),0),2) AS margin
FROM sales_metrics;

-- Monthly profit
SELECT date_trunc('month', sale_date)::date AS month, SUM(profit) AS profit
FROM sales_metrics GROUP BY 1 ORDER BY 1;

-- Annual change: CTE and window function
WITH annual AS (
  SELECT EXTRACT(YEAR FROM sale_date) AS year, SUM(profit) AS profit
  FROM sales_metrics GROUP BY 1
), comparison AS (
  SELECT *, LAG(profit) OVER (ORDER BY year) AS previous_profit FROM annual
)
SELECT *, ROUND(100*(profit-previous_profit)/NULLIF(previous_profit,0),2) AS change_pct
FROM comparison ORDER BY year;

-- Brand contribution: JOIN to aggregated benchmark
WITH totals AS (SELECT SUM(profit) AS total_profit FROM sales_metrics)
SELECT b.brand, b.profit, ROUND(100*b.profit/NULLIF(t.total_profit,0),2) AS share_pct
FROM brand_metrics b CROSS JOIN totals t ORDER BY b.profit DESC;

-- Products with above-average total profit: subquery
WITH products AS (
 SELECT product, SUM(profit) AS profit FROM sales_metrics GROUP BY product
)
SELECT * FROM products WHERE profit > (SELECT AVG(profit) FROM products)
ORDER BY profit DESC;
