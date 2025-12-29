from flask import Flask, request, jsonify, render_template
import joblib, numpy as np
from model.feature_order import FEATURE_ORDER

app = Flask(__name__, static_folder="static", template_folder="templates")

model = joblib.load("backend/model/heart_model.pkl")
scaler = joblib.load("backend/model/scaler.pkl")
imputer = joblib.load("backend/model/imputer.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    try:
        x = np.array([float(data[f]) for f in FEATURE_ORDER]).reshape(1, -1)
    except KeyError as e:
        return jsonify({"error": f"Missing feature {str(e)}"}), 400

    x = imputer.transform(x)
    x = scaler.transform(x)

    prob = model.predict_proba(x)[0][1]

    return jsonify({
        "risk_probability": round(float(prob), 4)
    })

if __name__ == "__main__":
    app.run(debug=True)
