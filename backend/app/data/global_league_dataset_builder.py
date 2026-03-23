from typing import List, Dict, Any

from app.training.historical_data_collector import HistoricalDataCollector
from app.training.dataset_builder import DatasetBuilder


class GlobalLeagueDatasetBuilder:

    def __init__(self):

        self.collector = HistoricalDataCollector()

    async def build_dataset(
        self,
        leagues: List[int],
        seasons: List[int]
    ) -> List[Dict[str, Any]]:

        all_matches = []

        for league in leagues:

            matches = await self.collector.collect_multiple_seasons(
                league_id=league,
                seasons=seasons
            )

            all_matches.extend(matches)

        dataset = DatasetBuilder.build_dataset(all_matches)

        return dataset