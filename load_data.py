import os
import pandas as pd
from kaggle.api.kaggle_api_extended import KaggleApi

# Step 1: Function to download dataset if missing
def download_dataset(dataset_name='A8/retail-orders-dataset', download_path='.', expected_file='orders.csv'):
    """
    Downloads dataset from Kaggle if not already present locally.
    """
    os.makedirs(download_path, exist_ok=True)

    if os.path.exists(os.path.join(download_path, expected_file)):
        print(f"✅ {expected_file} already exists. Skipping download.")
        return

    print(f"⬇️ Downloading dataset '{dataset_name}' from Kaggle...")
    api = KaggleApi()
    api.authenticate()
    api.dataset_download_files(dataset_name, path=download_path, unzip=True)
    print(f"✅ Dataset downloaded and extracted to {download_path}")

# Step 2: Load dataset into a pandas DataFrame
def load_data(file_path='orders.csv'):
    """
    Loads the orders data, handles nulls, and converts date formats.
    """
    if not os.path.exists(file_path):
        print("⚠️ orders.csv not found. Downloading dataset...")
        download_dataset()

    # Load the data
    print(f"📂 Loading data from {file_path} ...")
    df = pd.read_csv(file_path, na_values=['Not Available', 'unknown'])
    
    # Convert date column
    df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')

    # Basic data cleaning (remove null rows in key columns)
    df.dropna(subset=['Order Date', 'City', 'Category', 'List Price', 'Quantity'], inplace=True)

    print(f"✅ Data loaded successfully with {len(df)} rows and {len(df.columns)} columns.")
    return df

# Step 3: Optional — Preview or integrate with SQL
if __name__ == "__main__":
    df = load_data()
    print(df.head())
