import json
from app.core import settings
from redis.asyncio import Redis

class CacheRepository:
    def __init__(self, redis: Redis):
        self.redis = redis
        
    async def set(self, key, value, ttl: int = settings.ttl_seconds) -> None:
        await self.redis.set(key, json.dumps(value), ex=ttl)
        
    async def get(self, key) -> dict:
        value = await self.redis.get(key)
        if value is not None:
            return json.loads(value)
        
    async def delete(self, key) -> None:
        await self.redis.delete(key)    
        