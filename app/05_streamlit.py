# ===============================
# 1. IMPORT LIBRARIES
# ===============================
import streamlit as st
import pandas as pd
import joblib
import os

# ===============================
# 2. PAGE CONFIG
# ===============================
st.set_page_config(
    page_title="Gene Expression Disease Predictor",
    layout="wide"
)

# ===============================
# 3. LOAD MODEL
# ===============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = joblib.load(os.path.join(BASE_DIR, "models", "rf_model.pkl"))
selector = joblib.load(os.path.join(BASE_DIR, "models", "selector.pkl"))
le = joblib.load(os.path.join(BASE_DIR, "models", "label_encoder.pkl"))

# ===============================
# 4. HEADER
# ===============================
st.title("🧬 Disease Prediction from Gene Expression")
st.markdown("""
Upload normalized RNA-seq gene expression data to predict disease status.

**Pipeline:**
RNA-seq → Normalization → Feature Selection → ML Prediction
""")

# ===============================
# 5. SIDEBAR
# ===============================
st.sidebar.header("📊 About")
st.sidebar.info("""
This app predicts disease condition using:
- Random Forest classifier
- Variance-based feature selection
- RNA-seq gene expression data

Input format:
- normalized_counts.csv
- Genes as rows
- Samples as columns
""")

# ===============================
# 6. FILE UPLOAD
# ===============================
uploaded = st.file_uploader("📂 Upload Gene Expression CSV", type=["csv"])

if uploaded:

    try:
        df = pd.read_csv(uploaded, index_col=0)

        st.success("✅ File uploaded successfully")

        # ===============================
        # DATA OVERVIEW
        # ===============================
        st.subheader("📊 Data Overview")

        col1, col2, col3 = st.columns(3)
        col1.metric("Genes", df.shape[0])
        col2.metric("Samples", df.shape[1])
        col3.metric("Missing Values", int(df.isnull().sum().sum()))

        # ===============================
        # DATA PREVIEW
        # ===============================
        st.subheader("🔬 Preview (Top Genes)")
        st.dataframe(df.head(), use_container_width=True)

        # ===============================
        # PREPROCESSING
        # ===============================
        X = df.T

        # ✅ SAVE sample names BEFORE transform
        sample_names = X.index

        # Feature selection
        X = selector.transform(X)

        # ===============================
        # PREDICTION
        # ===============================
        pred = model.predict(X)
        labels = le.inverse_transform(pred)

        # ===============================
        # RESULTS
        # ===============================
        st.subheader("🧠 Prediction Results")

        results_df = pd.DataFrame({
            "Sample": sample_names,
            "Prediction": labels
        })

        st.dataframe(results_df, use_container_width=True)

        # ===============================
        # SUMMARY CHART
        # ===============================
        st.subheader("📈 Summary")

        summary = results_df["Prediction"].value_counts()
        st.bar_chart(summary)

        # ===============================
        # FINAL MESSAGE
        # ===============================
        if "Disease" in summary.index:
            st.error("⚠️ Disease patterns detected in dataset")
        else:
            st.success("✅ Samples resemble Control group")

    except Exception as e:
        st.error(f"❌ Error processing file: {e}")

else:
    st.info("📂 Please upload a gene expression file to begin.")