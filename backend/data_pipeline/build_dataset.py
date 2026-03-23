import pandas as pd


def build_dataset(fixtures):

    rows = []

    for item in fixtures:

        fixture = item.get("fixture", {})
        teams = item.get("teams", {})
        goals = item.get("goals", {})
        league = item.get("league", {})

        home = teams.get("home", {})
        away = teams.get("away", {})

        home_goals = goals.get("home")
        away_goals = goals.get("away")

        if home_goals is None or away_goals is None:
            continue

        result = 0

        if home_goals > away_goals:
            result = 1
        elif home_goals < away_goals:
            result = -1

        rows.append({
            "league": league.get("name"),
            "home_team": home.get("name"),
            "away_team": away.get("name"),
            "home_goals": home_goals,
            "away_goals": away_goals,
            "goal_diff": home_goals - away_goals,
            "result": result
        })

    df = pd.DataFrame(rows)

    return df