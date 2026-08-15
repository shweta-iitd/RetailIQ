import sqlite3
import pandas as pd


DB_PATH = "database/retail.db"


# Connect to SQLite
conn = sqlite3.connect(DB_PATH)


# Test 1: Count rows
query1 = """
SELECT COUNT(*) AS total_transactions
FROM sales;
"""

result1 = pd.read_sql_query(query1, conn)

print("\nTotal transactions:")
print(result1)


# Test 2: Total revenue
query2 = """
SELECT SUM(revenue) AS total_revenue
FROM sales;
"""

result2 = pd.read_sql_query(query2, conn)

print("\nTotal revenue:")
print(result2)


# Test 3: Top 10 products by revenue
query3 = """
SELECT
    product_name,
    SUM(revenue) AS total_revenue
FROM sales
GROUP BY product_name
ORDER BY total_revenue DESC
LIMIT 10;
"""

result3 = pd.read_sql_query(query3, conn)

print("\nTop 10 products by revenue:")
print(result3)


conn.close()