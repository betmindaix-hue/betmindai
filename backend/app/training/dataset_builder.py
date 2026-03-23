from typing import List, Dict, Any

from app.services.feature_builder import FeatureBuilder


class DatasetBuilder:

    @staticmethod
    def build_dataset(matches: List[Dict[str, Any]]) -> List[Dict[str, Any]]:

        dataset = []

        team_state = {}

        for match in matches:

            fixture = match.get("fixture", {})
            league = match.get("league", {})
            teams = match.get("teams", {})
            goals = match.get("goals", {})

            fixture_id = fixture.get("id")

            home_team = teams.get("home", {}).get("name")
            away_team = teams.get("away", {}).get("name")

            home_goals = goals.get("home")
            away_goals = goals.get("away")

            if not home_team or not away_team:
                continue

            if home_goals is None or away_goals is None:
                continue

            if home_team not in team_state:
                team_state[home_team] = {
                    "goals_for": 0,
                    "goals_against": 0,
                    "matches_played": 0,
                    "form_points": 0,
                    "elo": 1500,
                }

            if away_team not in team_state:
                team_state[away_team] = {
                    "goals_for": 0,
                    "goals_against": 0,
                    "matches_played": 0,
                    "form_points": 0,
                    "elo": 1500,
                }

            home_stats = {
                "goals_for": team_state[home_team]["goals_for"],
                "goals_against": team_state[home_team]["goals_against"],
                "matches_played": max(team_state[home_team]["matches_played"], 1),
                "possession": 50,
                "passes": 400,
                "shots": 10,
                "tackles": 15,
                "interceptions": 10,
                "counter_attacks": 3,
            }

            away_stats = {
                "goals_for": team_state[away_team]["goals_for"],
                "goals_against": team_state[away_team]["goals_against"],
                "matches_played": max(team_state[away_team]["matches_played"], 1),
                "possession": 50,
                "passes": 400,
                "shots": 10,
                "tackles": 15,
                "interceptions": 10,
                "counter_attacks": 3,
            }

            home_points = team_state[home_team]["form_points"]
            away_points = team_state[away_team]["form_points"]

            form_diff = home_points - away_points

            match_data = {
                "fixture_id": fixture_id,
                "league_id": league.get("id"),
                "home_team": home_team,
                "away_team": away_team,
                "home_stats": home_stats,
                "away_stats": away_stats,
                "home_lineup": [],
                "away_lineup": [],
                "home_shots": [],
                "away_shots": [],
                "home_elo": team_state[home_team]["elo"],
                "away_elo": team_state[away_team]["elo"],
                "form_diff": form_diff,
            }

            features = FeatureBuilder.build_features(match_data)

            label = 0
            if home_goals > away_goals:
                label = 1
            elif away_goals > home_goals:
                label = 2

            dataset.append(
                {
                    "fixture_id": fixture_id,
                    "league_id": league.get("id"),
                    "home_team": home_team,
                    "away_team": away_team,
                    "features": features,
                    "label": label,
                }
            )

            team_state[home_team]["goals_for"] += home_goals
            team_state[home_team]["goals_against"] += away_goals
            team_state[home_team]["matches_played"] += 1

            team_state[away_team]["goals_for"] += away_goals
            team_state[away_team]["goals_against"] += home_goals
            team_state[away_team]["matches_played"] += 1

            if home_goals > away_goals:
                team_state[home_team]["form_points"] += 3
            elif away_goals > home_goals:
                team_state[away_team]["form_points"] += 3
            else:
                team_state[home_team]["form_points"] += 1
                team_state[away_team]["form_points"] += 1

        return dataset