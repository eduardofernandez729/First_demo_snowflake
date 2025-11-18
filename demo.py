"""
Snowflake Demo Dataset Generator
Creates a reusable e-commerce dataset for demonstrating various SQL use cases.
"""

import snowflake.connector
from datetime import datetime, timedelta
import random

# Sample data generators
CUSTOMERS = [
    ("Alice Johnson", "alice.j@email.com", "New York", "NY", "10001"),
    ("Bob Smith", "bob.smith@email.com", "Los Angeles", "CA", "90001"),
    ("Carol Williams", "carol.w@email.com", "Chicago", "IL", "60601"),
    ("David Brown", "david.b@email.com", "Houston", "TX", "77001"),
    ("Eva Davis", "eva.d@email.com", "Phoenix", "AZ", "85001"),
    ("Frank Miller", "frank.m@email.com", "Philadelphia", "PA", "19101"),
    ("Grace Wilson", "grace.w@email.com", "San Antonio", "TX", "78201"),
    ("Henry Moore", "henry.m@email.com", "San Diego", "CA", "92101"),
    ("Ivy Taylor", "ivy.t@email.com", "Dallas", "TX", "75201"),
    ("Jack Anderson", "jack.a@email.com", "San Jose", "CA", "95101"),
]

PRODUCTS = [
    ("Laptop Pro 15", "Electronics", 1299.99, 50),
    ("Wireless Mouse", "Electronics", 29.99, 200),
    ("Mechanical Keyboard", "Electronics", 89.99, 150),
    ("Office Chair", "Furniture", 249.99, 75),
    ("Desk Lamp", "Furniture", 39.99, 100),
    ("Coffee Maker", "Appliances", 79.99, 80),
    ("Blender", "Appliances", 59.99, 90),
    ("Running Shoes", "Clothing", 99.99, 120),
    ("T-Shirt", "Clothing", 19.99, 300),
    ("Backpack", "Accessories", 49.99, 150),
    ("Water Bottle", "Accessories", 24.99, 200),
    ("Notebook", "Office Supplies", 9.99, 500),
]

def get_create_tables_sql():
    """Returns SQL to create demo tables"""
    return """
-- Create database and schema if they don't exist
CREATE DATABASE IF NOT EXISTS DEMOS_DB;
USE DATABASE DEMOS_DB;

CREATE SCHEMA IF NOT EXISTS Demo_cursor;
USE SCHEMA Demo_cursor;

-- Create Customers table
CREATE OR REPLACE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name VARCHAR(100),
    email VARCHAR(100),
    city VARCHAR(50),
    state VARCHAR(2),
    zip_code VARCHAR(10),
    created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);

-- Create Products table
CREATE OR REPLACE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    price NUMBER(10, 2),
    stock_quantity INTEGER,
    created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);

-- Create Orders table
CREATE OR REPLACE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date DATE,
    total_amount NUMBER(10, 2),
    status VARCHAR(20),
    created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP(),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

-- Create Order Items table
CREATE OR REPLACE TABLE order_items (
    order_item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    unit_price NUMBER(10, 2),
    subtotal NUMBER(10, 2),
    created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP(),
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);
"""

def get_insert_data_sql():
    """Generates SQL INSERT statements for sample data"""
    sql_statements = []
    
    # Set database and schema context
    sql_statements.append("-- Set database and schema context")
    sql_statements.append("USE DATABASE DEMOS_DB;")
    sql_statements.append("USE SCHEMA Demo_cursor;")
    sql_statements.append("")
    
    # Insert customers
    sql_statements.append("-- Insert Customers")
    for idx, (name, email, city, state, zip_code) in enumerate(CUSTOMERS, 1):
        sql_statements.append(
            f"INSERT INTO customers (customer_id, customer_name, email, city, state, zip_code) "
            f"VALUES ({idx}, '{name}', '{email}', '{city}', '{state}', '{zip_code}');"
        )
    
    # Insert products
    sql_statements.append("\n-- Insert Products")
    for idx, (name, category, price, stock) in enumerate(PRODUCTS, 1):
        sql_statements.append(
            f"INSERT INTO products (product_id, product_name, category, price, stock_quantity) "
            f"VALUES ({idx}, '{name}', '{category}', {price}, {stock});"
        )
    
    # Generate orders and order items
    sql_statements.append("\n-- Insert Orders and Order Items")
    order_id = 1
    base_date = datetime(2024, 1, 1)
    
    # Generate 30 orders across different dates
    for day_offset in range(30):
        order_date = base_date + timedelta(days=day_offset)
        customer_id = random.randint(1, len(CUSTOMERS))
        
        # Each order has 1-4 items
        num_items = random.randint(1, 4)
        order_items_list = random.sample(range(1, len(PRODUCTS) + 1), num_items)
        
        total_amount = 0
        order_item_id = (order_id - 1) * 4 + 1
        
        for product_id in order_items_list:
            quantity = random.randint(1, 3)
            product = PRODUCTS[product_id - 1]
            unit_price = product[2]
            subtotal = unit_price * quantity
            total_amount += subtotal
            
            sql_statements.append(
                f"INSERT INTO order_items (order_item_id, order_id, product_id, quantity, unit_price, subtotal) "
                f"VALUES ({order_item_id}, {order_id}, {product_id}, {quantity}, {unit_price}, {subtotal});"
            )
            order_item_id += 1
        
        status = random.choice(['Pending', 'Shipped', 'Delivered', 'Cancelled'])
        sql_statements.append(
            f"INSERT INTO orders (order_id, customer_id, order_date, total_amount, status) "
            f"VALUES ({order_id}, {customer_id}, '{order_date.strftime('%Y-%m-%d')}', {total_amount:.2f}, '{status}');"
        )
        
        order_id += 1
    
    return "\n".join(sql_statements)

def generate_demo_queries():
    """Returns example SQL queries demonstrating various use cases"""
    return """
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
"""

def main():
    """Main function to generate all SQL scripts"""
    print("Generating Snowflake demo dataset SQL scripts...")
    
    # Generate SQL files
    with open('create_tables.sql', 'w') as f:
        f.write(get_create_tables_sql())
    
    with open('insert_data.sql', 'w') as f:
        f.write(get_insert_data_sql())
    
    with open('demo_queries.sql', 'w') as f:
        f.write(generate_demo_queries())
    
    print("Generated files:")
    print("  - create_tables.sql: Table creation scripts")
    print("  - insert_data.sql: Sample data insertion")
    print("  - demo_queries.sql: Example queries for various use cases")
    print("\nTo use:")
    print("  1. Run create_tables.sql in Snowflake")
    print("  2. Run insert_data.sql to populate data")
    print("  3. Try the queries in demo_queries.sql")

if __name__ == "__main__":
    main()

