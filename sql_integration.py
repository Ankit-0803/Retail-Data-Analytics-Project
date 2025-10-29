import pandas as pd
import sqlite3

# Load cleaned dataset
df = pd.read_csv("cleaned_orders.csv")

# Connect to SQLite (creates file if not exists)
conn = sqlite3.connect("retail_data.db")

# Load data into SQL table
df.to_sql("orders", conn, if_exists="replace", index=False)
print("✅ Data successfully loaded into SQLite database 'retail_data.db'")

# Example query 1: Show first 5 rows
query1 = "SELECT * FROM orders LIMIT 5"
print("\n🧾 Sample Data from SQL:")
print(pd.read_sql_query(query1, conn))

# Example query 2: Top 5 cities by total sales
query2 = """
SELECT City, 
       SUM((`List Price` - (`List Price` * `Discount Percent` / 100)) * Quantity) AS Total_Sales
FROM orders
GROUP BY City
ORDER BY Total_Sales DESC
LIMIT 5;
"""
print("\n🏙️ Top 5 Cities by Total Sales:")
print(pd.read_sql_query(query2, conn))

# Close connection
conn.close()
