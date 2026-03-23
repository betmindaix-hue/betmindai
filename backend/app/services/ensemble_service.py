from typing import Dict


class EnsembleService:

    DEFAULT_WEIGHTS = {
        "model": 0.5,
        "poisson": 0.3,
        "graph": 0.2,
    }

    @staticmethod
    def combine(
        model_probs: Dict,
        poisson_probs: Dict,
        graph_probs: Dict = None,
    ):
        weights = dict(EnsembleService.DEFAULT_WEIGHTS)

        result = {}

        for k in ["home_win", "draw", "away_win"]:
            result[k] = (
                model_probs.get(k, 0) * weights["model"] +
                poisson_probs.get(k, 0) * weights["poisson"] +
                (graph_probs.get(k, 0) * weights["graph"] if graph_probs else 0)
            )

        return EnsembleService.normalize(result)

    @staticmethod
    def normalize(probs: Dict[str, float]):
        total = sum(probs.values())

        if total <= 0:
            return {
                "home_win": 0.3333,
                "draw": 0.3333,
                "away_win": 0.3333,
            }

        return {
            k: round(v / total, 6)
            for k, v in probs.items()
        }

    @staticmethod
    def confidence_score(probs: Dict[str, float]):
        return int(max(probs.values()) * 100)

    @staticmethod
    def top_outcome(probs: Dict[str, float]):
        return max(probs, key=probs.get)