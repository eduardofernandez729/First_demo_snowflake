
-- Set database and schema context
USE DATABASE DEMOS_DB;
USE SCHEMA Demo_cursor;

-- ============================================
-- DEMO QUERIES - Various Use Cases
-- ============================================

-- 1. Basic SELECT with filtering
SELECT customer_name, email, city 
FROM customers 
WHERE state = 'CA';

-- 2. Aggregations and GROUP BY
SELECT 
    category,
    COUNT(*) as product_count,
    AVG(price) as avg_price,
    SUM(stock_quantity) as total_stock
FROM products
GROUP BY category
ORDER BY avg_price DESC;

-- 3. JOIN operations
SELECT 
    o.order_id,
    c.customer_name,
    o.order_date,
    o.total_amount,
    o.status
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE o.order_date >= '2024-01-15'
ORDER BY o.order_date DESC;

-- 4. Multiple JOINs
SELECT 
    o.order_id,
    c.customer_name,
    p.product_name,
    oi.quantity,
    oi.subtotal
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
INNER JOIN order_items oi ON o.order_id = oi.order_id
INNER JOIN products p ON oi.product_id = p.product_id
ORDER BY o.order_id, oi.order_item_id;

-- 5. Window Functions
SELECT 
    customer_id,
    order_id,
    order_date,
    total_amount,
    SUM(total_amount) OVER (PARTITION BY customer_id ORDER BY order_date) as running_total,
    ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) as order_rank
FROM orders
ORDER BY customer_id, order_date;

-- 6. Subqueries
SELECT 
    customer_name,
    email,
    (SELECT COUNT(*) FROM orders WHERE orders.customer_id = customers.customer_id) as order_count,
    (SELECT SUM(total_amount) FROM orders WHERE orders.customer_id = customers.customer_id) as total_spent
FROM customers
ORDER BY total_spent DESC NULLS LAST;

-- 7. CTEs (Common Table Expressions)
WITH customer_stats AS (
    SELECT 
        customer_id,
        COUNT(*) as order_count,
        SUM(total_amount) as total_spent,
        AVG(total_amount) as avg_order_value
    FROM orders
    GROUP BY customer_id
)
SELECT 
    c.customer_name,
    c.city,
    cs.order_count,
    cs.total_spent,
    cs.avg_order_value
FROM customers c
INNER JOIN customer_stats cs ON c.customer_id = cs.customer_id
ORDER BY cs.total_spent DESC;

-- 8. Date functions and filtering
SELECT 
    DATE_TRUNC('week', order_date) as week,
    COUNT(*) as orders_count,
    SUM(total_amount) as weekly_revenue,
    AVG(total_amount) as avg_order_value
FROM orders
WHERE order_date >= '2024-01-01'
GROUP BY DATE_TRUNC('week', order_date)
ORDER BY week;

-- 9. CASE statements
SELECT 
    product_name,
    category,
    price,
    CASE 
        WHEN price < 50 THEN 'Budget'
        WHEN price < 200 THEN 'Mid-range'
        ELSE 'Premium'
    END as price_tier,
    stock_quantity
FROM products
ORDER BY price DESC;

-- 10. HAVING clause
SELECT 
    c.customer_id,
    c.customer_name,
    COUNT(o.order_id) as order_count,
    SUM(o.total_amount) as total_spent
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name
HAVING COUNT(o.order_id) >= 2
ORDER BY total_spent DESC;
