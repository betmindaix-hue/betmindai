import json
import redis
from typing import Any, Dict, Optional

from app.config import settings


class QueueService:

    def __init__(self):

        self.redis = redis.Redis(
            host=settings.REDIS_HOST,
            port=settings.REDIS_PORT,
            db=0,
            decode_responses=True
        )

        self.queue_name = "prediction_queue"
        self.processing_queue = "prediction_processing"

    def push_job(self, payload: Dict[str, Any]) -> None:

        self.redis.rpush(
            self.queue_name,
            json.dumps(payload)
        )

    def pop_job(self, timeout: int = 5) -> Optional[Dict[str, Any]]:

        job = self.redis.blpop(
            self.queue_name,
            timeout=timeout
        )

        if not job:
            return None

        _, data = job

        try:
            return json.loads(data)
        except Exception:
            return None

    def queue_size(self) -> int:

        return self.redis.llen(self.queue_name)