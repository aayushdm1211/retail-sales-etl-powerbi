USE retail_sales;

-- 1. Overall KPIs
SELECT ROUND(SUM(sales),2) AS total_sales,
       ROUND(SUM(profit),2) AS total_profit,
       COUNT(DISTINCT order_id) AS total_orders
FROM orders;

-- 2. Sales and profit by category (JOIN + GROUP BY)
SELECT p.category,
       ROUND(SUM(o.sales),2) AS total_sales,
       ROUND(SUM(o.profit),2) AS total_profit
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY total_sales DESC;

-- 3. Top 5 products by sales
SELECT p.product_name, ROUND(SUM(o.sales),2) AS total_sales
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_sales DESC
LIMIT 5;

-- 4. Sales and profit by region
SELECT region,
       ROUND(SUM(sales),2) AS total_sales,
       ROUND(SUM(profit),2) AS total_profit
FROM orders
GROUP BY region
ORDER BY total_sales DESC;

-- 5. Monthly sales for each year
SELECT order_year, order_month, ROUND(SUM(sales),2) AS monthly_sales
FROM orders
GROUP BY order_year, order_month
ORDER BY order_year, order_month;

-- 6. Top 10 customers (JOIN)
SELECT c.customer_name, c.segment, ROUND(SUM(o.sales),2) AS total_sales
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_name, c.segment
ORDER BY total_sales DESC
LIMIT 10;

-- 7. Subquery: orders with sales above the average
SELECT order_id, sales
FROM orders
WHERE sales > (SELECT AVG(sales) FROM orders)
ORDER BY sales DESC
LIMIT 10;