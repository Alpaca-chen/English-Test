"""
内存缓存系统
提供Redis和本地缓存支持
"""

import json
import asyncio
from typing import Optional, Any, Dict, Union, List
from datetime import datetime, timedelta
import logging
import hashlib
from functools import wraps

logger = logging.getLogger(__name__)

try:
    import redis
    import redis.asyncio as redis_async
    REDIS_AVAILABLE = True
except ImportError:
    REDIS_AVAILABLE = False
    logger.warning("Redis不可用，将使用内存缓存")


class MemoryCache:
    """内存缓存实现"""
    
    def __init__(self):
        self._cache: Dict[str, Dict[str, Any]] = {}
        self._lock = asyncio.Lock()
    
    async def get(self, key: str) -> Optional[Any]:
        """获取缓存值"""
        async with self._lock:
            if key not in self._cache:
                return None
            
            item = self._cache[key]
            
            # 检查是否过期
            if item['expires_at'] and datetime.utcnow() > item['expires_at']:
                del self._cache[key]
                return None
            
            return item['value']
    
    async def set(
        self,
        key: str,
        value: Any,
        expire: Optional[int] = None
    ) -> bool:
        """设置缓存值"""
        async with self._lock:
            expires_at = None
            if expire:
                expires_at = datetime.utcnow() + timedelta(seconds=expire)
            
            self._cache[key] = {
                'value': value,
                'expires_at': expires_at,
                'created_at': datetime.utcnow()
            }
            return True
    
    async def delete(self, key: str) -> bool:
        """删除缓存"""
        async with self._lock:
            if key in self._cache:
                del self._cache[key]
                return True
            return False
    
    async def exists(self, key: str) -> bool:
        """检查缓存是否存在"""
        value = await self.get(key)
        return value is not None
    
    async def clear(self) -> bool:
        """清空所有缓存"""
        async with self._lock:
            self._cache.clear()
            return True
    
    async def keys(self, pattern: str = "*") -> List[str]:
        """获取匹配模式的键"""
        async with self._lock:
            if pattern == "*":
                return list(self._cache.keys())
            
            # 简单模式匹配
            import fnmatch
            return [key for key in self._cache.keys() if fnmatch.fnmatch(key, pattern)]


class RedisCache:
    """Redis缓存实现"""
    
    def __init__(self, redis_url: str = "redis://localhost:6379/0"):
        if not REDIS_AVAILABLE:
            raise RuntimeError("Redis库未安装，无法使用Redis缓存")
        
        self.redis_url = redis_url
        self._pool = None
        self._redis = None
    
    async def _get_redis(self):
        """获取Redis连接"""
        if self._redis is None:
            self._redis = redis_async.from_url(
                self.redis_url,
                encoding="utf-8",
                decode_responses=True
            )
        return self._redis
    
    async def get(self, key: str) -> Optional[Any]:
        """获取缓存值"""
        try:
            redis_client = await self._get_redis()
            value = await redis_client.get(key)
            
            if value is None:
                return None
            
            # 尝试JSON解码
            try:
                return json.loads(value)
            except json.JSONDecodeError:
                return value
                
        except Exception as e:
            logger.error(f"Redis获取失败: {e}")
            return None
    
    async def set(
        self,
        key: str,
        value: Any,
        expire: Optional[int] = None
    ) -> bool:
        """设置缓存值"""
        try:
            redis_client = await self._get_redis()
            
            # JSON序列化
            if isinstance(value, (dict, list, tuple)):
                value = json.dumps(value, ensure_ascii=False)
            
            if expire:
                await redis_client.setex(key, expire, value)
            else:
                await redis_client.set(key, value)
            
            return True
            
        except Exception as e:
            logger.error(f"Redis设置失败: {e}")
            return False
    
    async def delete(self, key: str) -> bool:
        """删除缓存"""
        try:
            redis_client = await self._get_redis()
            result = await redis_client.delete(key)
            return result > 0
        except Exception as e:
            logger.error(f"Redis删除失败: {e}")
            return False
    
    async def exists(self, key: str) -> bool:
        """检查缓存是否存在"""
        try:
            redis_client = await self._get_redis()
            result = await redis_client.exists(key)
            return result > 0
        except Exception as e:
            logger.error(f"Redis检查存在失败: {e}")
            return False
    
    async def clear(self) -> bool:
        """清空所有缓存"""
        try:
            redis_client = await self._get_redis()
            await redis_client.flushdb()
            return True
        except Exception as e:
            logger.error(f"Redis清空失败: {e}")
            return False
    
    async def keys(self, pattern: str = "*") -> List[str]:
        """获取匹配模式的键"""
        try:
            redis_client = await self._get_redis()
            return await redis_client.keys(pattern)
        except Exception as e:
            logger.error(f"Redis获取键失败: {e}")
            return []


class CacheManager:
    """缓存管理器"""
    
    def __init__(self, use_redis: bool = False, redis_url: str = "redis://localhost:6379/0"):
        self.use_redis = use_redis and REDIS_AVAILABLE
        
        if self.use_redis:
            try:
                self._cache = RedisCache(redis_url)
                logger.info("使用Redis缓存")
            except Exception as e:
                logger.warning(f"Redis初始化失败，回退到内存缓存: {e}")
                self._cache = MemoryCache()
                self.use_redis = False
        else:
            self._cache = MemoryCache()
            logger.info("使用内存缓存")
    
    def generate_cache_key(self, prefix: str, *args, **kwargs) -> str:
        """生成缓存键"""
        key_parts = [prefix]
        
        # 添加位置参数
        for arg in args:
            key_parts.append(str(arg))
        
        # 添加关键字参数
        for key, value in sorted(kwargs.items()):
            key_parts.append(f"{key}:{value}")
        
        key = ":".join(key_parts)
        
        # 如果键太长，使用哈希
        if len(key) > 200:
            key_hash = hashlib.md5(key.encode()).hexdigest()
            key = f"{prefix}:hash:{key_hash}"
        
        return key
    
    async def get(self, key: str) -> Optional[Any]:
        """获取缓存值"""
        return await self._cache.get(key)
    
    async def set(
        self,
        key: str,
        value: Any,
        expire: Optional[int] = None
    ) -> bool:
        """设置缓存值"""
        return await self._cache.set(key, value, expire)
    
    async def delete(self, key: str) -> bool:
        """删除缓存"""
        return await self._cache.delete(key)
    
    async def exists(self, key: str) -> bool:
        """检查缓存是否存在"""
        return await self._cache.exists(key)
    
    async def clear(self) -> bool:
        """清空所有缓存"""
        return await self._cache.clear()
    
    async def keys(self, pattern: str = "*") -> List[str]:
        """获取匹配模式的键"""
        return await self._cache.keys(pattern)


def cached(
    expire: int = 300,
    key_prefix: str = "cache",
    cache_manager: Optional[CacheManager] = None
):
    """
    缓存装饰器
    
    Args:
        expire: 过期时间(秒)
        key_prefix: 缓存键前缀
        cache_manager: 缓存管理器实例
    """
    def decorator(func):
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            nonlocal cache_manager
            if cache_manager is None:
                cache_manager = default_cache_manager
            
            # 生成缓存键
            cache_key = cache_manager.generate_cache_key(
                f"{key_prefix}:{func.__name__}",
                *args,
                **kwargs
            )
            
            # 尝试从缓存获取
            cached_result = await cache_manager.get(cache_key)
            if cached_result is not None:
                logger.debug(f"缓存命中: {cache_key}")
                return cached_result
            
            # 执行函数
            result = await func(*args, **kwargs)
            
            # 保存到缓存
            await cache_manager.set(cache_key, result, expire)
            logger.debug(f"缓存保存: {cache_key}")
            
            return result
        
        def sync_wrapper(*args, **kwargs):
            # 同步版本的包装器
            return asyncio.run(async_wrapper(*args, **kwargs))
        
        # 根据函数类型返回对应的包装器
        if asyncio.iscoroutinefunction(func):
            return async_wrapper
        else:
            return sync_wrapper
    
    return decorator


# 创建默认缓存管理器
try:
    # 尝试从配置读取
    from app.config import settings
    default_cache_manager = CacheManager(
        use_redis=getattr(settings, 'USE_REDIS_CACHE', False),
        redis_url=getattr(settings, 'REDIS_URL', 'redis://localhost:6379/0')
    )
except ImportError:
    # 默认配置
    default_cache_manager = CacheManager(use_redis=False)

# 导出主要组件
__all__ = [
    "MemoryCache",
    "RedisCache", 
    "CacheManager",
    "cached",
    "default_cache_manager"
]
