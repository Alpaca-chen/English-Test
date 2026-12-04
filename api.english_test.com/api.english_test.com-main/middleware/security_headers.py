"""安全头中间件"""

import logging
from typing import Dict
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
from app.config import settings

logger = logging.getLogger(__name__)


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """安全HTTP头中间件"""
    
    def __init__(self, app):
        super().__init__(app)
        self.security_headers = self._get_security_headers()
    
    async def dispatch(self, request: Request, call_next) -> Response:
        """处理请求并添加安全头"""
        response = await call_next(request)
        # 针对文档相关路径，放宽CSP策略
        doc_paths = ["/docs", "/redoc", "/openapi.json"]
        if any(request.url.path.startswith(path) for path in doc_paths):
            response.headers["Content-Security-Policy"] = (
                "default-src 'self'; "
                "script-src 'self' 'unsafe-inline' 'unsafe-eval' https://cdn.jsdelivr.net; "
                "style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; "
                "img-src 'self' data: https:; "
                "font-src 'self' https:; "
                "connect-src 'self' https:; "
                "frame-ancestors 'none';"
            )
        else:
            for header_name, header_value in self.security_headers.items():
                response.headers[header_name] = header_value
        # 移除可能暴露服务器信息的头
        if "Server" in response.headers:
            del response.headers["Server"]
        if "X-Powered-By" in response.headers:
            del response.headers["X-Powered-By"]
        return response
    
    def _get_security_headers(self) -> Dict[str, str]:
        """获取安全头配置"""
        
        return {
            # 防止XSS攻击
            "X-Content-Type-Options": "nosniff",

            # 防止点击劫持
            "X-Frame-Options": "DENY",
            
            # XSS保护
            "X-XSS-Protection": "1; mode=block",
            
            # 引用者策略
            "Referrer-Policy": "strict-origin-when-cross-origin",
            
            # 内容安全策略
            "Content-Security-Policy": (
                "default-src 'self'; "
                "script-src 'self' 'unsafe-inline' 'unsafe-eval'; "
                "style-src 'self' 'unsafe-inline'; "
                "img-src 'self' data: https:; "
                "font-src 'self' https:; "
                "connect-src 'self' https:; "
                "frame-ancestors 'none';"
            ),
            
            # 权限策略
            "Permissions-Policy": (
                "geolocation=(), "
                "microphone=(), "
                "camera=(), "
                "magnetometer=(), "
                "gyroscope=(), "
                "payment=(), "
                "usb=()"
            ),
            
            # HTTPS严格传输安全（仅在生产环境使用HTTPS时启用）
            # "Strict-Transport-Security": "max-age=31536000; includeSubDomains; preload",
            
            # 防止MIME类型嗅探
            "X-Content-Type-Options": "nosniff",
            
            # 自定义安全头
            "X-API-Version": settings.api_version,
        }


class CORSSecurityMiddleware(BaseHTTPMiddleware):
    """CORS安全中间件"""
    
    def __init__(self, app):
        super().__init__(app)
        self.allowed_origins = settings.cors_origins
        self.allowed_methods = ["GET", "POST", "PUT", "DELETE", "OPTIONS"]
        self.allowed_headers = [
            "Accept",
            "Accept-Language",
            "Content-Language",
            "Content-Type",
            "Authorization"
        ]
    
    async def dispatch(self, request: Request, call_next) -> Response:
        """处理CORS请求"""
        
        origin = request.headers.get("origin")
        
        # 预检请求处理
        if request.method == "OPTIONS":
            if origin in self.allowed_origins:
                response = Response()
                response.headers["Access-Control-Allow-Origin"] = origin
                response.headers["Access-Control-Allow-Methods"] = ", ".join(self.allowed_methods)
                response.headers["Access-Control-Allow-Headers"] = ", ".join(self.allowed_headers)
                response.headers["Access-Control-Max-Age"] = "86400"  # 24小时
                return response
            else:
                # 不允许的来源
                return Response(status_code=403)
        
        response = await call_next(request)
        
        # 添加CORS头
        if origin in self.allowed_origins:
            response.headers["Access-Control-Allow-Origin"] = origin
            response.headers["Access-Control-Allow-Credentials"] = "true"
        
        return response


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """请求日志中间件"""
    
    def __init__(self, app):
        super().__init__(app)
    
    async def dispatch(self, request: Request, call_next) -> Response:
        """记录请求日志"""
        import time
        
        start_time = time.time()
        
        # 获取请求信息
        method = request.method
        path = str(request.url.path)
        ip_address = self._get_client_ip(request)
        user_agent = request.headers.get("user-agent", "")
        
        # 获取用户ID（如果有认证信息）
        user_id = None
        
        # 处理请求
        response = await call_next(request)
        
        # 计算响应时间
        process_time = time.time() - start_time
        
        # 记录访问日志
        logger.info(
            f"{method} {path} - {response.status_code} - "
            f"{process_time:.3f}s - {ip_address}"
        )
        
        # 添加响应时间头
        response.headers["X-Process-Time"] = str(process_time)
        
        return response
    
    def _get_client_ip(self, request: Request) -> str:
        """获取客户端IP地址"""
        forwarded_for = request.headers.get("X-Forwarded-For")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        
        real_ip = request.headers.get("X-Real-IP")
        if real_ip:
            return real_ip
        
        return request.client.host if request.client else "unknown"
