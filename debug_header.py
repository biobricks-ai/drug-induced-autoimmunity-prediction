import pandas as pd
import os

path = "download/unzipped/DIA_trainingset_RDKit_descriptors.csv"
with open(path, 'r') as f:
    header = f.readline().strip()
    
print(f"Raw Header: {header[:50]}...")
parts = header.split(',')
print(f"Split by comma, length: {len(parts)}")
print(f"First 5 parts: {parts[:5]}")

df = pd.read_csv(path, header=None, skiprows=1)
print(f"Data shape: {df.shape}")
print(f"First row first 5 vals: {df.iloc[0, :5].tolist()}")
