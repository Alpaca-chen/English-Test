"""
文档认证中间件
保护API文档访问，仅在生产环境启用HTTP Basic认证
"""

import base64
import binascii
from typing import Optional, Tuple
from starlette.types import ASGIApp, Scope, Receive, Send
from starlette.responses import Response
from starlette.authentication import AuthCredentials, SimpleUser
import logging

logger = logging.getLogger(__name__)


class DocsAuthMiddleware:
    """文档认证中间件
    
    在生产环境中为API文档路径提供HTTP Basic认证保护
    """
    
    def __init__(
        self, 
        app: ASGIApp, 
        username: str = "admin", 
        password: str = "admin123",
        enabled: bool = True
    ):
        """初始化文档认证中间件
        
        Args:
            app: ASGI应用实例
            username: 认证用户名
            password: 认证密码
            enabled: 是否启用认证（通常在生产环境启用）
        """
        self.app = app
        self.username = username
        self.password = password
        self.enabled = enabled
        
        # 需要保护的文档路径
        self.protected_paths = {
            "/docs",
            "/redoc", 
            "/openapi.json"
        }
        
        logger.info(f"文档认证中间件初始化 - 启用状态: {self.enabled}")
    
    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        """ASGI中间件调用入口"""
        
        # 只处理HTTP请求
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        
        # 获取请求路径
        path = scope["path"]
        
        # 检查是否需要认证
        if not self._should_authenticate(path):
            await self.app(scope, receive, send)
            return
        
        # 执行认证检查
        auth_result = await self._authenticate_request(scope)
        
        if auth_result is None:
            # 认证失败，返回401响应
            await self._send_auth_required_response(send)
            return
        
        # 认证成功，继续处理请求
        await self.app(scope, receive, send)
    
    def _should_authenticate(self, path: str) -> bool:
        """检查路径是否需要认证
        
        Args:
            path: 请求路径
            
        Returns:
            bool: 是否需要认证
        """
        # 如果认证未启用，不需要认证
        if not self.enabled:
            return False
        
        # 检查是否为受保护的文档路径
        return path in self.protected_paths
    
    async def _authenticate_request(self, scope: Scope) -> Optional[Tuple[str, str]]:
        """认证请求
        
        Args:
            scope: ASGI scope
            
        Returns:
            Optional[Tuple[str, str]]: 认证成功返回用户名密码元组，失败返回None
        """
        # 获取Authorization头部
        headers = dict(scope.get("headers", []))
        auth_header = headers.get(b"authorization")
        
        if not auth_header:
            logger.debug("缺少Authorization头部")
            return None
        
        # 解析Basic认证
        try:
            auth_decoded = auth_header.decode("utf-8")
            if not auth_decoded.startswith("Basic "):
                logger.debug("不是Basic认证格式")
                return None
            
            # 解码Base64凭据
            encoded_credentials = auth_decoded[6:]  # 移除"Basic "前缀
            decoded_credentials = base64.b64decode(encoded_credentials).decode("utf-8")
            
            # 分割用户名和密码
            if ":" not in decoded_credentials:
                logger.debug("凭据格式错误")
                return None
            
            username, password = decoded_credentials.split(":", 1)
            
            # 验证凭据
            if self._verify_credentials(username, password):
                logger.info(f"用户 {username} 认证成功")
                return (username, password)
            else:
                logger.warning(f"用户 {username} 认证失败")
                return None
                
        except (UnicodeDecodeError, binascii.Error, ValueError) as e:
            logger.warning(f"认证头部解析失败: {e}")
            return None
    
    def _verify_credentials(self, username: str, password: str) -> bool:
        """验证用户凭据
        
        Args:
            username: 用户名
            password: 密码
            
        Returns:
            bool: 验证是否成功
        """
        return username == self.username and password == self.password
    
    async def _send_auth_required_response(self, send: Send) -> None:
        """发送认证要求响应
        
        Args:
            send: ASGI send callable
        """
        # 发送HTTP响应开始
        await send({
            "type": "http.response.start",
            "status": 401,
            "headers": [
                [b"content-type", b"text/plain; charset=utf-8"],
                [b"www-authenticate", b'Basic realm="API Documentation"'],
                [b"content-length", b"45"],
            ],
        })
        
        # 发送HTTP响应体
        await send({
            "type": "http.response.body",
            "body": b"Authentication required for API documentation",
        })
        
        logger.info("发送401认证要求响应")


def create_docs_auth_middleware(
    app: ASGIApp,
    username: str = "admin",
    password: str = "admin123", 
    environment: str = "development"
) -> DocsAuthMiddleware:
    """创建文档认证中间件工厂函数
    
    Args:
        app: ASGI应用实例
        username: 认证用户名
        password: 认证密码
        environment: 运行环境
        
    Returns:
        DocsAuthMiddleware: 配置好的中间件实例
    """
    # 根据环境决定是否启用认证
    enabled = environment != "development"
    
    logger.info(f"创建文档认证中间件 - 环境: {environment}, 启用: {enabled}")
    
    return DocsAuthMiddleware(
        app=app,
        username=username,
        password=password,
        enabled=enabled
    )