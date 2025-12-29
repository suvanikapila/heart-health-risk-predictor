import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder
import joblib

# Load dataset
df = pd.read_csv("ml/dataset/heart.csv")

# 🔴 DROP ID COLUMN (CRITICAL FIX)
if "id" in df.columns:
    df = df.drop("id", axis=1)

# Encode categorical columns
label_encoder = LabelEncoder()
for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = label_encoder.fit_transform(df[col])

# Separate features and target
target_column = "num"
X = df.drop(target_column, axis=1)
y = df[target_column]

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Save scaler and feature names
joblib.dump(scaler, "backend/model/scaler.pkl")
joblib.dump(list(X.columns), "backend/model/feature_names.pkl")

print("Preprocessing done. ID removed. Scaler & feature names saved.")
