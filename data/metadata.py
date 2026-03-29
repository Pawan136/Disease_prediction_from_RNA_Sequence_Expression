import pandas as pd

df = pd.read_csv("data/processed/normalized_counts.csv", index_col=0)

samples = df.columns

meta = pd.DataFrame({
    "sample_id": samples,
    "condition": ["control"]*(len(samples)//2) + ["disease"]*(len(samples) - len(samples)//2)
})

meta.to_csv("data/metadata.csv", index=False)

print("metadata created")
print(meta.head())