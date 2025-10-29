import pandas as pd

# Load the dataset
df = pd.read_csv("orders.csv")

# Display missing value summary
print("🧩 Missing Values Summary:")
print(df.isnull().sum())

# Display data types
print("\n📊 Data Types:")
print(df.dtypes)

# Remove duplicates (if any)
before = len(df)
df = df.drop_duplicates()
after = len(df)
print(f"\n✅ Removed {before - after} duplicate rows")

# Preview cleaned data
print("\nFirst 5 rows of cleaned data:")
print(df.head())

# Save cleaned dataset for future use
df.to_csv("cleaned_orders.csv", index=False)
print("\n💾 Cleaned data saved as 'cleaned_orders.csv'")
