# Snowflake Demo Dataset

A reusable e-commerce dataset designed for demonstrating various SQL use cases in Snowflake.

## Dataset Overview

This dataset includes four related tables that form a complete e-commerce system:

- **customers**: 10 customers with contact information
- **products**: 12 products across multiple categories (Electronics, Furniture, Appliances, Clothing, Accessories, Office Supplies)
- **orders**: 30 orders spanning 30 days
- **order_items**: Order line items linking products to orders

## Files

- `demo.py` - Python script to generate SQL files
- `create_tables.sql` - Snowflake-compliant DDL to create all tables
- `insert_data.sql` - Sample data insertion statements
- `demo_queries.sql` - 10 example queries demonstrating various SQL patterns

## Quick Start

1. **Generate SQL files** (if not already generated):
   ```bash
   python demo.py
   ```

2. **In Snowflake, create the tables**:
   ```sql
   -- Run create_tables.sql
   -- This will automatically:
   --   - Create database DEMOS_DB (if it doesn't exist)
   --   - Create schema Demo_cursor (if it doesn't exist)
   --   - Create all tables in DEMOS_DB.Demo_cursor
   ```

3. **Insert sample data**:
   ```sql
   -- Run insert_data.sql
   -- This will automatically use DEMOS_DB.Demo_cursor
   ```

4. **Try example queries**:
   ```sql
   -- Run queries from demo_queries.sql
   -- All queries automatically use DEMOS_DB.Demo_cursor
   ```

## Database and Schema

All tables are automatically created in:
- **Database**: `DEMOS_DB`
- **Schema**: `Demo_cursor`

The SQL files include `USE DATABASE` and `USE SCHEMA` statements to ensure all operations target the correct location.

## Use Cases Demonstrated

The `demo_queries.sql` file includes examples for:

1. **Basic SELECT with filtering** - Simple queries with WHERE clauses
2. **Aggregations and GROUP BY** - COUNT, AVG, SUM with grouping
3. **JOIN operations** - INNER JOIN between tables
4. **Multiple JOINs** - Joining 3+ tables together
5. **Window Functions** - Running totals, ROW_NUMBER, PARTITION BY
6. **Subqueries** - Correlated and non-correlated subqueries
7. **CTEs (Common Table Expressions)** - WITH clauses for complex queries
8. **Date functions** - DATE_TRUNC, date filtering, time-based aggregations
9. **CASE statements** - Conditional logic in SELECT
10. **HAVING clause** - Filtering on aggregated results

## Data Characteristics

- **10 customers** across multiple US states
- **12 products** in 6 categories with varying prices
- **30 orders** with realistic dates and amounts
- **Multiple order items per order** (1-4 items per order)
- **Various order statuses**: Pending, Shipped, Delivered, Cancelled

## Customization

You can modify `demo.py` to:
- Add more customers, products, or orders
- Change date ranges
- Adjust product prices and categories
- Modify order statuses
- Add additional fields to tables

## Requirements

- Python 3.x
- Snowflake account and connection (for running SQL)
- Optional: `snowflake-connector-python` (if connecting programmatically)

## Notes

- All SQL is Snowflake-compliant
- Tables are automatically created in `DEMOS_DB.Demo_cursor`
- Database and schema are created automatically if they don't exist
- Tables use appropriate Snowflake data types (NUMBER, VARCHAR, TIMESTAMP_NTZ, DATE)
- Foreign key relationships are defined for referential integrity
- Timestamps use `TIMESTAMP_NTZ` (no timezone) for simplicity

