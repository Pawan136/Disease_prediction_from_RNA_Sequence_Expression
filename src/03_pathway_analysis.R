#loading required packages
if (!require("httr")) install.packages("httr")
if (!require("jsonlite")) install.packages("jsonlite")

library(httr)
library(jsonlite)

#loading deg-results
deg <- read.csv("c:/Users/pc/OneDrive/Desktop/Rna -seq/results/deg/deg_results.csv")

#filter significant genes
sig_genes <- deg[
  deg$padj < 0.05 & abs(deg$log2FoldChange) > 1,
]

cat("Significant genes:", nrow(sig_genes), "\n")

#extra ensembl ids
gene_list <- as.character(sig_genes[,1])
gene_list <- unique(na.omit(gene_list))
gene_list <- gene_list[gene_list != ""]

cat("Valid ENSEMBL genes:", length(gene_list), "\n")

#convert ensembl → symbol
response <- POST(
  "https://mygene.info/v3/query",
  body = list(
    q = paste(gene_list, collapse = ","),
    scopes = "ensembl.gene",
    fields = "symbol",
    species = "human"
  ),
  encode = "form"
)

res <- fromJSON(content(response, "text"))

gene_symbols <- unique(res$symbol)
gene_symbols <- gene_symbols[!is.na(gene_symbols)]

cat("Converted to symbols:", length(gene_symbols), "\n")

if (length(gene_symbols) < 10) {
  stop("❌ Gene conversion failed")
}

#enrichr api call
genes_str <- paste(gene_symbols, collapse = "\n")

response <- POST(
  "https://maayanlab.cloud/Enrichr/addList",
  body = list(
    list = genes_str,
    description = "RNAseq pathway analysis"
  ),
  encode = "multipart"
)

res_json <- fromJSON(content(response, "text"))
user_list_id <- res_json$userListId

cat("Uploaded gene list ID:", user_list_id, "\n")

#get enrichment results
enrich_url <- paste0(
  "https://maayanlab.cloud/Enrichr/enrich?userListId=",
  user_list_id,
  "&backgroundType=GO_Biological_Process_2021"
)

enrich_res <- GET(enrich_url)
enrich_data <- fromJSON(content(enrich_res, "text"))

go_list <- enrich_data$GO_Biological_Process_2021

#safe list → dataframe
go_rows <- lapply(go_list, function(x) {
  data.frame(
    Rank = ifelse(length(x) >= 1, as.numeric(x[1]), NA),
    Term = ifelse(length(x) >= 2, as.character(x[2]), NA),
    P.value = ifelse(length(x) >= 3, as.numeric(x[3]), NA),
    Z.score = ifelse(length(x) >= 4, as.numeric(x[4]), NA),
    Combined.score = ifelse(length(x) >= 5, as.numeric(x[5]), NA),
    Genes = ifelse(length(x) >= 6, as.character(x[6]), NA),
    Adjusted.P.value = ifelse(length(x) >= 7, as.numeric(x[7]), NA),
    stringsAsFactors = FALSE
  )
})

go_results <- do.call(rbind, go_rows)

#saving results
output_dir <- "c:/Users/pc/OneDrive/Desktop/Rna -seq/results/pathway"
dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)

write.csv(
  go_results,
  file.path(output_dir, "go_results.csv"),
  row.names = FALSE
)

cat("Pathway Analysis Completed\n")