-- Create a database, then import data/sales.csv into a table named sales.
-- MySQL Workbench: Table Data Import Wizard can import the CSV.
SELECT region, SUM(quantity * unit_price) AS revenue,
       SUM(quantity * (unit_price-unit_cost)) AS profit
FROM sales GROUP BY region ORDER BY revenue DESC;

SELECT product, SUM(quantity) AS units_sold,
       SUM(quantity * unit_price) AS revenue
FROM sales GROUP BY product ORDER BY revenue DESC;

SELECT DATE_FORMAT(order_date, '%Y-%m') AS month,
       SUM(quantity * unit_price) AS monthly_revenue
FROM sales GROUP BY DATE_FORMAT(order_date, '%Y-%m')
ORDER BY month;
