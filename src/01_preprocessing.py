#import libraries
import pandas as pd
import numpy as np
import os

#path setup
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(BASE_DIR, "data")
processed_path = os.path.join(data_path, "processed")

os.makedirs(processed_path, exist_ok=True)

#load raw file
file_path = os.path.join(data_path, "GSE152418_p20047_Study1_RawCounts.txt.gz")

print("Loading raw data...")

df = pd.read_csv(file_path, header=None, compression="gzip")

print("Raw shape:", df.shape)

#fix delimiter(manual split)
df = df[0].str.split(",", expand=True)

print("After split:", df.shape)

#fix header
df.columns = df.iloc[0]
df = df[1:]

#set gene id as index
df = df.set_index(df.columns[0])

#convert to numeric
df = df.apply(pd.to_numeric, errors='coerce')

#handel missing values
df = df.fillna(0)

#filter low-count genes
df = df[df.sum(axis=1) > 5]

print("After filtering:", df.shape)

#log transformation
df_log = np.log2(df + 1)

#save output
output_file = os.path.join(processed_path, "normalized_counts.csv")
df_log.to_csv(output_file)

print("\n Preprocessing completed successfully!")
print(" Saved to:", output_file)
print("Final shape:", df_log.shape)