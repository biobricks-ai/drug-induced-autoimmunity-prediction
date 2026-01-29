import requests
import zipfile
import os

url = "https://archive.ics.uci.edu/static/public/1104/drug_induced_autoimmunity_prediction.zip"
download_dir = "download"
zip_path = os.path.join(download_dir, "data.zip")
extract_dir = os.path.join(download_dir, "unzipped")

os.makedirs(download_dir, exist_ok=True)

print(f"Downloading {url}...")
response = requests.get(url, timeout=30)
with open(zip_path, "wb") as f:
    f.write(response.content)

print(f"Extracting to {extract_dir}...")
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    zip_ref.extractall(extract_dir)

print("Download complete.")
