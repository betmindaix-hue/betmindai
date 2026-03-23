import requests
import pandas as pd
import os

API_KEY = "476b5acc471a8fa265da0b284f506468"

url = "https://v3.football.api-sports.io/fixtures"

headers = {
    "x-apisports-key": API_KEY
}

params = {
    "league": 39,
    "season": 2023
}

response = requests.get(url, headers=headers, params=params)
data = response.json()

matches = []

for match in data["response"]:
    fixture = match["fixture"]
    league = match["league"]
    teams = match["teams"]
    goals = match["goals"]

    matches.append({
        "fixture_id": fixture["id"],
        "date": fixture["date"],
        "league_id": league["id"],
        "league_name": league["name"],
        "country": league["country"],
        "season": league["season"],
        "home_team": teams["home"]["name"],
        "away_team": teams["away"]["name"],
        "home_goals": goals["home"],
        "away_goals": goals["away"]
    })

df = pd.DataFrame(matches)

os.makedirs("output", exist_ok=True)
file_path = "output/matches_2023_premier_league.csv"

df.to_csv(file_path, index=False, encoding="utf-8-sig")

print("Veri başarıyla kaydedildi:")
print(file_path)
print()
print(df.head())