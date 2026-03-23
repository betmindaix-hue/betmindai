from typing import List, Dict, Any
import json
import os


class HistoricalMatchDatabase:

    def __init__(self, storage_path: str = "data/historical_matches.json"):

        self.storage_path = storage_path

        if not os.path.exists("data"):
            os.makedirs("data")

        if not os.path.exists(self.storage_path):
            with open(self.storage_path, "w") as f:
                json.dump([], f)

    def load_matches(self) -> List[Dict[str, Any]]:

        with open(self.storage_path, "r") as f:
            return json.load(f)

    def save_matches(self, matches: List[Dict[str, Any]]):

        with open(self.storage_path, "w") as f:
            json.dump(matches, f)

    def add_matches(self, new_matches: List[Dict[str, Any]]):

        existing = self.load_matches()

        existing_ids = {m.get("fixture_id") for m in existing}

        for match in new_matches:

            if match.get("fixture_id") not in existing_ids:
                existing.append(match)

        self.save_matches(existing)

    def total_matches(self) -> int:

        matches = self.load_matches()

        return len(matches)

    def get_matches_by_league(self, league_id: int) -> List[Dict[str, Any]]:

        matches = self.load_matches()

        return [
            m for m in matches
            if m.get("league_id") == league_id
        ]

    def export_dataset(self) -> List[Dict[str, Any]]:

        return self.load_matches()