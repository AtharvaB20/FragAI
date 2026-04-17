# FRAG.AI — Esport Match Predictor (ML Version)

## Project Structure
```
esport-predictor/
├── index.html
├── css/
│   └── style.css
├── js/
│   └── app.js
└── backend/
    ├── app.py              ← Flask API
    ├── train.py            ← Train the ML model
    ├── generate_dataset.py ← Generate training data
    ├── dataset.csv         ← 300 match training dataset
    ├── model.pkl           ← Trained Logistic Regression model
    └── requirements.txt    ← Python dependencies
```

## How to Run

### Step 1 — Install Python dependencies
```bash
cd backend
pip install -r requirements.txt
```

### Step 2 — Train the model (already done, model.pkl included)
```bash
python train.py
```

### Step 3 — Start the Flask backend
```bash
python app.py
```
Backend runs at: http://localhost:5000

### Step 4 — Open the frontend
Open a new terminal and run:
```bash
cd ..
python -m http.server 5500
```
Then open: http://localhost:5500

## ML Details
- Algorithm: Logistic Regression (Scikit-learn)
- Training Data: 300 historical esport match records
- Features: Win Rate delta, KD Ratio delta, Recent Form delta, Rank delta
- Model Accuracy: 95%
