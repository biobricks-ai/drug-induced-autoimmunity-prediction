import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

# Paths
base_dir = "/home/insilica/git/ai.biobricks/drug-induced-autoimmunity-prediction"
download_dir = os.path.join(base_dir, "download", "unzipped")
brick_path = os.path.join(base_dir, "brick", "drug_induced_autoimmunity_prediction.parquet")

# Files
train_file = os.path.join(download_dir, "DIA_trainingset_RDKit_descriptors.csv")
test_file = os.path.join(download_dir, "DIA_testset_RDKit_descriptors.csv")

def process_file(path, split_name):
    print(f"Reading {path}...")
    df = pd.read_csv(path)
    
    # Rename columns to standard lowercase
    df.rename(columns={"Label": "label", "SMILES": "smiles"}, inplace=True)
    
    # Add split column
    df['split'] = split_name
    return df

print("Processing files...")
df_train = process_file(train_file, 'train')
df_test = process_file(test_file, 'test')

df_full = pd.concat([df_train, df_test], ignore_index=True)

# Ensure types
df_full['label'] = df_full['label'].astype(int)
df_full['smiles'] = df_full['smiles'].astype(str)

print(f"Total records: {len(df_full)}")
print(f"Columns: {list(df_full.columns)[:5]} ...")

# Save
os.makedirs(os.path.dirname(brick_path), exist_ok=True)
df_full.to_parquet(brick_path, index=False)
print(f"Saved to {brick_path}")
