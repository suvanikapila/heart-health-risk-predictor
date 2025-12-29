import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib

# 1. Loading the dataset
df = pd.read_csv("ml/dataset/heart.csv")

# 2. Removing missing values
df = df.dropna()

# 3. Encoding categorical columns
label_encoder = LabelEncoder()
for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = label_encoder.fit_transform(df[col])

# 4. Separating features and target
target_column = "num"   # correct target column
X = df.drop(target_column, axis=1)
y = df[target_column]

# 5. Loading trained model
model = joblib.load("backend/model/heart_model.pkl")

# 6. Making predictions
y_pred = model.predict(X)

# 7. Evaluation metrics
accuracy = accuracy_score(y, y_pred)
cm = confusion_matrix(y, y_pred)
report = classification_report(y, y_pred)

print("Model Evaluation Results")
print("------------------------")
print("Accuracy:", accuracy)
print("\nConfusion Matrix:\n", cm)
print("\nClassification Report:\n", report)
