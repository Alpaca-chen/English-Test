"""
速率限制中间件
防止API滥用和DDoS攻击
"""

from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp
from starlette.responses import JSONResponse
import time
import logging
from typing import Dict, Any, Optional
from collections import defaultdict
import asyncio

logger = logging.getLogger(__name__)


class RateLimitMiddleware(BaseHTTPMiddleware):
    """速率限制中间件"""
    
    def __init__(
        self, 
        app: ASGIApp,
        calls: int = 100,           # 允许的调用次数
        period: int = 60,           # 时间窗口（秒）
        per_path: bool = False,     # 是否按路径分别限制
        enable_whitelist: bool = True  # 是否启用白名单
    ):
        super().__init__(app)
        self.calls = calls
        self.period = period
        self.per_path = per_path
        self.enable_whitelist = enable_whitelist
        
        # 存储客户端访问记录 {client_key: [(timestamp, path), ...]}
        self.client_calls: Dict[str, list] = defaultdict(list)
        
        # 白名单IP（不受限制）
        self.whitelist_ips = {
            "127.0.0.1", "::1", "localhost"
        }
        
        # 黑名单IP（直接拒绝）
        self.blacklist_ips = set()
        
        # 不同端点的特殊限制
        self.endpoint_limits = {
            "/api/v1/auth/login": (10, 60),      # 登录接口：10次/分钟
            "/api/v1/auth/register": (5, 60),    # 注册接口：5次/分钟
            "/api/v1/auth/reset-password": (3, 300),  # 重置密码：3次/5分钟
        }
        
        # 启动清理任务
        asyncio.create_task(self._cleanup_expired_records())
    
    async def dispatch(self, request: Request, call_next):
        """处理速率限制检查"""
        
        # 获取客户端标识
        client_key = self._get_client_key(request)
        
        # 检查黑名单
        if self._is_blacklisted(client_key):
            return await self._create_rate_limit_response(
                "IP已被屏蔽", 
                retry_after=3600
            )
        
        # 检查白名单
        if self._is_whitelisted(client_key):
            return await call_next(request)
        
        # 执行速率限制检查
        is_allowed, retry_after = await self._check_rate_limit(request, client_key)
        
        if not is_allowed:
            # 记录限制日志
            logger.warning(
                f"速率限制触发: {client_key} 访问 {request.url.path} "
                f"超过限制 ({self.calls}/{self.period}s)"
            )
            
            # 检查是否需要临时加入黑名单
            await self._check_for_blacklist(client_key)
            
            return await self._create_rate_limit_response(
                "请求过于频繁，请稍后重试",
                retry_after=retry_after
            )
        
        # 记录此次访问
        await self._record_call(client_key, request.url.path)
        
        return await call_next(request)
    
    def _get_client_key(self, request: Request) -> str:
        """获取客户端唯一标识"""
        # 优先使用真实IP
        client_ip = self._get_real_ip(request)
        
        # 可以考虑结合用户ID（如果已认证）
        # user_id = request.headers.get("X-User-ID")
        # if user_id:
        #     return f"{client_ip}:{user_id}"
        
        return client_ip
    
    def _get_real_ip(self, request: Request) -> str:
        """获取真实IP地址"""
        # 检查代理头
        forwarded_for = request.headers.get("x-forwarded-for")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        
        real_ip = request.headers.get("x-real-ip")
        if real_ip:
            return real_ip
        
        # 使用直连IP
        return request.client.host if request.client else "unknown"
    
    async def _check_rate_limit(self, request: Request, client_key: str) -> tuple[bool, int]:
        """检查速率限制"""
        current_time = time.time()
        path = request.url.path
        
        # 获取适用的限制配置
        calls_limit, period_limit = self._get_limit_config(path)
        
        # 获取客户端调用记录
        client_calls = self.client_calls[client_key]
        
        # 生成检查键（是否按路径分别限制）
        if self.per_path:
            relevant_calls = [
                timestamp for timestamp, call_path in client_calls 
                if call_path == path and current_time - timestamp <= period_limit
            ]
        else:
            relevant_calls = [
                timestamp for timestamp, _ in client_calls 
                if current_time - timestamp <= period_limit
            ]
        
        # 检查是否超过限制
        if len(relevant_calls) >= calls_limit:
            # 计算重试时间
            oldest_call = min(relevant_calls)
            retry_after = int(period_limit - (current_time - oldest_call) + 1)
            return False, retry_after
        
        return True, 0
    
    def _get_limit_config(self, path: str) -> tuple[int, int]:
        """获取路径对应的限制配置"""
        # 检查特殊端点限制
        for endpoint, (calls, period) in self.endpoint_limits.items():
            if path.startswith(endpoint):
                return calls, period
        
        # 使用默认限制
        return self.calls, self.period
    
    async def _record_call(self, client_key: str, path: str):
        """记录客户端调用"""
        current_time = time.time()
        self.client_calls[client_key].append((current_time, path))
    
    def _is_whitelisted(self, client_key: str) -> bool:
        """检查是否在白名单中"""
        if not self.enable_whitelist:
            return False
        return client_key in self.whitelist_ips
    
    def _is_blacklisted(self, client_key: str) -> bool:
        """检查是否在黑名单中"""
        return client_key in self.blacklist_ips
    
    async def _check_for_blacklist(self, client_key: str):
        """检查是否需要加入黑名单"""
        # 简单的黑名单策略：如果在短时间内多次触发限制，加入临时黑名单
        # 这里可以实现更复杂的策略
        pass
    
    async def _create_rate_limit_response(
        self, 
        message: str, 
        retry_after: int
    ) -> JSONResponse:
        """创建限制响应"""
        return JSONResponse(
            status_code=429,
            content={
                "success": False,
                "code": "RATE_LIMIT_EXCEEDED",
                "message": message,
                "data": {
                    "retry_after": retry_after
                },
                "timestamp": int(time.time())
            },
            headers={
                "Retry-After": str(retry_after),
                "X-RateLimit-Limit": str(self.calls),
                "X-RateLimit-Period": str(self.period),
                "X-RateLimit-Remaining": "0"
            }
        )
    
    async def _cleanup_expired_records(self):
        """定期清理过期记录"""
        while True:
            try:
                current_time = time.time()
                
                # 清理过期记录
                for client_key in list(self.client_calls.keys()):
                    calls = self.client_calls[client_key]
                    
                    # 保留未过期的记录
                    valid_calls = [
                        (timestamp, path) for timestamp, path in calls
                        if current_time - timestamp <= self.period
                    ]
                    
                    if valid_calls:
                        self.client_calls[client_key] = valid_calls
                    else:
                        # 删除空记录
                        del self.client_calls[client_key]
                
                # 每分钟清理一次
                await asyncio.sleep(60)
                
            except Exception as e:
                logger.error(f"清理速率限制记录时出错: {e}")
                await asyncio.sleep(60)
    
    def add_to_whitelist(self, ip: str):
        """添加IP到白名单"""
        self.whitelist_ips.add(ip)
        logger.info(f"IP {ip} 已加入白名单")
    
    def remove_from_whitelist(self, ip: str):
        """从白名单移除IP"""
        self.whitelist_ips.discard(ip)
        logger.info(f"IP {ip} 已从白名单移除")
    
    def add_to_blacklist(self, ip: str, duration: Optional[int] = None):
        """添加IP到黑名单"""
        self.blacklist_ips.add(ip)
        logger.warning(f"IP {ip} 已加入黑名单")
        
        # 如果指定了时长，设置自动移除
        if duration:
            asyncio.create_task(self._remove_from_blacklist_after(ip, duration))
    
    def remove_from_blacklist(self, ip: str):
        """从黑名单移除IP"""
        self.blacklist_ips.discard(ip)
        logger.info(f"IP {ip} 已从黑名单移除")
    
    async def _remove_from_blacklist_after(self, ip: str, duration: int):
        """延时移除黑名单"""
        await asyncio.sleep(duration)
        self.remove_from_blacklist(ip)
    
    def get_client_stats(self, client_key: str) -> Dict[str, Any]:
        """获取客户端统计信息"""
        calls = self.client_calls.get(client_key, [])
        current_time = time.time()
        
        # 统计最近时间窗口内的调用
        recent_calls = [
            (timestamp, path) for timestamp, path in calls
            if current_time - timestamp <= self.period
        ]
        
        return {
            "client_key": client_key,
            "total_calls_in_period": len(recent_calls),
            "limit": self.calls,
            "period": self.period,
            "remaining": max(0, self.calls - len(recent_calls)),
            "is_whitelisted": self._is_whitelisted(client_key),
            "is_blacklisted": self._is_blacklisted(client_key)
        }
