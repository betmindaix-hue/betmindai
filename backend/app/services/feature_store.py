from typing import Dict, Any


class FeatureStore:

    team_cache: Dict[str, Dict[str, Any]] = {}


    @classmethod
    def get_team_features(cls, team_name: str):

        return cls.team_cache.get(team_name)


    @classmethod
    def set_team_features(cls, team_name: str, features: Dict[str, Any]):

        cls.team_cache[team_name] = features


    @classmethod
    def has_team(cls, team_name: str):

        return team_name in cls.team_cache