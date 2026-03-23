from typing import Dict, Any


class TeamStyleModel:

    @staticmethod
    def calculate_style(stats: Dict[str, Any]) -> Dict[str, float]:

        possession = float(stats.get("possession", 50))
        passes = float(stats.get("passes", 400))
        shots = float(stats.get("shots", 10))
        tackles = float(stats.get("tackles", 15))
        interceptions = float(stats.get("interceptions", 10))
        counter_attacks = float(stats.get("counter_attacks", 3))

        possession_style = min(possession / 100, 1)

        build_up_style = min(passes / 800, 1)

        attacking_style = min(shots / 20, 1)

        defensive_style = min((tackles + interceptions) / 40, 1)

        counter_style = min(counter_attacks / 10, 1)

        return {
            "possession_style": round(possession_style, 4),
            "build_up_style": round(build_up_style, 4),
            "attacking_style": round(attacking_style, 4),
            "defensive_style": round(defensive_style, 4),
            "counter_attack_style": round(counter_style, 4),
        }