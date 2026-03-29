#  Disease Prediction from RNA-Seq Gene Expression

---

## Project Structure

```text
Rna-seq/
│
├── .venv/                     # Virtual environment
├── app/
│   └── 05_streamlit.py       # Streamlit web app
│
├── data/
│   ├── processed/
│   │   ├── normalized_counts.csv
│   │   └── counts.csv
│   ├── GSE152418_p20047_Study1_RawCounts.txt.gz
│   ├── metadata.csv
│   ├── metadata.py
│   └── TXTtoCSV.py
│
├── models/
│   ├── rf_model.pkl
│   ├── selector.pkl
│   └── label_encoder.pkl
│
├── notebooks/
│   ├── 01_preprocessing.ipynb
│   ├── 02_DEG_analysis.ipynb
│   ├── 03_pathway_analysis.ipynb
│   ├── 04_visualization.ipynb
│   └── 05_ml_model.ipynb
│
├── results/
│   ├── deg/
│   ├── deg_analysis/
│   ├── pathway/
│   └── plots/
│
├── src/
│   ├── 01_preprocessing.py
│   ├── 02_deg_analysis.R
│   ├── 03_pathway_analysis.R
│   └── 04_ml_model.py
│   
├── .gitignore
├── README.md
└── requirements.txt
```

---

# Overview

This project implements a **complete bioinformatics + machine learning pipeline** to predict disease status from RNA-seq gene expression data.

It bridges:

*  Biological data processing
*  Statistical analysis
*  Machine learning
*  Interactive deployment

---

# Objectives

RNA-seq datasets contain **~40,000+ gene features**, making them:

* High-dimensional
* Noisy
* Complex to interpret

### Goals:

* Identify disease-associated expression patterns
* Reduce dimensionality
* Build a predictive ML model
* Provide an interactive prediction system

---

# Pipeline Architecture

```text
Raw RNA-seq Data
        ↓
Data Cleaning & Formatting
        ↓
Normalization (Counts → Expression Matrix)
        ↓
Differential Gene Expression (DESeq2)
        ↓
Pathway Analysis (Biological Interpretation)
        ↓
Feature Selection (Variance Threshold)
        ↓
Machine Learning (Random Forest)
        ↓
Prediction + Visualization (Streamlit App)
```

---

#  Step-by-Step Explanation

---

## 1. Data Preprocessing

**Source**
NCBI GEO (Gene Expression Omnibus)

**Dataset ID**
GSE152418

**Raw File Used**
GSE152418_p20047_Study1_RawCounts.txt.gz


**Dataset Description**
Contains RNA-seq gene expression counts
Represents disease vs control samples
High-dimensional biological data

**Dataset Size**
Feature	Value
Genes	~42,000
Samples	34
Data Type	Count Matrix

**File:** `src/01_preprocessing.py`

### Tasks:

* Convert raw `.txt.gz` RNA-seq file → structured matrix
* Handle missing values
* Remove duplicate gene IDs
* Convert to numeric expression matrix

### Output:

```text
data/processed/counts.csv
data/processed/normalized_counts.csv
```

---

## 2. Differential Gene Expression (DEG)

**File:** `src/02_deg_analysis.R`

### Method:

* Uses **DESeq2**
* Statistical modeling of gene counts

### Outputs:

* log2 Fold Change
* Adjusted p-values (FDR)

### Purpose:

```text
Identify genes significantly different between disease vs control
```

---

## 3. Pathway Analysis

**File:** `src/03_pathway_analysis.R`

### Method:

* Enrichr API
* Gene Ontology (GO) enrichment

### Purpose:

```text
Translate gene lists → biological meaning
```

Example:

* Extracellular matrix organization
* Apoptotic signaling pathways

---

## 4. Visualization

**Notebook:** `04_visualization.ipynb`

### Plots:

 Volcano Plot

* Significance vs fold-change

 PCA Plot

* Sample clustering

---

## 5. Machine Learning Model

**File:** `src/04_ml_model.py`

### Steps:

####  Feature Selection

```text
VarianceThreshold → removes low-variance genes
```

####  Model

```text
Random Forest Classifier
```

####  Training

* Train/test split
* Stratified sampling

####  Evaluation

* Accuracy
* ROC-AUC (safe handling)
* Classification report

---

---

## 6. Streamlit Web App

**File:** `app/05_streamlit.py`

##  Streamlit App Interface

![App Screenshot](app/Screenshot_2026-03-28_190444.png)

![App Screenshot](app/Screenshot_2026-03-28_190410.png)

### Features:

1. Upload gene expression file
2. Data inspection (genes, samples)
3. Multi-sample prediction
4. Summary visualization
5. Interactive UI

---

#  Dataset

* Source: GEO (NCBI)
* Dataset ID: GSE152418
* Size:

  * ~42,000 genes
  * ~34 samples

---

#  Results

### Model Output:

```text
Sample-wise predictions:
S145 → Control
S147 → Control
...
```

![App Screenshot](results/plots/pca_final.png)

![App Screenshot](results/plots/volcano_final.png)

---

---

#  Technologies Used

###  Bioinformatics

* DESeq2 (R)
* Enrichr API

###  Machine Learning

* Python (Scikit-learn)
* Random Forest
* Feature selection

###  Visualization

* Matplotlib
* PCA
* Volcano plots

###  Deployment

* Streamlit

---

#  How to Run

---

## 1️. Setup environment

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

---

## 2️. Run ML pipeline

```bash
python src/04_ml_model.py
```

---

## 3️. Launch web app

```bash
streamlit run app/05_streamlit.py
```

---

# Input Format

Upload:

```text
normalized_counts.csv
```

Format:

* Rows → Genes
* Columns → Samples

---

#  Key Learnings

* Handling high-dimensional biological data
* Combining statistics + ML
* Feature selection importance
* Biological interpretation of ML results
* End-to-end pipeline building

---

#  Highlights

```text
✔ 42K+ feature handling
✔ Bioinformatics + ML integration
✔ Real-world dataset
✔ Interactive deployment
✔ Modular code structure
```

---

```text
This project demonstrates a complete pipeline:
From raw RNA-seq data → biological insight → predictive AI system
```

---

#  Author

**Pawan Kumar Chaurasia**

---



