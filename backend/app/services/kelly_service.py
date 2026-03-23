from typing import Any, Dict, Optional


class KellyService:
    """
    Kelly Criterion tabanlı stake öneri servisi.

    Amaç:
    - value bet bulunan marketlerde önerilen bahis oranını hesaplamak
    - agresif tam Kelly yerine güvenli fractional Kelly kullanmak
    - bankroll yönetimi için okunabilir bir çıktı üretmek
    """

    DEFAULT_FRACTION = 0.25
    MAX_STAKE_PCT = 0.08
    MIN_EDGE = 0.01

    @classmethod
    def calculate_from_value_bet(
        cls,
        bankroll: float,
        odd: float,
        model_probability: float,
        fraction: float = DEFAULT_FRACTION,
    ) -> Dict[str, Any]:
        bankroll = cls._to_float(bankroll, 0.0)
        odd = cls._to_float(odd, 0.0)
        model_probability = cls._to_float(model_probability, 0.0)
        fraction = cls._to_float(fraction, cls.DEFAULT_FRACTION)

        if bankroll <= 0:
            return cls._empty_result("Geçersiz bankroll")

        if odd <= 1.0:
            return cls._empty_result("Geçersiz oran")

        if model_probability <= 0 or model_probability >= 1:
            return cls._empty_result("Geçersiz model olasılığı")

        implied_probability = 1.0 / odd
        edge = model_probability - implied_probability

        if edge < cls.MIN_EDGE:
            return {
                "is_playable": False,
                "reason": "Edge çok düşük",
                "bankroll": round(bankroll, 2),
                "odd": round(odd, 3),
                "model_probability": round(model_probability, 4),
                "implied_probability": round(implied_probability, 4),
                "edge": round(edge, 4),
                "full_kelly_fraction": 0.0,
                "fractional_kelly_fraction": 0.0,
                "recommended_stake": 0.0,
                "recommended_stake_pct": 0.0,
            }

        b = odd - 1.0
        p = model_probability
        q = 1.0 - p

        full_kelly = ((b * p) - q) / b if b > 0 else 0.0
        full_kelly = max(0.0, full_kelly)

        fractional_kelly = full_kelly * max(0.0, fraction)
        fractional_kelly = min(fractional_kelly, cls.MAX_STAKE_PCT)

        recommended_stake = bankroll * fractional_kelly

        return {
            "is_playable": recommended_stake > 0,
            "reason": "OK" if recommended_stake > 0 else "Stake oluşmadı",
            "bankroll": round(bankroll, 2),
            "odd": round(odd, 3),
            "model_probability": round(model_probability, 4),
            "implied_probability": round(implied_probability, 4),
            "edge": round(edge, 4),
            "full_kelly_fraction": round(full_kelly, 4),
            "fractional_kelly_fraction": round(fractional_kelly, 4),
            "recommended_stake": round(recommended_stake, 2),
            "recommended_stake_pct": round(fractional_kelly * 100, 2),
        }

    @classmethod
    def calculate_from_prediction_item(
        cls,
        prediction_item: Dict[str, Any],
        bankroll: float,
        fraction: float = DEFAULT_FRACTION,
    ) -> Dict[str, Any]:
        value_bets = prediction_item.get("value_bets") or []

        if not value_bets:
            return cls._empty_result("Value bet bulunamadı")

        top_value_bet = value_bets[0] if isinstance(value_bets[0], dict) else {}

        odd = cls._to_float(top_value_bet.get("odd"), 0.0)
        model_probability = cls._to_float(
            top_value_bet.get("model_probability"),
            0.0,
        )

        result = cls.calculate_from_value_bet(
            bankroll=bankroll,
            odd=odd,
            model_probability=model_probability,
            fraction=fraction,
        )

        result["market"] = top_value_bet.get("market")
        result["market_text"] = top_value_bet.get("market_text")
        result["home_team"] = prediction_item.get("home_team")
        result["away_team"] = prediction_item.get("away_team")
        result["prediction_text"] = prediction_item.get("prediction_text")
        result["confidence_score"] = prediction_item.get("confidence_score")
        result["risk_level"] = prediction_item.get("risk_level")

        return result

    @classmethod
    def build_bankroll_plan(
        cls,
        prediction_items: list[Dict[str, Any]],
        bankroll: float,
        fraction: float = DEFAULT_FRACTION,
        max_bets: int = 5,
    ) -> Dict[str, Any]:
        bankroll = cls._to_float(bankroll, 0.0)

        results = []
        for item in prediction_items:
            if not isinstance(item, dict):
                continue

            kelly_result = cls.calculate_from_prediction_item(
                prediction_item=item,
                bankroll=bankroll,
                fraction=fraction,
            )

            if kelly_result.get("is_playable") is True:
                results.append(kelly_result)

        results.sort(
            key=lambda x: (
                cls._to_float(x.get("edge"), 0.0),
                cls._to_float(x.get("recommended_stake"), 0.0),
            ),
            reverse=True,
        )

        results = results[:max_bets]

        total_stake = sum(cls._to_float(x.get("recommended_stake"), 0.0) for x in results)
        total_stake_pct = (total_stake / bankroll * 100) if bankroll > 0 else 0.0

        return {
            "bankroll": round(bankroll, 2),
            "fraction": round(fraction, 2),
            "bet_count": len(results),
            "total_stake": round(total_stake, 2),
            "total_stake_pct": round(total_stake_pct, 2),
            "bets": results,
        }

    @staticmethod
    def _empty_result(reason: str) -> Dict[str, Any]:
        return {
            "is_playable": False,
            "reason": reason,
            "bankroll": 0.0,
            "odd": 0.0,
            "model_probability": 0.0,
            "implied_probability": 0.0,
            "edge": 0.0,
            "full_kelly_fraction": 0.0,
            "fractional_kelly_fraction": 0.0,
            "recommended_stake": 0.0,
            "recommended_stake_pct": 0.0,
        }

    @staticmethod
    def _to_float(value: Optional[Any], default: float = 0.0) -> float:
        if value is None:
            return default
        if isinstance(value, (int, float)):
            return float(value)
        try:
            return float(str(value))
        except Exception:
            return default