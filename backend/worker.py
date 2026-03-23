import asyncio
import signal
import sys

from app.services.queue_service import QueueService
from app.services.prediction_service import PredictionService
from app.workers.daily_prediction_worker import DailyPredictionWorker


class WorkerApp:

    def __init__(self):

        self.queue = QueueService()
        self.prediction_service = PredictionService()
        self.daily_worker = DailyPredictionWorker()

        self.running = True

    async def queue_worker(self):

        print("Queue worker started")

        while self.running:

            job = self.queue.pop_job(timeout=5)

            if not job:
                await asyncio.sleep(1)
                continue

            try:

                job_id = job.get("job_id")

                match_data = job.get("match_data", {})
                odds = job.get("odds", {})

                result = self.prediction_service.generate_prediction(match_data)

                print(f"Job {job_id} completed:", result)

            except Exception as e:

                print("Queue worker error:", e)

    async def daily_worker_loop(self):

        print("Daily worker started")

        await self.daily_worker.loop()

    async def run(self):

        await asyncio.gather(
            self.queue_worker(),
            self.daily_worker_loop(),
        )

    def shutdown(self):

        print("Worker shutting down")

        self.running = False


def main():

    app = WorkerApp()

    loop = asyncio.get_event_loop()

    def handle_signal(sig, frame):

        app.shutdown()
        sys.exit(0)

    signal.signal(signal.SIGINT, handle_signal)
    signal.signal(signal.SIGTERM, handle_signal)

    loop.run_until_complete(app.run())


if __name__ == "__main__":

    main()