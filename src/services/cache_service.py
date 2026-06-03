from flask_caching import Cache
from datetime import timedelta

cache = Cache()

class CacheService:
    """Redis caching service"""
    
    @staticmethod
    def init_app(app):
        """Initialize cache with app config"""
        cache_config = {
            'CACHE_TYPE': 'redis',
            'CACHE_REDIS_HOST': app.config['REDIS_HOST'],
            'CACHE_REDIS_PORT': app.config['REDIS_PORT'],
            'CACHE_REDIS_DB': app.config['REDIS_DB'],
            'CACHE_DEFAULT_TIMEOUT': 300  # 5 minutes default
        }
        cache.init_app(app, config=cache_config)
        return cache

    @staticmethod
    def set_key(key: str, value: any, timeout: int = None):
        """Set a key in Redis"""
        return cache.set(key, value, timeout=timeout)

    @staticmethod
    def get_key(key: str):
        """Get a key from Redis"""
        return cache.get(key)

    @staticmethod
    def delete_key(key: str):
        """Delete a key from Redis"""
        return cache.delete(key)