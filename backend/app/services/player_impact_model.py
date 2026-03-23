from typing import Dict, List


class PlayerImpactModel:

    @staticmethod
    def calculate_attack_impact(players: List[Dict]) -> float:

        attack_score = 0

        for p in players:

            goals = p.get("goals", 0)
            assists = p.get("assists", 0)
            rating = p.get("rating", 6.5)

            attack_score += goals * 0.6
            attack_score += assists * 0.4
            attack_score += rating * 0.2

        if not players:
            return 1.0

        return 1 + (attack_score / (len(players) * 10))


    @staticmethod
    def calculate_defense_impact(players: List[Dict]) -> float:

        defense_score = 0

        for p in players:

            tackles = p.get("tackles", 0)
            interceptions = p.get("interceptions", 0)
            rating = p.get("rating", 6.5)

            defense_score += tackles * 0.5
            defense_score += interceptions * 0.5
            defense_score += rating * 0.2

        if not players:
            return 1.0

        return 1 + (defense_score / (len(players) * 10))


    @staticmethod
    def adjust_team_strength(
        attack_strength: float,
        defense_strength: float,
        lineup: List[Dict]
    ) -> Dict:

        attack_impact = PlayerImpactModel.calculate_attack_impact(lineup)
        defense_impact = PlayerImpactModel.calculate_defense_impact(lineup)

        return {
            "attack": attack_strength * attack_impact,
            "defense": defense_strength * defense_impact
        }