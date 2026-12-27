from app.core import settings
from redis.asyncio import Redis

redis_url = Redis.from_url(settings.redis_url, decode_responses=True)
