import pandas as pd

df = pd.read_csv("output/top5_leagues_2023.csv")

teams = {}

rows = []

for i, row in df.iterrows():

    home = row["home_team"]
    away = row["away_team"]

    if home not in teams:
        teams[home] = {
            "goals":[],
            "conceded":[],
            "points":[]
        }

    if away not in teams:
        teams[away] = {
            "goals":[],
            "conceded":[],
            "points":[]
        }

    home_goals_avg = sum(teams[home]["goals"][-5:]) / 5 if len(teams[home]["goals"])>=5 else 0
    away_goals_avg = sum(teams[away]["goals"][-5:]) / 5 if len(teams[away]["goals"])>=5 else 0

    home_conceded_avg = sum(teams[home]["conceded"][-5:]) / 5 if len(teams[home]["conceded"])>=5 else 0
    away_conceded_avg = sum(teams[away]["conceded"][-5:]) / 5 if len(teams[away]["conceded"])>=5 else 0

    home_points_avg = sum(teams[home]["points"][-5:]) / 5 if len(teams[home]["points"])>=5 else 0
    away_points_avg = sum(teams[away]["points"][-5:]) / 5 if len(teams[away]["points"])>=5 else 0

    rows.append({
        "home_goals_avg":home_goals_avg,
        "away_goals_avg":away_goals_avg,
        "home_conceded_avg":home_conceded_avg,
        "away_conceded_avg":away_conceded_avg,
        "home_points_avg":home_points_avg,
        "away_points_avg":away_points_avg,
        "result":1 if row["home_goals"]>row["away_goals"] else 2 if row["home_goals"]<row["away_goals"] else 0
    })

    home_points = 3 if row["home_goals"]>row["away_goals"] else 1 if row["home_goals"]==row["away_goals"] else 0
    away_points = 3 if row["away_goals"]>row["home_goals"] else 1 if row["away_goals"]==row["home_goals"] else 0

    teams[home]["goals"].append(row["home_goals"])
    teams[home]["conceded"].append(row["away_goals"])
    teams[home]["points"].append(home_points)

    teams[away]["goals"].append(row["away_goals"])
    teams[away]["conceded"].append(row["home_goals"])
    teams[away]["points"].append(away_points)

feature_df = pd.DataFrame(rows)

feature_df.to_csv("output/pro_features.csv", index=False)

print("PRO feature dataset hazır")
print(feature_df.head())