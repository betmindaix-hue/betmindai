import pandas as pd

df = pd.read_csv("output/top5_leagues_2023.csv")

teams = {}

rows = []

for index, row in df.iterrows():

    home = row["home_team"]
    away = row["away_team"]

    if home not in teams:
        teams[home] = {"goals_scored":0,"goals_conceded":0,"matches":0}

    if away not in teams:
        teams[away] = {"goals_scored":0,"goals_conceded":0,"matches":0}

    home_avg_goals = teams[home]["goals_scored"] / teams[home]["matches"] if teams[home]["matches"]>0 else 0
    away_avg_goals = teams[away]["goals_scored"] / teams[away]["matches"] if teams[away]["matches"]>0 else 0

    rows.append({
        "home_avg_goals": home_avg_goals,
        "away_avg_goals": away_avg_goals,
        "result": 1 if row["home_goals"]>row["away_goals"] else 2 if row["home_goals"]<row["away_goals"] else 0
    })

    teams[home]["goals_scored"] += row["home_goals"]
    teams[home]["goals_conceded"] += row["away_goals"]
    teams[home]["matches"] += 1

    teams[away]["goals_scored"] += row["away_goals"]
    teams[away]["goals_conceded"] += row["home_goals"]
    teams[away]["matches"] += 1

feature_df = pd.DataFrame(rows)

feature_df.to_csv("output/feature_dataset.csv", index=False)

print("Feature dataset oluşturuldu")
print(feature_df.head())