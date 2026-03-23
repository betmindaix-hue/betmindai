from typing import Dict, List, Any


class FeatureSpecService:
    """
    Training ve inference tarafında feature sırasını sabit tutar.
    Bu dosya AI kalite için kritik çünkü modelin beklediği kolon sırası
    bozulursa tahmin kalitesi görünmeden düşer.
    """

    FEATURE_ORDER: List[str] = [
        "home_elo",
        "away_elo",
        "form_diff",
        "home_xg",
        "away_xg",
        "home_attack_strength",
        "away_attack_strength",
        "home_defense_strength",
        "away_defense_strength",
        "odd_home_win",
        "odd_draw",
        "odd_away_win",
        "market_pressure_home",
        "market_pressure_draw",
        "market_pressure_away",
    ]

    DEFAULTS: Dict[str, float] = {
        "home_elo": 1500.0,
        "away_elo": 1500.0,
        "form_diff": 0.0,
        "home_xg": 1.2,
        "away_xg": 1.0,
        "home_attack_strength": 1.0,
        "away_attack_strength": 1.0,
        "home_defense_strength": 1.0,
        "away_defense_strength": 1.0,
        "odd_home_win": 2.20,
        "odd_draw": 3.20,
        "odd_away_win": 3.00,
        "market_pressure_home": 0.0,
        "market_pressure_draw": 0.0,
        "market_pressure_away": 0.0,
    }

    @staticmethod
    def normalize(features: Dict[str, Any]) -> Dict[str, float]:
        normalized: Dict[str, float] = {}

        for key in FeatureSpecService.FEATURE_ORDER:
            value = features.get(key, FeatureSpecService.DEFAULTS[key])
            normalized[key] = FeatureSpecService._to_float(
                value,
                FeatureSpecService.DEFAULTS[key],
            )

        return normalized

    @staticmethod
    def to_vector(features: Dict[str, Any]) -> List[float]:
        normalized = FeatureSpecService.normalize(features)
        return [normalized[key] for key in FeatureSpecService.FEATURE_ORDER]

    @staticmethod
    def missing_keys(features: Dict[str, Any]) -> List[str]:
        missing: List[str] = []

        for key in FeatureSpecService.FEATURE_ORDER:
            if key not in features:
                missing.append(key)

        return missing

    @staticmethod
    def _to_float(value: Any, default: float) -> float:
        try:
            return float(value)
        except Exception:
            return float(default)