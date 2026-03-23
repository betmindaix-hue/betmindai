import time
from typing import Any, Dict
from threading import Lock


class CacheService:

    cache: Dict[str, Dict] = {}

    DEFAULT_TTL = 300
    MAX_ITEMS = 1000

    _lock = Lock()

    @classmethod
    def get(cls, key: str):

        with cls._lock:

            item = cls.cache.get(key)

            if not item:
                return None

            if item["expires"] < time.time():
                del cls.cache[key]
                return None

            return item["value"]

    @classmethod
    def set(cls, key: str, value: Any, ttl: int = DEFAULT_TTL):

        with cls._lock:

            if len(cls.cache) > cls.MAX_ITEMS:
                cls._cleanup()

            cls.cache[key] = {
                "value": value,
                "expires": time.time() + ttl
            }

    @classmethod
    def _cleanup(cls):

        now = time.time()

        expired = [
            k for k, v in cls.cache.items()
            if v["expires"] < now
        ]

        for k in expired:
            cls.cache.pop(k, None)

        if len(cls.cache) > cls.MAX_ITEMS:
            cls.cache.clear()