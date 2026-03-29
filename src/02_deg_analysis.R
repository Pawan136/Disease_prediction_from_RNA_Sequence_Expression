library(DESeq2)

#load data
counts_df <- read.csv(
  "c:/Users/pc/OneDrive/Desktop/Rna -seq/data/counts.csv",
  header = TRUE,
  stringsAsFactors = FALSE,
  check.names = FALSE
)

#remove completely empty rows
counts_df <- counts_df[rowSums(is.na(counts_df)) < ncol(counts_df), ]

#extract gene names safely
gene_names <- counts_df[,1]

#replace NA or empty gene names
gene_names[is.na(gene_names) | gene_names == ""] <- paste0("gene_", seq_len(sum(is.na(gene_names) | gene_names == "")))

#remove gene column
counts <- counts_df[,-1]

#fix duplicate gene names
gene_names <- make.unique(as.character(gene_names))

#assign rownames AFTER cleaning
rownames(counts) <- gene_names

#fix duplicate column names (VERY IMPORTANT)
colnames(counts) <- make.unique(colnames(counts))

#convert to numeric matrix
counts <- as.matrix(counts)
mode(counts) <- "numeric"

#load metadata
coldata <- read.csv(
  "c:/Users/pc/OneDrive/Desktop/Rna -seq/data/metadata.csv",
  stringsAsFactors = FALSE
)

coldata$condition <- as.factor(coldata$condition)

#align samples
coldata <- coldata[match(colnames(counts), coldata$sample_id), ]
rownames(coldata) <- coldata$sample_id

#create deseq object
dds <- DESeqDataSetFromMatrix(
  countData = round(counts),
  colData = coldata,
  design = ~ condition
)

#filter low counts
dds <- dds[rowSums(counts(dds)) > 10, ]

#run deseq2
dds <- DESeq(dds)

res <- results(dds)
res <- as.data.frame(res)

#save results
dir.create(
  "c:/Users/pc/OneDrive/Desktop/Rna -seq/results/deg",
  recursive = TRUE,
  showWarnings = FALSE
)

write.csv(
  res,
  "c:/Users/pc/OneDrive/Desktop/Rna -seq/results/deg/deg_results.csv"
)

cat("DEG Analysis Completed\n")