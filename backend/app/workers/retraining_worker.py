import asyncio
from datetime import datetime

from app.services.retraining_service import RetrainingService


class RetrainingWorker:

    async def loop(self):
        while True:
            now = datetime.utcnow()

            try:
                # 🔥 HER GÜN 03:00 UTC
                if now.hour == 3:
                    RetrainingService.run()

            except Exception as e:
                print("Retraining error:", e)

            await asyncio.sleep(3600)