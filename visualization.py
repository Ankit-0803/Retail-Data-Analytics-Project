import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
import os

# Connect to SQLite database
conn = sqlite3.connect("retail_data.db")
df = pd.read_sql_query("SELECT * FROM orders", conn)
conn.close()

# Create output folder for plots
os.makedirs("plots", exist_ok=True)

# Add computed sales column
df["Sales"] = (df["List Price"] - (df["List Price"] * df["Discount Percent"] / 100)) * df["Quantity"]

sns.set(style="whitegrid")

# ---- 1️⃣ Sales by Region ----
plt.figure(figsize=(8, 5))
sns.barplot(x="Region", y="Sales", data=df, estimator=sum, palette="viridis")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("plots/sales_by_region.png")
plt.show()

# ---- 2️⃣ Sales by Category ----
plt.figure(figsize=(8, 5))
sns.barplot(x="Category", y="Sales", data=df, estimator=sum, palette="magma")
plt.title("Total Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("plots/sales_by_category.png")
plt.show()

# ---- 3️⃣ Top 10 Cities by Sales ----
city_sales = df.groupby("City")["Sales"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10, 6))
sns.barplot(x=city_sales.values, y=city_sales.index, palette="coolwarm")
plt.title("Top 10 Cities by Sales")
plt.xlabel("Total Sales")
plt.ylabel("City")
plt.tight_layout()
plt.savefig("plots/top10_cities_sales.png")
plt.show()

print("✅ All plots saved in the 'plots' folder!")
