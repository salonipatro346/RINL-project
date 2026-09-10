from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request, send_from_directory

from database.db import get_prediction_history, init_db, save_prediction

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
MODEL_PATH = BASE_DIR / "models" / "decision_tree_model.pkl"

app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="")
app.config["JSON_SORT_KEYS"] = False

init_db()
model = joblib.load(MODEL_PATH)
FEATURE_COLUMNS = ["Aggregated Power", "Voltage", "Current", "Power"]


@app.route("/")
def index():
    return send_from_directory(str(FRONTEND_DIR), "index.html")


@app.route("/health")
def health():
    return jsonify({"status": "ok", "model": MODEL_PATH.name})


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}

    required_fields = ["aggregated_power", "voltage", "current", "power"]
    missing = [field for field in required_fields if field not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    try:
        values = [
            float(data["aggregated_power"]),
            float(data["voltage"]),
            float(data["current"]),
            float(data["power"]),
        ]
    except (TypeError, ValueError):
        return jsonify({"error": "All numeric values must be valid numbers."}), 400

    input_df = pd.DataFrame([values], columns=FEATURE_COLUMNS)
    prediction = model.predict(input_df)[0]
    probabilities = model.predict_proba(input_df)
    confidence = round(float(probabilities.max() * 100), 2)

    result = {
        "appliance": str(prediction),
        "confidence": confidence,
    }

    save_prediction({
        "aggregated_power": values[0],
        "voltage": values[1],
        "current": values[2],
        "power": values[3],
        "appliance": result["appliance"],
        "confidence": result["confidence"],
    })

    return jsonify(result)


@app.route("/history")
def history():
    return jsonify({"history": get_prediction_history(10)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
