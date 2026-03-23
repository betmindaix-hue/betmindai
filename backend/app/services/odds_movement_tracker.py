from typing import Dict, List, Any

from app.services.sharp_money_detector import SharpMoneyDetector


class OddsMovementTracker:

    odds_history: Dict[int, List[Dict[str, Any]]] = {}

    @classmethod
    def add_snapshot(cls, fixture_id: int, odds: Dict[str, float]):

        if fixture_id not in cls.odds_history:
            cls.odds_history[fixture_id] = []

        cls.odds_history[fixture_id].append(odds)

    @classmethod
    def get_history(cls, fixture_id: int):

        return cls.odds_history.get(fixture_id, [])

    @classmethod
    def get_opening_odds(cls, fixture_id: int):

        history = cls.get_history(fixture_id)

        if not history:
            return {}

        return history[0]

    @classmethod
    def get_closing_odds(cls, fixture_id: int):

        history = cls.get_history(fixture_id)

        if not history:
            return {}

        return history[-1]

    @classmethod
    def get_movement(cls, fixture_id: int):

        opening = cls.get_opening_odds(fixture_id)
        closing = cls.get_closing_odds(fixture_id)

        movement = {}

        keys = set(opening.keys()) | set(closing.keys())

        for key in keys:

            open_odd = float(opening.get(key, 0))
            close_odd = float(closing.get(key, 0))

            if open_odd <= 0 or close_odd <= 0:
                movement[key] = 0
            else:
                movement[key] = round(close_odd - open_odd, 4)

        return movement

    @classmethod
    def detect_sharp_money(cls, fixture_id: int):

        movement = cls.get_movement(fixture_id)

        return SharpMoneyDetector.detect(movement)