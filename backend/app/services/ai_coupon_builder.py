from typing import Any, Dict, List


class AICouponBuilder:
    """
    Gelişmiş AI kupon üretici.

    Hedef:
    - Tahminleri confidence, edge ve risk'e göre puanlamak
    - Safe / balanced / aggressive kuponlar üretmek
    - Aynı maçı tekrar eklememek
    - Toplam oranı hesaplamak
    """

    def __init__(self) -> None:
        self.safe_min_confidence = 60
        self.balanced_min_confidence = 55
        self.aggressive_min_confidence = 48

    def build_safe_coupon(
        self,
        predictions: List[Dict[str, Any]],
        max_matches: int = 3,
    ) -> Dict[str, Any]:
        filtered = [
            self._normalize_item(item)
            for item in predictions
            if isinstance(item, dict)
            and self._confidence(item) >= self.safe_min_confidence
            and self._risk_rank(item.get("risk_level")) >= 2
        ]

        ranked = sorted(
            filtered,
            key=lambda x: (
                self._confidence(x),
                self._edge_score(x),
                self._risk_rank(x.get("risk_level")),
            ),
            reverse=True,
        )

        selected = self._select_unique_matches(ranked, max_matches=max_matches)

        return self._build_coupon_response(
            coupon_type="safe_ai",
            coupon_name="AI Safe Kupon",
            matches=selected,
        )

    def build_balanced_coupon(
        self,
        predictions: List[Dict[str, Any]],
        max_matches: int = 4,
    ) -> Dict[str, Any]:
        filtered = [
            self._normalize_item(item)
            for item in predictions
            if isinstance(item, dict)
            and self._confidence(item) >= self.balanced_min_confidence
        ]

        ranked = sorted(
            filtered,
            key=lambda x: (
                self._hybrid_score(x),
                self._confidence(x),
                self._edge_score(x),
            ),
            reverse=True,
        )

        selected = self._select_unique_matches(ranked, max_matches=max_matches)

        return self._build_coupon_response(
            coupon_type="balanced_ai",
            coupon_name="AI Balanced Kupon",
            matches=selected,
        )

    def build_aggressive_coupon(
        self,
        predictions: List[Dict[str, Any]],
        max_matches: int = 5,
    ) -> Dict[str, Any]:
        filtered = [
            self._normalize_item(item)
            for item in predictions
            if isinstance(item, dict)
            and self._confidence(item) >= self.aggressive_min_confidence
        ]

        ranked = sorted(
            filtered,
            key=lambda x: (
                self._edge_score(x),
                self._odd_score(x),
                self._confidence(x),
            ),
            reverse=True,
        )

        selected = self._select_unique_matches(ranked, max_matches=max_matches)

        return self._build_coupon_response(
            coupon_type="aggressive_ai",
            coupon_name="AI Aggressive Kupon",
            matches=selected,
        )

    def build_value_coupon(
        self,
        predictions: List[Dict[str, Any]],
        max_matches: int = 4,
    ) -> Dict[str, Any]:
        normalized = [
            self._normalize_item(item)
            for item in predictions
            if isinstance(item, dict)
        ]

        value_only = [
            item for item in normalized
            if self._edge_score(item) > 0
        ]

        ranked = sorted(
            value_only,
            key=lambda x: (
                self._edge_score(x),
                self._confidence(x),
                self._risk_rank(x.get("risk_level")),
            ),
            reverse=True,
        )

        selected = self._select_unique_matches(ranked, max_matches=max_matches)

        return self._build_coupon_response(
            coupon_type="value_ai",
            coupon_name="AI Value Kupon",
            matches=selected,
        )

    def build_all(
        self,
        predictions: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        return {
            "coupons": [
                self.build_safe_coupon(predictions),
                self.build_balanced_coupon(predictions),
                self.build_value_coupon(predictions),
                self.build_aggressive_coupon(predictions),
            ]
        }

    def _build_coupon_response(
        self,
        coupon_type: str,
        coupon_name: str,
        matches: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        total_odds = 1.0
        valid_odd_found = False

        for item in matches:
            odd = self._extract_best_odd(item)
            if odd > 1.0:
                total_odds *= odd
                valid_odd_found = True

        average_confidence = 0.0
        if matches:
            average_confidence = sum(
                self._confidence(item) for item in matches
            ) / len(matches)

        return {
            "coupon_type": coupon_type,
            "coupon_name": coupon_name,
            "match_count": len(matches),
            "average_confidence": round(average_confidence, 2),
            "total_odds": round(total_odds, 2) if valid_odd_found else 0.0,
            "matches": matches,
        }

    def _select_unique_matches(
        self,
        predictions: List[Dict[str, Any]],
        max_matches: int,
    ) -> List[Dict[str, Any]]:
        selected: List[Dict[str, Any]] = []
        used_keys = set()

        for item in predictions:
            if len(selected) >= max_matches:
                break

            key = self._match_key(item)
            if key in used_keys:
                continue

            selected.append(item)
            used_keys.add(key)

        return selected

    def _match_key(self, item: Dict[str, Any]) -> str:
        home = str(item.get("home_team", "")).strip().lower()
        away = str(item.get("away_team", "")).strip().lower()
        return f"{home}|{away}"

    def _normalize_item(self, item: Dict[str, Any]) -> Dict[str, Any]:
        normalized = dict(item)

        if "prediction_text" not in normalized or not normalized["prediction_text"]:
            normalized["prediction_text"] = normalized.get("prediction", "-")

        if "value_bets" not in normalized or normalized["value_bets"] is None:
            normalized["value_bets"] = []

        if "risk_level" not in normalized or not normalized["risk_level"]:
            normalized["risk_level"] = "medium"

        return normalized

    def _hybrid_score(self, item: Dict[str, Any]) -> float:
        confidence = self._confidence(item)
        edge = self._edge_score(item) * 100
        risk = self._risk_rank(item.get("risk_level")) * 4
        odd = min(self._odd_score(item), 4.0) * 2
        return confidence + edge + risk + odd

    def _confidence(self, item: Dict[str, Any]) -> float:
        value = item.get("confidence_score", 0)
        try:
            return float(value)
        except Exception:
            return 0.0

    def _risk_rank(self, risk_level: Any) -> int:
        risk = str(risk_level or "medium").lower()
        mapping = {
            "low": 3,
            "medium": 2,
            "high": 1,
        }
        return mapping.get(risk, 2)

    def _edge_score(self, item: Dict[str, Any]) -> float:
        value_bets = item.get("value_bets") or []

        best_edge = 0.0
        for vb in value_bets:
            if not isinstance(vb, dict):
                continue
            try:
                edge = float(vb.get("edge", 0.0))
            except Exception:
                edge = 0.0
            if edge > best_edge:
                best_edge = edge

        # legacy support
        if best_edge <= 0:
            try:
                legacy_edge = float(item.get("value", 0.0))
                if legacy_edge > best_edge:
                    best_edge = legacy_edge
            except Exception:
                pass

        return best_edge

    def _odd_score(self, item: Dict[str, Any]) -> float:
        return self._extract_best_odd(item)

    def _extract_best_odd(self, item: Dict[str, Any]) -> float:
        odds = item.get("odds")

        if isinstance(odds, (int, float)):
            return max(float(odds), 1.0)

        if isinstance(odds, dict):
            for key in ["main", "odd", "value", "home_win"]:
                try:
                    val = odds.get(key)
                    if val is not None:
                        return max(float(val), 1.0)
                except Exception:
                    continue

        value_bets = item.get("value_bets") or []
        if value_bets:
            first = value_bets[0]
            if isinstance(first, dict):
                try:
                    return max(float(first.get("odd", 1.0)), 1.0)
                except Exception:
                    pass

        return 1.0