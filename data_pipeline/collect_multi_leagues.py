import httpx
import pandas as pd
import os
import asyncio

API_KEY = "476b5acc471a8fa265da0b284f506468"

headers = {
    "x-apisports-key": API_KEY
}

url = "https://v3.football.api-sports.io/fixtures"

leagues = {
    "premier_league": 39,
    "la_liga": 140,
    "serie_a": 135,
    "bundesliga": 78,
    "super_lig": 203
}

season = 2023

os.makedirs("output", exist_ok=True)

# Rate limiter: Semaphore to manage concurrent requests
# Using a semaphore of 1 here would mimic sequential,
# but we can increase it if the API allows it.
# The original code had a 2 second sleep after each request,
# which is very conservative (0.5 req/s).
semaphore = asyncio.Semaphore(1)

async def fetch_league_data(client, league_name, league_id, all_matches):
    async with semaphore:
        print(f"{league_name} verileri indiriliyor...")
        params = {
            "league": league_id,
            "season": season
        }
        
        try:
            response = await client.get(url, headers=headers, params=params)
            response.raise_for_status()
            data = response.json()

            for match in data.get("response", []):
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
        except Exception as e:
            print(f"Error fetching {league_name}: {e}")

        # Respect the rate limit (original code had 2s sleep)
        await asyncio.sleep(2)

async def main():
    all_matches = []
    async with httpx.AsyncClient() as client:
        tasks = [
            fetch_league_data(client, name, league_id, all_matches)
            for name, league_id in leagues.items()
        ]
        await asyncio.gather(*tasks)

    if all_matches:
        df = pd.DataFrame(all_matches)
        file_path = "output/top5_leagues_2023.csv"
        df.to_csv(file_path, index=False, encoding="utf-8-sig")
        print("Tüm ligler indirildi.")
        print(file_path)
        print(df.head())
    else:
        print("Veri toplanamadı.")

if __name__ == "__main__":
    asyncio.run(main())
