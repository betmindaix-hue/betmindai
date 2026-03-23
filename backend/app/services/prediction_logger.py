import json
import os
from typing import Dict, Any, List
from datetime import datetime


class PredictionLogger:

    def __init__(self, path: str = "data/prediction_logs.json"):

        self.path = path

        if not os.path.exists("data"):
            os.makedirs("data")

        if not os.path.exists(self.path):
            with open(self.path, "w") as f:
                json.dump([], f)

    def _load(self) -> List[Dict[str, Any]]:

        with open(self.path, "r") as f:
            return json.load(f)

    def _save(self, logs: List[Dict[str, Any]]):

        with open(self.path, "w") as f:
            json.dump(logs, f, indent=2)

    def log_prediction(
        self,
        fixture_id: int,
        prediction: Dict[str, Any],
        odds: Dict[str, float]
    ):

        logs = self._load()

        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "fixture_id": fixture_id,
            "prediction_text": prediction.get("prediction_text"),
            "confidence_score": prediction.get("confidence_score"),
            "risk_level": prediction.get("risk_level"),
            "probabilities": prediction.get("probabilities"),
            "value_bets": prediction.get("value_bets"),
            "odds": odds,
            "actual_result": None
        }

        logs.append(entry)

        self._save(logs)

    def update_results(
        self,
        results: Dict[int, str]
    ):
        """
        Optimized method for updating multiple results at once.
        Reads the log file, applies all updates, and saves it once.
        """

        logs = self._load()

        for item in logs:
            fixture_id = item.get("fixture_id")
            if fixture_id in results:
                item["actual_result"] = results[fixture_id]

        self._save(logs)

    def update_result(
        self,
        fixture_id: int,
        result: str
    ):
        """
        Updates a single result.
        Note: For performance, prefer `update_results` when updating multiple fixtures.
        """

        self.update_results({fixture_id: result})

    def get_logs(self) -> List[Dict[str, Any]]:

        return self._load()
