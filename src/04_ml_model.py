#import libraries
import pandas as pd
import numpy as np
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score
from sklearn.preprocessing import LabelEncoder
from sklearn.feature_selection import VarianceThreshold


#path setup
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_path = os.path.join(BASE_DIR, "data")
processed_path = os.path.join(data_path, "processed")
model_path = os.path.join(BASE_DIR, "models")

#create models folder
os.makedirs(model_path, exist_ok=True)


#load data
X_raw = pd.read_csv(os.path.join(processed_path, "normalized_counts.csv"), index_col=0)
meta = pd.read_csv(os.path.join(data_path, "metadata.csv"))

#align data
meta = meta.set_index("sample_id")
X_raw = X_raw[meta.index]

X = X_raw.T
y = meta['condition']

print("X shape:", X.shape)
print("y shape:", y.shape)

#feature selection
selector = VarianceThreshold(threshold=0.01)
X = selector.fit_transform(X)

print("After feature selection:", X.shape)

#encode labels
le = LabelEncoder()
y_encoded = le.fit_transform(y)

#train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded,
    test_size=0.2,
    random_state=42,
    stratify=y_encoded
)

#train model
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

#save model + preprocessor
joblib.dump(model, os.path.join(model_path, "rf_model.pkl"))
joblib.dump(selector, os.path.join(model_path, "selector.pkl"))
joblib.dump(le, os.path.join(model_path, "label_encoder.pkl"))

print("✅ Model saved successfully")


#predictions
y_pred = model.predict(X_test)

# Safe probability handling
if len(np.unique(y_test)) > 1:
    y_prob = model.predict_proba(X_test)[:, 1]
else:
    y_prob = None

#evaluation
accuracy = accuracy_score(y_test, y_pred)

#ROC-AUC
if y_prob is not None and len(np.unique(y_test)) > 1:
    roc_auc = roc_auc_score(y_test, y_prob)
else:
    roc_auc = "Not defined (single class)"

print("\n=== RESULTS ===")
print("Accuracy:", accuracy)
print("ROC-AUC:", roc_auc)

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))