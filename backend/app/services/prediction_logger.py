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

    def update_result(
        self,
        fixture_id: int,
        result: str
    ):

        logs = self._load()

        for item in logs:

            if item.get("fixture_id") == fixture_id:
                item["actual_result"] = result

        self._save(logs)

    def get_logs(self) -> List[Dict[str, Any]]:

        return self._load()