from flask import Flask, request, jsonify, send_from_directory
import pandas as pd
import joblib
import os

app = Flask(__name__)

# Load model and feature columns
model = joblib.load("car_price_model.pkl")
model_columns = joblib.load("model_columns.pkl")


# Home Page
@app.route("/")
def home():
    return send_from_directory(".", "index.html")


# CSS
@app.route("/style.css")
def style():
    return send_from_directory(".", "style.css")


# JavaScript
@app.route("/script.js")
def script():
    return send_from_directory(".", "script.js")


# Prediction API
@app.route("/predict", methods=["POST"])
def predict():

    try:

        data = request.get_json()

        # Create dataframe with all columns initialized to 0
        input_data = pd.DataFrame([[0] * len(model_columns)], columns=model_columns)

        # Numerical features
        input_data.at[0, "km_driven"] = data["km_driven"]
        input_data.at[0, "Age"] = data["Age"]

        # Fuel
        fuel = f"fuel_{data['fuel']}"
        if fuel in input_data.columns:
            input_data.at[0, fuel] = 1

        # Seller Type
        seller = f"seller_type_{data['seller_type']}"
        if seller in input_data.columns:
            input_data.at[0, seller] = 1

        # Transmission
        transmission = f"transmission_{data['transmission']}"
        if transmission in input_data.columns:
            input_data.at[0, transmission] = 1

        # Owner
        owner = f"owner_{data['owner']}"
        if owner in input_data.columns:
            input_data.at[0, owner] = 1

        prediction = model.predict(input_data)[0]

        return jsonify({
            "predicted_price": round(float(prediction), 2)
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        })


if __name__ == "__main__":
    app.run(debug=True)
    