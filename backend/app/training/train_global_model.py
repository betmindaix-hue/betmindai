import asyncio

from app.data.global_league_dataset_builder import GlobalLeagueDatasetBuilder
from app.training.train_model import ModelTrainer


class GlobalModelTrainingPipeline:

    def __init__(self):

        self.builder = GlobalLeagueDatasetBuilder()

    async def train(self):

        leagues = [
            39,   # EPL
            140,  # La Liga
            78,   # Bundesliga
            135,  # Serie A
            61,   # Ligue 1
        ]

        seasons = [
            2021,
            2022,
            2023,
        ]

        dataset = await self.builder.build_dataset(
            leagues=leagues,
            seasons=seasons
        )

        model = ModelTrainer.train(dataset)

        ModelTrainer.save_model(model, "model.pkl")

        print("Global model training complete")


async def run_training():

    trainer = GlobalModelTrainingPipeline()

    await trainer.train()


if __name__ == "__main__":

    asyncio.run(run_training())