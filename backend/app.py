from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np
import os

app = Flask(__name__)
CORS(app)  # Allow frontend to call the API

# ── Load trained model ────────────────────────────────────
BASE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE, 'model.pkl'), 'rb') as f:
    saved = pickle.load(f)

model   = saved['model']
scaler  = saved['scaler']
features= saved['features']

# ── Prediction Route ──────────────────────────────────────
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    try:
        # Extract team stats from request
        a_wr   = float(data['a_wr'])
        a_kd   = float(data['a_kd'])
        a_form = float(data['a_form'])
        a_rank = float(data['a_rank'])

        b_wr   = float(data['b_wr'])
        b_kd   = float(data['b_kd'])
        b_form = float(data['b_form'])
        b_rank = float(data['b_rank'])

    except (KeyError, ValueError) as e:
        return jsonify({'error': f'Invalid input: {str(e)}'}), 400

    # Feature engineering — same as training
    delta_wr   = a_wr   - b_wr
    delta_kd   = a_kd   - b_kd
    delta_form = a_form - b_form
    delta_rank = b_rank - a_rank   # lower rank = better, so B - A

    X = np.array([[delta_wr, delta_kd, delta_form, delta_rank]])
    X_scaled = scaler.transform(X)

    # Get probability from trained model
    prob = model.predict_proba(X_scaled)[0]
    prob_b = round(float(prob[0]) * 100)
    prob_a = round(float(prob[1]) * 100)

    # Confidence level
    diff = abs(prob_a - prob_b)
    if   diff >= 50: confidence = "Very High"
    elif diff >= 35: confidence = "High"
    elif diff >= 20: confidence = "Medium"
    elif diff >= 10: confidence = "Low"
    else:            confidence = "Very Low"

    winner = 'A' if prob_a >= prob_b else 'B'

    return jsonify({
        'prob_a':     prob_a,
        'prob_b':     prob_b,
        'winner':     winner,
        'confidence': confidence,
        'diff':       diff
    })

# ── Model Info Route ──────────────────────────────────────
@app.route('/model-info', methods=['GET'])
def model_info():
    coefs = {f: round(float(c), 4) for f, c in zip(features, model.coef_[0])}
    return jsonify({
        'algorithm':   'Logistic Regression',
        'trained_on':  '300 esport matches',
        'features':    features,
        'coefficients': coefs,
        'intercept':   round(float(model.intercept_[0]), 4)
    })

if __name__ == '__main__':
    print("FRAG.AI Backend running on http://localhost:5000")
    app.run(debug=True, port=5000)
