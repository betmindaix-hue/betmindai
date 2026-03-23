import pandas as pd

df = pd.read_csv("output/top5_leagues_2023.csv")

teams = {}

rows = []

for i, row in df.iterrows():

    home = row["home_team"]
    away = row["away_team"]

    if home not in teams:
        teams[home] = {"goals":[], "conceded":[], "points":[]}

    if away not in teams:
        teams[away] = {"goals":[], "conceded":[], "points":[]}

    home_last5_goals = sum(teams[home]["goals"][-5:]) / 5 if len(teams[home]["goals"])>=5 else 0
    away_last5_goals = sum(teams[away]["goals"][-5:]) / 5 if len(teams[away]["goals"])>=5 else 0

    home_last5_conceded = sum(teams[home]["conceded"][-5:]) / 5 if len(teams[home]["conceded"])>=5 else 0
    away_last5_conceded = sum(teams[away]["conceded"][-5:]) / 5 if len(teams[away]["conceded"])>=5 else 0

    rows.append({
        "home_last5_goals": home_last5_goals,
        "away_last5_goals": away_last5_goals,
        "home_last5_conceded": home_last5_conceded,
        "away_last5_conceded": away_last5_conceded,
        "result": 1 if row["home_goals"]>row["away_goals"] else 2 if row["home_goals"]<row["away_goals"] else 0
    })

    teams[home]["goals"].append(row["home_goals"])
    teams[home]["conceded"].append(row["away_goals"])

    teams[away]["goals"].append(row["away_goals"])
    teams[away]["conceded"].append(row["home_goals"])


feature_df = pd.DataFrame(rows)

feature_df.to_csv("output/advanced_features.csv", index=False)

print("Advanced feature dataset hazır")
print(feature_df.head())