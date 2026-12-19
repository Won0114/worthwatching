from pathlib import Path
import requests
import zipfile

# Download dataset
url = "https://files.grouplens.org/datasets/movielens/ml-1m.zip"

response = requests.get(url, timeout=30)
response.raise_for_status()

# Check response
print(response.status_code)

size_bytes = len(response.content)
size_mb = size_bytes / 1_000_000
round_num = round(size_mb, 2)

print(size_bytes)
print(round_num, "MB")
print(response.headers.get("Content-Type"))

# Define file paths
project_root = Path(__file__).resolve().parents[2]
raw_data_dir = project_root / "data" / "raw"
zip_path = raw_data_dir / "ml-1m.zip"

# Create directory
raw_data_dir.mkdir(parents=True, exist_ok=True)

# Save ZIP file
with open(zip_path, "wb") as file:
    file.write(response.content)

print(f"Dataset saved to: {zip_path}")


# Extract ZIP file
with zipfile.ZipFile(zip_path, "r") as zip_ref:
    print(zip_ref.namelist())
    zip_ref.extractall(raw_data_dir)