import joblib
import pandas as pd

# model yolu
model_path = r"H:\betmind-ai\ai_models\saved_models\elite_model.pkl"

# veri yolu
data_path = r"H:\betmind-ai\data_pipeline\output\top5_leagues_2023.csv"

# modeli yükle
model = joblib.load(model_path)

# veriyi oku
df = pd.read_csv(data_path)

# tahmin yapılacak takım isimleri
home_team = "Galatasaray"
away_team = "Fenerbahce"

# takım geçmiş istatistiklerini hesapla
def calculate_team_stats(df, team_name, last_n=5):
    team_matches = df[
        (df["home_team"] == team_name) | (df["away_team"] == team_name)
    ].copy()

    team_matches = team_matches.tail(last_n)

    if len(team_matches) == 0:
        return {
            "points_avg": 0,
            "goal_diff_avg": 0,
            "win_rate": 0
        }

    points = []
    goal_diffs = []
    wins = []

    for _, row in team_matches.iterrows():
        if row["home_team"] == team_name:
            goals_for = row["home_goals"]
            goals_against = row["away_goals"]
        else:
            goals_for = row["away_goals"]
            goals_against = row["home_goals"]

        if goals_for > goals_against:
            point = 3
            win = 1
        elif goals_for == goals_against:
            point = 1
            win = 0
        else:
            point = 0
            win = 0

        points.append(point)
        goal_diffs.append(goals_for - goals_against)
        wins.append(win)

    return {
        "points_avg": sum(points) / len(points),
        "goal_diff_avg": sum(goal_diffs) / len(goal_diffs),
        "win_rate": sum(wins) / len(wins)
    }

# iki takım için istatistikleri al
home_stats = calculate_team_stats(df, home_team)
away_stats = calculate_team_stats(df, away_team)

# modele verilecek feature tablosu
sample_match = pd.DataFrame([{
    "home_points_avg": home_stats["points_avg"],
    "away_points_avg": away_stats["points_avg"],
    "home_goal_diff": home_stats["goal_diff_avg"],
    "away_goal_diff": away_stats["goal_diff_avg"],
    "home_win_rate": home_stats["win_rate"],
    "away_win_rate": away_stats["win_rate"]
}])

# tahmin
prediction = model.predict(sample_match)[0]
probabilities = model.predict_proba(sample_match)[0]

# sonuç haritası
result_map = {
    0: "X (Beraberlik)",
    1: "1 (Ev Sahibi Kazanır)",
    2: "2 (Deplasman Kazanır)"
}

print("Takımlar:")
print(f"{home_team} vs {away_team}")
print()

print("Hesaplanan özellikler:")
print(sample_match)
print()

print("Tahmin sonucu:")
print(result_map[prediction])
print()

print("Olasılıklar:")
print(f"Beraberlik: %{probabilities[0] * 100:.2f}")
print(f"Ev sahibi: %{probabilities[1] * 100:.2f}")
print(f"Deplasman: %{probabilities[2] * 100:.2f}")