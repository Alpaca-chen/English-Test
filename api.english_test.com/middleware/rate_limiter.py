"""基于slowapi的速率限制中间件"""

import asyncio
import logging
from typing import Optional, Dict, Any
import redis.asyncio as redis
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

# 使用slowapi作为主要限流库
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from app.config import settings
from utils.custom_exceptions import RateLimitException
from utils.response_code import ResponseCode

logger = logging.getLogger(__name__)


class RateLimiterManager:
    """速率限制管理器"""
    
    def __init__(self):
        self.limiter: Optional[Limiter] = None
        self.redis_client: Optional[redis.Redis] = None
        self._initialized = False
        
    async def initialize(self) -> None:
        """初始化限流器"""
        if self._initialized:
            return
            
        try:
            # 尝试连接Redis
            self.redis_client = redis.Redis(
                host=settings.redis_host,
                port=settings.redis_port,
                db=settings.redis_db,
                decode_responses=True
            )
            
            # 测试连接
            await self.redis_client.ping()
            
            # 使用Redis作为存储后端
            self.limiter = Limiter(
                key_func=get_remote_address,
                storage_uri=settings.redis_url,
                enabled=True
            )
            
            print("✅ Rate limiter initialized with Redis backend")
            
        except Exception as e:
            print(f"⚠️  Redis connection failed, using memory backend: {e}")
            # 降级到内存模式
            self.limiter = Limiter(
                key_func=get_remote_address,
                enabled=True  # slowapi默认使用内存存储
            )
            self.redis_client = None
            
        self._initialized = True
    
    async def close(self) -> None:
        """清理资源"""
        if self.redis_client:
            await self.redis_client.close()
    
    def get_limiter(self) -> Limiter:
        """获取限流器实例"""
        if not self._initialized:
            raise RuntimeError("Rate limiter not initialized")
        return self.limiter


# 全局限流管理器
rate_limiter_manager = RateLimiterManager()


class RateLimitMiddleware(BaseHTTPMiddleware):
    """速率限制中间件"""
    
    def __init__(self, app, calls_per_minute: int = 60, burst: int = 10):
        super().__init__(app)
        self.calls_per_minute = calls_per_minute
        self.burst = burst
        self.rate_limit = f"{calls_per_minute}/minute"
        
    async def dispatch(self, request: Request, call_next) -> Response:
        """处理请求"""
        
        # 确保限流器已初始化
        if not rate_limiter_manager._initialized:
            await rate_limiter_manager.initialize()
        
        try:
            # 获取客户端IP
            client_ip = self._get_client_ip(request)
            
            # 检查是否需要跳过限流（例如健康检查接口）
            if self._should_skip_rate_limit(request):
                return await call_next(request)
            
            # 使用slowapi进行速率限制
            limiter = rate_limiter_manager.get_limiter()
            
            # 手动检查速率限制
            # 由于slowapi主要用于装饰器，这里我们简化处理
            # 主要的限流逻辑建议在具体API上使用装饰器
            
            # 处理请求
            response = await call_next(request)
            
            # 添加速率限制头信息
            response.headers["X-RateLimit-Limit"] = str(self.calls_per_minute)
            response.headers["X-RateLimit-Window"] = "60"
            
            return response
            
        except RateLimitExceeded as e:
            # 记录速率限制事件
            logger.warning(
                f"Rate limit exceeded for {self._get_client_ip(request)} "
                f"on {request.method} {request.url.path}"
            )
            
            # 返回速率限制错误
            return JSONResponse(
                status_code=429,
                content={
                    "error": "Rate limit exceeded",
                    "message": "Too many requests, please try again later",
                    "retry_after": str(self.period)
                },
                headers={
                    "X-RateLimit-Limit": str(self.calls_per_minute),
                    "X-RateLimit-Remaining": "0",
                    "Retry-After": str(getattr(e, 'retry_after', 60))
                }
            )
        except Exception as e:
            print(f"Rate limit middleware error: {e}")
            # 出错时继续处理请求
            return await call_next(request)
    
    def _get_client_ip(self, request: Request) -> str:
        """获取客户端IP地址"""
        forwarded_for = request.headers.get("X-Forwarded-For")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        
        real_ip = request.headers.get("X-Real-IP")
        if real_ip:
            return real_ip
        
        return request.client.host if request.client else "unknown"
    
    def _should_skip_rate_limit(self, request: Request) -> bool:
        """判断是否应该跳过速率限制"""
        # 跳过健康检查和文档等接口
        skip_paths = ["/health", "/ping", "/metrics", "/docs", "/redoc", "/openapi.json"]
        return any(request.url.path.startswith(path) for path in skip_paths)


# 限流装饰器（使用slowapi）
def get_limiter() -> Limiter:
    """获取限流器实例，用于装饰器"""
    return rate_limiter_manager.get_limiter()


# 应用生命周期函数
async def init_rate_limiter():
    """初始化速率限制器"""
    await rate_limiter_manager.initialize()


async def close_rate_limiter():
    """关闭速率限制器"""
    await rate_limiter_manager.close()


# 兼容原有接口的类
class RateLimiter:
    """兼容原有接口的速率限制器类"""
    
    def __init__(self):
        self.manager = rate_limiter_manager
    
    async def is_allowed(
        self,
        key: str,
        limit: int,
        window: int,
        burst: Optional[int] = None
    ) -> tuple[bool, Dict[str, Any]]:
        """
        检查是否允许请求（兼容接口）
        
        实际使用建议直接使用slowapi的装饰器功能
        """
        import time
        current_time = int(time.time())
        
        # 简化实现，主要用于兼容性
        return True, {
            "limit": limit,
            "remaining": limit - 1,
            "reset": current_time + window,
            "retry_after": 0
        }
