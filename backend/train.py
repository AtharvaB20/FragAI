import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report
import pickle

# ── Load dataset ──────────────────────────────────────────
df = pd.read_csv('dataset.csv')

# ── Feature Engineering ───────────────────────────────────
# Compute deltas (Team A - Team B) as features
df['delta_wr']   = df['win_rate_a']   - df['win_rate_b']
df['delta_kd']   = df['kd_ratio_a']   - df['kd_ratio_b']
df['delta_form'] = df['recent_form_a']- df['recent_form_b']
df['delta_rank'] = df['rank_b']        - df['rank_a']   # lower rank = better

features = ['delta_wr', 'delta_kd', 'delta_form', 'delta_rank']
X = df[features].values
y = df['team_a_wins'].values

# ── Train / Test Split ────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ── Scale Features ────────────────────────────────────────
scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc  = scaler.transform(X_test)

# ── Train Logistic Regression ─────────────────────────────
model = LogisticRegression(random_state=42, max_iter=1000)
model.fit(X_train_sc, y_train)

# ── Evaluate ──────────────────────────────────────────────
y_pred = model.predict(X_test_sc)
acc = accuracy_score(y_test, y_pred)
print(f"\nModel Accuracy: {acc:.2%}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=["Team B Wins", "Team A Wins"]))
print(f"\nLearned Coefficients:")
for feat, coef in zip(features, model.coef_[0]):
    print(f"  {feat:15s} : {coef:.4f}")

# ── Save model & scaler ───────────────────────────────────
with open('model.pkl', 'wb') as f:
    pickle.dump({'model': model, 'scaler': scaler, 'features': features}, f)

print("\nModel saved to backend/model.pkl")
