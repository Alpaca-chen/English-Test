"""
日志中间件
记录请求和响应信息
"""

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp
import logging
import time
import json
from typing import Dict, Any, Optional
import uuid

logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    """请求日志中间件"""
    
    def __init__(self, app: ASGIApp):
        super().__init__(app)
        
        # 需要记录详细信息的路径前缀
        self.detailed_log_paths = ["/api/"]
        
        # 跳过日志记录的路径
        self.skip_log_paths = ["/health", "/docs", "/openapi.json", "/favicon.ico"]
    
    async def dispatch(self, request: Request, call_next):
        """处理请求日志记录"""
        
        # 生成请求ID
        request_id = str(uuid.uuid4())[:8]
        
        # 记录请求开始时间
        start_time = time.time()
        
        # 获取基本请求信息
        client_ip = self._get_client_ip(request)
        method = request.method
        url = str(request.url)
        path = request.url.path
        
        # 检查是否需要记录日志
        if self._should_skip_logging(path):
            return await call_next(request)
        
        # 记录请求头信息
        headers = dict(request.headers)
        user_agent = headers.get("user-agent", "unknown")
        
        # 记录请求体（如果需要）
        request_body = None
        if self._should_log_body(request):
            request_body = await self._get_request_body(request)
        
        # 记录请求开始日志
        logger.info(
            f"[{request_id}] ➡️  {method} {path} "
            f"from {client_ip} ({user_agent[:50]})"
        )
        
        # 详细记录（如果需要）
        if self._should_log_details(path):
            logger.debug(
                f"[{request_id}] 请求详情: "
                f"URL={url}, Headers={self._filter_sensitive_headers(headers)}"
            )
            
            if request_body:
                logger.debug(f"[{request_id}] 请求体: {request_body[:200]}...")
        
        # 处理请求
        try:
            response = await call_next(request)
            
            # 计算处理时间
            process_time = time.time() - start_time
            
            # 记录响应日志
            await self._log_response(
                request_id, method, path, response.status_code, 
                process_time, client_ip
            )
            
            # 添加响应头
            response.headers["X-Request-ID"] = request_id
            response.headers["X-Process-Time"] = f"{process_time:.3f}"
            
            return response
            
        except Exception as exc:
            # 记录异常
            process_time = time.time() - start_time
            logger.error(
                f"[{request_id}] ❌ {method} {path} "
                f"FAILED in {process_time:.3f}s - {type(exc).__name__}: {str(exc)}"
            )
            raise
    
    def _get_client_ip(self, request: Request) -> str:
        """获取客户端IP地址"""
        # 检查代理头
        forwarded_for = request.headers.get("x-forwarded-for")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        
        real_ip = request.headers.get("x-real-ip")
        if real_ip:
            return real_ip
        
        # 使用直连IP
        return request.client.host if request.client else "unknown"
    
    def _should_skip_logging(self, path: str) -> bool:
        """判断是否应该跳过日志记录"""
        return any(skip_path in path for skip_path in self.skip_log_paths)
    
    def _should_log_details(self, path: str) -> bool:
        """判断是否应该记录详细信息"""
        return any(detail_path in path for detail_path in self.detailed_log_paths)
    
    def _should_log_body(self, request: Request) -> bool:
        """判断是否应该记录请求体"""
        # 只记录POST/PUT/PATCH请求的body
        if request.method not in ["POST", "PUT", "PATCH"]:
            return False
        
        # 检查Content-Type
        content_type = request.headers.get("content-type", "")
        
        # 只记录JSON和表单数据
        return any(ct in content_type.lower() for ct in [
            "application/json",
            "application/x-www-form-urlencoded"
        ])
    
    async def _get_request_body(self, request: Request) -> Optional[str]:
        """安全获取请求体"""
        try:
            body = await request.body()
            
            # 限制body长度
            if len(body) > 1000:
                return f"{body[:1000].decode('utf-8', errors='ignore')}..."
            
            return body.decode('utf-8', errors='ignore')
            
        except Exception as e:
            logger.debug(f"获取请求体失败: {e}")
            return None
    
    def _filter_sensitive_headers(self, headers: Dict[str, str]) -> Dict[str, str]:
        """过滤敏感头信息"""
        sensitive_headers = [
            "authorization", "cookie", "x-api-key", 
            "x-auth-token", "x-access-token"
        ]
        
        filtered = {}
        for key, value in headers.items():
            if key.lower() in sensitive_headers:
                filtered[key] = "***"
            else:
                filtered[key] = value
        
        return filtered
    
    async def _log_response(
        self, 
        request_id: str, 
        method: str, 
        path: str, 
        status_code: int,
        process_time: float,
        client_ip: str
    ):
        """记录响应日志"""
        
        # 根据状态码确定日志级别和图标
        if status_code < 400:
            level = "info"
            icon = "✅"
        elif status_code < 500:
            level = "warning"
            icon = "⚠️ "
        else:
            level = "error"
            icon = "❌"
        
        # 格式化处理时间
        time_str = f"{process_time:.3f}s"
        if process_time > 1.0:
            time_str = f"⚡ {time_str}"
        elif process_time > 0.1:
            time_str = f"🐌 {time_str}"
        
        # 记录日志
        log_message = (
            f"[{request_id}] {icon} {method} {path} "
            f"{status_code} in {time_str} for {client_ip}"
        )
        
        getattr(logger, level)(log_message)
        
        # 性能警告
        if process_time > 2.0:
            logger.warning(
                f"[{request_id}] 🚨 慢请求警告: {method} {path} "
                f"耗时 {process_time:.3f}s"
            )
