import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score

# Load dataset
df = pd.read_csv("ml/heart.csv")

TARGET = "num"

#encode categorical columns
categorical_cols = df.select_dtypes(include=["object"]).columns

label_encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col].astype(str))
    label_encoders[col] = le

#split features and targets
X = df.drop(columns=[TARGET])
y = df[TARGET]

#impute missing values
imputer = SimpleImputer(strategy="mean")
X = imputer.fit_transform(X)

#scale
scaler = StandardScaler()
X = scaler.fit_transform(X)

#train model
model = LogisticRegression(max_iter=3000)
model.fit(X, y)


joblib.dump(model, "backend/model/heart_model.pkl")
joblib.dump(scaler, "backend/model/scaler.pkl")
joblib.dump(imputer, "backend/model/imputer.pkl")
joblib.dump(label_encoders, "backend/model/label_encoders.pkl")

print("Model trained successfully")
print("Total features:", X.shape[1])



# Predictions
y_pred = model.predict(X)
y_prob = model.predict_proba(X)[:, 1]

print("Accuracy:", accuracy_score(y, y_pred))
print("ROC-AUC:", roc_auc_score(y, y_prob))
print("\nClassification Report:\n", classification_report(y, y_pred))
