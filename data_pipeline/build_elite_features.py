import pandas as pd

df = pd.read_csv("output/top5_leagues_2023.csv")

teams = {}

rows = []

for i, row in df.iterrows():

    home = row["home_team"]
    away = row["away_team"]

    if home not in teams:
        teams[home] = {
            "points":[],
            "goal_diff":[],
            "wins":[]
        }

    if away not in teams:
        teams[away] = {
            "points":[],
            "goal_diff":[],
            "wins":[]
        }

    home_points_avg = sum(teams[home]["points"][-5:]) / 5 if len(teams[home]["points"])>=5 else 0
    away_points_avg = sum(teams[away]["points"][-5:]) / 5 if len(teams[away]["points"])>=5 else 0

    home_goal_diff = sum(teams[home]["goal_diff"][-5:]) / 5 if len(teams[home]["goal_diff"])>=5 else 0
    away_goal_diff = sum(teams[away]["goal_diff"][-5:]) / 5 if len(teams[away]["goal_diff"])>=5 else 0

    home_win_rate = sum(teams[home]["wins"][-5:]) / 5 if len(teams[home]["wins"])>=5 else 0
    away_win_rate = sum(teams[away]["wins"][-5:]) / 5 if len(teams[away]["wins"])>=5 else 0

    rows.append({
        "home_points_avg":home_points_avg,
        "away_points_avg":away_points_avg,
        "home_goal_diff":home_goal_diff,
        "away_goal_diff":away_goal_diff,
        "home_win_rate":home_win_rate,
        "away_win_rate":away_win_rate,
        "result":1 if row["home_goals"]>row["away_goals"] else 2 if row["home_goals"]<row["away_goals"] else 0
    })

    home_points = 3 if row["home_goals"]>row["away_goals"] else 1 if row["home_goals"]==row["away_goals"] else 0
    away_points = 3 if row["away_goals"]>row["home_goals"] else 1 if row["away_goals"]==row["home_goals"] else 0

    teams[home]["points"].append(home_points)
    teams[home]["goal_diff"].append(row["home_goals"]-row["away_goals"])
    teams[home]["wins"].append(1 if home_points==3 else 0)

    teams[away]["points"].append(away_points)
    teams[away]["goal_diff"].append(row["away_goals"]-row["home_goals"])
    teams[away]["wins"].append(1 if away_points==3 else 0)

feature_df = pd.DataFrame(rows)

feature_df.to_csv("output/elite_features.csv", index=False)

print("Elite feature dataset hazır")
print(feature_df.head())