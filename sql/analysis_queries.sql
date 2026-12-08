
-- ==========================================
-- RETAIL DATA WAREHOUSE - SQL ANALYSIS
-- ==========================================

USE retail_data_warehouse;

-- 1. Check total number of records
SELECT COUNT(*) AS total_records
FROM retail_sales;


-- 2. Calculate total revenue
SELECT SUM(total_sales) AS total_revenue
FROM retail_sales;


-- 3. Calculate revenue by region
SELECT
    region,
    SUM(total_sales) AS revenue
FROM retail_sales
GROUP BY region
ORDER BY revenue DESC;


-- 4. Calculate revenue by product category
SELECT
    category,
    SUM(total_sales) AS revenue
FROM retail_sales
GROUP BY category
ORDER BY revenue DESC;


-- 5. Find the top 5 best-selling products by quantity
SELECT
    product_name,
    SUM(quantity) AS total_quantity_sold
FROM retail_sales
GROUP BY product_name
ORDER BY total_quantity_sold DESC
LIMIT 5;


-- 6. Find the top 5 customers by spending
SELECT
    customer_id,
    SUM(total_sales) AS total_spending
FROM retail_sales
GROUP BY customer_id
ORDER BY total_spending DESC
LIMIT 5;


-- 7. Calculate monthly revenue
SELECT
    DATE_FORMAT(order_date, '%Y-%m') AS sales_month,
    SUM(total_sales) AS monthly_revenue
FROM retail_sales
GROUP BY sales_month
ORDER BY sales_month;


-- 8. Check for invalid sales records
SELECT *
FROM retail_sales
WHERE quantity <= 0
   OR unit_price <= 0
   OR total_sales <= 0;
