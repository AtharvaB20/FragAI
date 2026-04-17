import pandas as pd
import numpy as np

np.random.seed(42)
N = 300

# Generate realistic esport match data
win_rate_a   = np.random.uniform(30, 90, N)
kd_ratio_a   = np.random.uniform(0.5, 2.5, N)
recent_form_a= np.random.randint(0, 6, N)
rank_a       = np.random.randint(1, 51, N)

win_rate_b   = np.random.uniform(30, 90, N)
kd_ratio_b   = np.random.uniform(0.5, 2.5, N)
recent_form_b= np.random.randint(0, 6, N)
rank_b       = np.random.randint(1, 51, N)

# Generate realistic outcome based on stats
# Higher win_rate, kd, form and lower rank = higher chance of winning
score_a = (
    0.40 * win_rate_a +
    15.0 * kd_ratio_a +
    5.0  * recent_form_a +
    -0.5 * rank_a
)
score_b = (
    0.40 * win_rate_b +
    15.0 * kd_ratio_b +
    5.0  * recent_form_b +
    -0.5 * rank_b
)

# Add noise to make it realistic (not perfectly deterministic)
noise = np.random.normal(0, 8, N)
team_a_wins = ((score_a + noise) > score_b).astype(int)

df = pd.DataFrame({
    'win_rate_a':    win_rate_a.round(2),
    'kd_ratio_a':    kd_ratio_a.round(2),
    'recent_form_a': recent_form_a,
    'rank_a':        rank_a,
    'win_rate_b':    win_rate_b.round(2),
    'kd_ratio_b':    kd_ratio_b.round(2),
    'recent_form_b': recent_form_b,
    'rank_b':        rank_b,
    'team_a_wins':   team_a_wins
})

df.to_csv('/home/claude/esport-ml/backend/dataset.csv', index=False)
print(f"Dataset created: {N} matches, Team A win rate: {team_a_wins.mean():.2%}")
print(df.head())
