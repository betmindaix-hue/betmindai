import math
from typing import Dict, List
from app.core.logger import logger


class ExpectedGoalsModel:

    @staticmethod
    def shot_distance(x: float, y: float) -> float:

        goal_x = 100
        goal_y = 50

        dx = goal_x - x
        dy = goal_y - y

        return math.sqrt(dx * dx + dy * dy)

    @staticmethod
    def shot_angle(x: float, y: float) -> float:

        goal_width = 7.32

        left_post = (100, 50 - goal_width / 2)
        right_post = (100, 50 + goal_width / 2)

        a = math.dist((x, y), left_post)
        b = math.dist((x, y), right_post)
        c = goal_width

        try:
            # Clamping the input to acos to handle floating point precision issues
            # that might cause the value to be slightly outside [-1, 1].
            cos_value = (a * a + b * b - c * c) / (2 * a * b)
            angle = math.acos(max(-1.0, min(1.0, cos_value)))
        except (ZeroDivisionError, ValueError):
            angle = 0
        except Exception as e:
            logger.error(f"Unexpected error in shot_angle: {e}")
            angle = 0

        return angle

    @staticmethod
    def shot_xg(shot: Dict) -> float:

        x = shot.get("x", 80)
        y = shot.get("y", 50)

        distance = ExpectedGoalsModel.shot_distance(x, y)
        angle = ExpectedGoalsModel.shot_angle(x, y)

        shot_type = shot.get("type", "open_play")

        base = 0.05

        distance_factor = max(0.01, 1 / (distance / 10))

        angle_factor = max(0.01, angle)

        type_factor = {
            "open_play": 1.0,
            "header": 0.7,
            "penalty": 0.76,
            "free_kick": 0.08
        }.get(shot_type, 1.0)

        xg = base * distance_factor * angle_factor * type_factor

        return min(xg, 0.9)

    @staticmethod
    def match_xg(shots: List[Dict]) -> float:

        total = 0

        for shot in shots:
            total += ExpectedGoalsModel.shot_xg(shot)

        return round(total, 3)