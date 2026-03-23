from typing import Dict, Any


class TeamStrengthService:

    @staticmethod
    def calculate_strength(team_stats: Dict[str, Any]) -> Dict[str, float]:

        goals_for = team_stats.get("goals_for", 1.2)
        goals_against = team_stats.get("goals_against", 1.2)

        matches = team_stats.get("matches_played", 10)

        attack_strength = goals_for / matches
        defense_strength = goals_against / matches

        return {
            "attack": round(attack_strength, 3),
            "defense": round(defense_strength, 3),
        }