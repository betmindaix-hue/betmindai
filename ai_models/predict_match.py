import joblib
import pandas as pd

# kayıtlı modeli yükle
model_path = r"H:\betmind-ai\ai_models\saved_models\elite_model.pkl"
model = joblib.load(model_path)

# örnek maç feature'ları
# bunlar şimdilik elle giriliyor
sample_match = pd.DataFrame([{
    "home_points_avg": 2.0,
    "away_points_avg": 1.2,
    "home_goal_diff": 1.0,
    "away_goal_diff": -0.2,
    "home_win_rate": 0.6,
    "away_win_rate": 0.2
}])

# tahmin
prediction = model.predict(sample_match)[0]
probabilities = model.predict_proba(sample_match)[0]

# sonucu yazıya çevir
result_map = {
    0: "X (Beraberlik)",
    1: "1 (Ev Sahibi Kazanır)",
    2: "2 (Deplasman Kazanır)"
}

print("Tahmin sonucu:")
print(result_map[prediction])
print()

print("Olasılıklar:")
print(f"Beraberlik: %{probabilities[0] * 100:.2f}")
print(f"Ev sahibi: %{probabilities[1] * 100:.2f}")
print(f"Deplasman: %{probabilities[2] * 100:.2f}")