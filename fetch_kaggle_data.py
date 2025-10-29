import os
from kaggle.api.kaggle_api_extended import KaggleApi

def download_dataset(dataset_name, download_path="data", expected_file="orders.csv"):
    os.makedirs(download_path, exist_ok=True)
    
    # If dataset already exists, skip download
    existing_files = os.listdir(download_path)
    if expected_file in existing_files:
        print(f"✅ {expected_file} already exists in {download_path}. Skipping download.")
        return
    
    api = KaggleApi()
    api.authenticate()
    print(f"⬇️ Downloading dataset: {dataset_name} ...")
    api.dataset_download_files(dataset_name, path=download_path, unzip=True)
    print(f"✅ Dataset downloaded and extracted to {download_path}")

if __name__ == "__main__":
    # Example: 'vikasojha98/retail-orders-dataset'
    download_dataset('vikasojha98/retail-orders-dataset', download_path=".")
