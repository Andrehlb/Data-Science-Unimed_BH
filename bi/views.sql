CREATE OR REPLACE VIEW sales_metrics AS
SELECT *, unit_cost * quantity AS cost,
       revenue - unit_cost * quantity AS profit,
       shipping_date - sale_date AS shipping_days
FROM sales;

CREATE OR REPLACE VIEW brand_metrics AS
SELECT brand, SUM(revenue) AS revenue, SUM(profit) AS profit,
       AVG(shipping_days) AS avg_shipping_days
FROM sales_metrics GROUP BY brand;
