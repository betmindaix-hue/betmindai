class CouponBuilder:
    def __init__(
        self,
        min_confidence=58,
        max_matches=4,
        max_high_risk=1,
    ):
        self.min_confidence = min_confidence
        self.max_matches = max_matches
        self.max_high_risk = max_high_risk

    def build_coupon(self, predictions):
        if not predictions:
            return {
                "coupon_name": "AI Kupon",
                "coupon_type": "smart_confidence",
                "matches": [],
                "average_confidence": 0,
                "total_odds": 0,
                "match_count": 0,
            }

        normalized_predictions = [
            self._normalize_prediction_item(item)
            for item in predictions
            if isinstance(item, dict)
        ]

        filtered_predictions = [
            item
            for item in normalized_predictions
            if item.get("confidence_score", 0) >= self.min_confidence
        ]

        if not filtered_predictions:
            filtered_predictions = sorted(
                normalized_predictions,
                key=self._sort_key,
                reverse=True,
            )

        else:
            filtered_predictions = sorted(
                filtered_predictions,
                key=self._sort_key,
                reverse=True,
            )

        selected = []
        high_risk_count = 0
        used_match_keys = set()

        for item in filtered_predictions:
            if len(selected) >= self.max_matches:
                break

            match_key = self._match_key(item)
            if match_key in used_match_keys:
                continue

            risk_level = str(item.get("risk_level", "medium")).lower()
            if risk_level == "high" and high_risk_count >= self.max_high_risk:
                continue

            selected.append(item)
            used_match_keys.add(match_key)

            if risk_level == "high":
                high_risk_count += 1

        if not selected:
            return {
                "coupon_name": "AI Kupon",
                "coupon_type": "smart_confidence",
                "matches": [],
                "average_confidence": 0,
                "total_odds": 0,
                "match_count": 0,
            }

        total_confidence = sum(
            item.get("confidence_score", 0) for item in selected
        )
        average_confidence = round(total_confidence / len(selected), 2)

        total_odds = 1.0
        for item in selected:
            odd_value = self._extract_odd(item)
            total_odds *= odd_value

        return {
            "coupon_name": "AI Kupon",
            "coupon_type": "smart_confidence",
            "matches": selected,
            "average_confidence": average_confidence,
            "total_odds": round(total_odds, 2),
            "match_count": len(selected),
        }

    def _normalize_prediction_item(self, item):
        normalized = dict(item)

        normalized["confidence_score"] = self._to_float(
            normalized.get("confidence_score"),
            0,
        )

        risk_level = str(normalized.get("risk_level", "medium")).lower()
        if risk_level not in {"low", "medium", "high"}:
            risk_level = "medium"
        normalized["risk_level"] = risk_level

        if "prediction_text" not in normalized or not normalized["prediction_text"]:
            normalized["prediction_text"] = normalized.get("prediction", "-")

        if "value_bets" not in normalized or normalized["value_bets"] is None:
            normalized["value_bets"] = []

        return normalized

    def _sort_key(self, item):
        confidence = self._to_float(item.get("confidence_score"), 0)
        value_bets = item.get("value_bets") or []
        best_edge = self._best_edge(value_bets)
        risk_rank = self._risk_rank(item.get("risk_level", "medium"))
        odd_score = self._extract_odd(item)

        return (
            confidence,
            best_edge,
            risk_rank,
            odd_score,
        )

    def _best_edge(self, value_bets):
        if not value_bets:
            return 0.0

        best = 0.0
        for vb in value_bets:
            if not isinstance(vb, dict):
                continue
            edge = self._to_float(vb.get("edge"), 0.0)
            if edge > best:
                best = edge
        return best

    def _risk_rank(self, risk_level):
        mapping = {
            "low": 3,
            "medium": 2,
            "high": 1,
        }
        return mapping.get(str(risk_level).lower(), 2)

    def _match_key(self, item):
        home_team = str(item.get("home_team", "")).strip().lower()
        away_team = str(item.get("away_team", "")).strip().lower()
        prediction = str(item.get("prediction_text", item.get("prediction", ""))).strip().lower()
        return f"{home_team}|{away_team}|{prediction}"

    def _extract_odd(self, item):
        odds = item.get("odds")

        if isinstance(odds, (int, float)):
            return max(float(odds), 1.0)

        if isinstance(odds, dict):
            for key in ["main", "odd", "value", "home_win"]:
                if key in odds:
                    value = self._to_float(odds.get(key), 1.0)
                    return max(value, 1.0)

        value_bets = item.get("value_bets") or []
        if value_bets:
            first = value_bets[0]
            if isinstance(first, dict):
                return max(self._to_float(first.get("odd"), 1.0), 1.0)

        return 1.0

    def _to_float(self, value, default=0.0):
        if value is None:
            return default
        try:
            return float(value)
        except Exception:
            return default