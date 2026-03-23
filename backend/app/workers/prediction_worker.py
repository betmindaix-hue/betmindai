import time

from app.services.queue_service import QueueService
from app.services.ai_prediction_engine import AIPredictionEngine


class PredictionWorker:

    def __init__(self):

        self.queue = QueueService()
        self.engine = AIPredictionEngine()


    def run(self):

        while True:

            job = self.queue.pop_job()

            if not job:

                time.sleep(1)
                continue

            features = job.get("features")
            odds = job.get("odds")

            result = self.engine.predict(features, odds)

            print("Prediction completed:", result)