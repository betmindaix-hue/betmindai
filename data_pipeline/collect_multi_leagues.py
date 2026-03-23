import requests
import pandas as pd
import os
import time

API_KEY = "476b5acc471a8fa265da0b284f506468"

headers = {
    "x-apisports-key": API_KEY
}

url = "https://v3.football.api-sports.io/fixtures"

# önemli ligler
leagues = {
    "premier_league": 39,
    "la_liga": 140,
    "serie_a": 135,
    "bundesliga": 78,
    "super_lig": 203
}

season = 2023

os.makedirs("output", exist_ok=True)

all_matches = []

for league_name, league_id in leagues.items():

    print(f"{league_name} verileri indiriliyor...")

    params = {
        "league": league_id,
        "season": season
    }

    response = requests.get(url, headers=headers, params=params)
    data = response.json()

    for match in data["response"]:
        
        fixture = match["fixture"]
        league = match["league"]
        teams = match["teams"]
        goals = match["goals"]

        all_matches.append({
            "fixture_id": fixture["id"],
            "date": fixture["date"],
            "league": league["name"],
            "country": league["country"],
            "season": league["season"],
            "home_team": teams["home"]["name"],
            "away_team": teams["away"]["name"],
            "home_goals": goals["home"],
            "away_goals": goals["away"]
        })

    time.sleep(2)

df = pd.DataFrame(all_matches)

file_path = "output/top5_leagues_2023.csv"

df.to_csv(file_path, index=False, encoding="utf-8-sig")

print("Tüm ligler indirildi.")
print(file_path)
print(df.head())