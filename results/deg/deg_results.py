#import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("results/deg_analysis", exist_ok=True)

#load deg results
deg = pd.read_csv("results/deg/deg_results.csv")

print("DEG shape:", deg.shape)
print(deg.head())

#clean data
deg = deg.dropna(subset=['padj', 'log2FoldChange'])

#filter significant genes
sig_genes = deg[
    (deg['padj'] < 0.05) & (abs(deg['log2FoldChange']) > 1)
]

print("Significant genes:", sig_genes.shape[0])

# Save significant genes
sig_genes.to_csv("results/deg_analysis/significant_genes.csv", index=False)

#top genes(up & down)
deg_sorted = deg.sort_values(by="padj")

top_up = deg_sorted[deg_sorted['log2FoldChange'] > 0].head(20)
top_down = deg_sorted[deg_sorted['log2FoldChange'] < 0].head(20)

print("\nTop Upregulated Genes:\n", top_up[['log2FoldChange', 'padj']])
print("\nTop Downregulated Genes:\n", top_down[['log2FoldChange', 'padj']])

# Save
top_up.to_csv("results/deg_analysis/top_upregulated.csv", index=False)
top_down.to_csv("results/deg_analysis/top_downregulated.csv", index=False)

#volcano plot
deg['-log10(padj)'] = -np.log10(deg['padj'])

plt.figure(figsize=(10,6))
sns.scatterplot(
    x='log2FoldChange',
    y='-log10(padj)',
    data=deg,
    alpha=0.5
)

# Highlight significant genes
sig = deg[(deg['padj'] < 0.05) & (abs(deg['log2FoldChange']) > 1)]
plt.scatter(sig['log2FoldChange'], -np.log10(sig['padj']), color='red')

plt.axvline(x=1, linestyle='--', color='black')
plt.axvline(x=-1, linestyle='--', color='black')
plt.axhline(y=-np.log10(0.05), linestyle='--', color='black')

plt.title("Volcano Plot")
plt.xlabel("Log2 Fold Change")
plt.ylabel("-log10(adj p-value)")
plt.savefig("results/deg_analysis/volcano_plot.png")
plt.show()

#heat map(top-50 genes)
# Load normalized counts
expr = pd.read_csv("data/processed/normalized_counts.csv", index_col=0)

top50_genes = deg_sorted.head(50).iloc[:,0]  # first column = gene IDs

# Ensure genes exist
top50_genes = [g for g in top50_genes if g in expr.index]

expr_subset = expr.loc[top50_genes]

plt.figure(figsize=(10,8))
sns.heatmap(expr_subset, cmap='viridis')
plt.title("Top 50 DEGs Heatmap")
plt.savefig("results/deg_analysis/heatmap.png")
plt.show()

#prepare for pathway analysis
#save gene list for enrichment tools (Enrichr / DAVID)

gene_list = sig_genes.iloc[:,0]  # gene IDs

gene_list.to_csv(
    "results/deg_analysis/gene_list.txt",
    index=False,
    header=False
)

print("\nGene list saved for pathway analysis")

#basic stats summary
print("\n=== SUMMARY ===")
print("Total genes:", deg.shape[0])
print("Significant genes:", sig_genes.shape[0])
print("Upregulated:", sum(sig_genes['log2FoldChange'] > 0))
print("Downregulated:", sum(sig_genes['log2FoldChange'] < 0))