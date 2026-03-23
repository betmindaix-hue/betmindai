import asyncio
from datetime import datetime

from app.training.historical_data_collector import HistoricalDataCollector
from app.training.dataset_builder import DatasetBuilder
from app.training.train_model import ModelTrainer


class RetrainingPipeline:

    def __init__(self):

        self.collector = HistoricalDataCollector()

    async def retrain_model(self):

        print("Starting model retraining")

        leagues = [39, 140, 78]  # EPL, LaLiga, Bundesliga
        seasons = [2022, 2023]

        all_matches = []

        for league in leagues:

            matches = await self.collector.collect_multiple_seasons(
                league_id=league,
                seasons=seasons
            )

            all_matches.extend(matches)

        dataset = DatasetBuilder.build_dataset(all_matches)

        model = ModelTrainer.train(dataset)

        ModelTrainer.save_model(model, "model.pkl")

        print("Model retraining complete")

    async def loop(self):

        while True:

            now = datetime.utcnow()

            if now.weekday() == 0 and now.hour == 3:  # Pazartesi 03:00

                await self.retrain_model()

                await asyncio.sleep(3600)

            await asyncio.sleep(600)