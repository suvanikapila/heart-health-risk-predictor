# HEART HEALTH RISK PREDICTOR
An end-to-end Machine Learning project that predicts an individual's heart health risk using clinical and lifestyle data. The system is built using a supervised ML model, deployed via a Flask API, and integrated with an interactive frontend for real-time inference and explainability.

# Project Overview
Cardiovascular diseases are among the leading causes of health risks globally.  
This project aims to predict heart disease risk probability using a trained Machine Learning model, while also providing human-readable explanations based on lifestyle and body metrics.

!! This tool is for awareness and educational purpose only and is not a medical diagnosis.

# Machine Learning Approach
1. Dataset:
- Based on a heart disease dataset (`heart.csv`)
- Includes clinical + lifestyle features
- Target variable: presence or absence of heart disease

2. Key Features Used:
- Age, gender, BMI
- Family history
- Physical activity, sleep quality, stress level
- Diet, smoking, alcohol habits
- Clinical indicators (encoded numerically)

# ML Pipeline
1. Categorical Encoding: Label Encoding
2. Missing Values Handling: Mean Imputation
3. Feature Scaling: StandardScaler
4. Model Training: Logistic Regression
5. Model Evaluation: Accuracy, ROC-AUC
6. Model Persistence: joblib
7. Deployement via Flask API

# Model Details
- Algorithm: Logistic Regression
- Output: Risk Probability (0-1)
- Evaluation Metrics: 
     - Accuracy
     - ROC-AUC Score
     - Classification Report

The ML model is the Sole decision-maker for risk prediction. Frontend logic is only used for visualization and explanation.

# System Architecture
User Input (UI)
      ↓
Frontend (HTML/CSS/JS)
      ↓ POST /predict
Flask API (Backend)
      ↓
Imputer → Scaler → ML Model
      ↓
Risk Probability
      ↓
Interactive Dashboard + Insights

# Tech Stack
1. Machine Learning 
- Python 
- Pandas, Numpy'
- Scikit-learn

2. Backend
- Flask
- Rest API
- joblib (model persistence)

3. Frontend
- HTML, CSS, JavaScript
- Responsive UI
- Animated dashboards

# How to run the project locally
1. Clone the Repository
'''bash 
git clone https://github.com/suvanikapila/heart-health-risk-predictor.git
cd heart-health-risk-predictor

2. Install Dependencies
pip install -r requirements.txt

3. Train the Machine Learning Model
python ml/train.model.py

4. Start the flask server
python backend/app.py

5. Open in Browser
http://127.0.0.1:5000

# Application Screenshots
1. Home Page
![Home Page](screenshots/home.png)

2. User Input Form
![User Input Form](screenshots/form.png)

3. Prediction Result Dashboard
![Prediction Result](screenshots/result.png)

# Key Highlights
- End-to-end ML pipeline from preprocessing to   deployment
- Fully ML-driven risk prediction (no hard-coded rules)
- REST API–based real-time inference
- Explainable outputs using lifestyle and body metrics
- Clean separation between ML logic and UI

