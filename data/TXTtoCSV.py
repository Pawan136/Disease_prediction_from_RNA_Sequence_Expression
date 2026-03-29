import pandas as pd
import os

print(" Loading raw file...")

df = pd.read_csv(
    "data/GSE152418_p20047_Study1_RawCounts.txt.gz",
    header=None,
    compression="gzip"
)

print("Raw shape:", df.shape)

# FIX: split comma-separated column
df = df[0].str.split(",", expand=True)

print("After split:", df.shape)

# Set header
df.columns = df.iloc[0]
df = df[1:]

# Set gene ID index
df = df.set_index(df.columns[0])

# Convert to numeric
df = df.apply(pd.to_numeric, errors='coerce')

# Remove rows with all NaN
df = df.dropna(how='all')

# Remove duplicate genes
df = df[~df.index.duplicated(keep='first')]

# Fill missing values
df = df.fillna(0)

# Clean gene IDs
df.index = df.index.astype(str).str.strip()
df.index = df.index.str.split('.').str[0]

# Remove duplicates
df = df[~df.index.duplicated(keep='first')]

# Save counts.csv
df.to_csv("data/counts.csv")

print("counts.csv created successfully")
print("Final shape:", df.shape)