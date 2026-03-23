from typing import Dict, Any


class SharpMoneyDetector:

    @staticmethod
    def detect(odds_movement: Dict[str, float]) -> Dict[str, Any]:

        if not odds_movement:
            return {
                "sharp_side": None,
                "signal_strength": 0
            }

        sharp_side = min(odds_movement, key=odds_movement.get)

        movement_value = odds_movement.get(sharp_side, 0)

        strength = abs(movement_value)

        if strength > 0.30:
            level = "strong"
        elif strength > 0.15:
            level = "medium"
        else:
            level = "weak"

        return {
            "sharp_side": sharp_side,
            "movement": movement_value,
            "signal_strength": level
        }