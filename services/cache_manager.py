import json
from typing import Any, Optional

try:
    import redis
    REDIS_AVAILABLE = True
except ImportError:
    REDIS_AVAILABLE = False

from config import settings
from utils.logger import get_logger

logger = get_logger(__name__)


class CacheManager:
    def __init__(self):
        self.redis_client = None
        self.cache = {}
        
        if REDIS_AVAILABLE and settings.redis_url:
            try:
                self.redis_client = redis.from_url(
                    settings.redis_url,
                    decode_responses=True,
                    socket_connect_timeout=5,
                )
                self.redis_client.ping()
                logger.info("Redis cache connected successfully")
            except Exception as e:
                logger.warning(f"Redis connection failed, using in-memory cache: {str(e)}")
                self.redis_client = None
        else:
            logger.info("Using in-memory cache (Redis not configured)")
    
    def get(self, key: str) -> Optional[Any]:
        try:
            if self.redis_client:
                value = self.redis_client.get(key)
                if value:
                    return json.loads(value)
            else:
                return self.cache.get(key)
        except Exception as e:
            logger.error(f"Cache get error: {str(e)}")
        return None
    
    def set(self, key: str, value: Any, expire: int = 3600) -> bool:
        try:
            if self.redis_client:
                self.redis_client.setex(key, expire, json.dumps(value))
            else:
                self.cache[key] = value
            return True
        except Exception as e:
            logger.error(f"Cache set error: {str(e)}")
            return False
    
    def delete(self, key: str) -> bool:
        try:
            if self.redis_client:
                self.redis_client.delete(key)
            else:
                self.cache.pop(key, None)
            return True
        except Exception as e:
            logger.error(f"Cache delete error: {str(e)}")
            return False
    
    def exists(self, key: str) -> bool:
        try:
            if self.redis_client:
                return bool(self.redis_client.exists(key))
            else:
                return key in self.cache
        except Exception as e:
            logger.error(f"Cache exists error: {str(e)}")
            return False
    
    def clear(self) -> bool:
        try:
            if self.redis_client:
                self.redis_client.flushdb()
            else:
                self.cache.clear()
            logger.info("Cache cleared successfully")
            return True
        except Exception as e:
            logger.error(f"Cache clear error: {str(e)}")
            return False


cache_manager = CacheManager()
