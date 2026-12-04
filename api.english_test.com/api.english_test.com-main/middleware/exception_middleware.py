"""
异常处理中间件
统一处理应用程序异常
"""

from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp
import logging
import traceback
import time
from typing import Dict, Any

from utils.custom_exceptions import (
    BusinessLogicError,
    ValidationError,
    AuthenticationError,
    AuthorizationError,
    ResourceNotFoundError,
    DatabaseError
)
from utils.response_code import ResponseCode

logger = logging.getLogger(__name__)


class ExceptionHandlerMiddleware(BaseHTTPMiddleware):
    """统一异常处理中间件"""
    
    def __init__(self, app: ASGIApp):
        super().__init__(app)
        self.exception_handlers = {
            # 业务异常处理器
            BusinessLogicError: self._handle_business_error,
            ValidationError: self._handle_validation_error,
            AuthenticationError: self._handle_auth_error,
            AuthorizationError: self._handle_authorization_error,
            ResourceNotFoundError: self._handle_not_found_error,
            DatabaseError: self._handle_database_error,
            
            # HTTP异常处理器
            HTTPException: self._handle_http_exception,
            
            # 通用异常处理器
            ValueError: self._handle_value_error,
            TypeError: self._handle_type_error,
            Exception: self._handle_generic_error
        }
    
    async def dispatch(self, request: Request, call_next):
        """异常处理调度"""
        start_time = time.time()
        
        try:
            response = await call_next(request)
            return response
            
        except Exception as exc:
            # 记录异常信息
            process_time = time.time() - start_time
            await self._log_exception(request, exc, process_time)
            
            # 处理异常
            return await self._handle_exception(request, exc)
    
    async def _handle_exception(self, request: Request, exc: Exception) -> JSONResponse:
        """统一异常处理"""
        
        # 查找匹配的异常处理器
        for exc_type, handler in self.exception_handlers.items():
            if isinstance(exc, exc_type):
                return await handler(request, exc)
        
        # 默认处理未知异常
        return await self._handle_generic_error(request, exc)
    
    async def _handle_business_error(self, request: Request, exc: BusinessLogicError) -> JSONResponse:
        """处理业务逻辑异常"""
        return JSONResponse(
            status_code=exc.http_status_code,
            content={
                "success": False,
                "code": exc.business_code,
                "message": exc.message,
                "data": None,
                "timestamp": int(time.time()),
                "path": str(request.url.path)
            }
        )
    
    async def _handle_validation_error(self, request: Request, exc: ValidationError) -> JSONResponse:
        """处理验证异常"""
        return JSONResponse(
            status_code=ResponseCode.UNPROCESSABLE_ENTITY.code,
            content={
                "success": False,
                "code": ResponseCode.UNPROCESSABLE_ENTITY.code,
                "message": exc.message,
                "data": {
                    "field": getattr(exc, 'field', None),
                    "value": getattr(exc, 'value', None)
                },
                "timestamp": int(time.time()),
                "path": str(request.url.path)
            }
        )
    
    async def _handle_auth_error(self, request: Request, exc: AuthenticationError) -> JSONResponse:
        """处理认证异常"""
        return JSONResponse(
            status_code=401,
            content={
                "success": False,
                "code": ResponseCode.UNAUTHORIZED.code,
                "message": exc.message,
                "data": None,
                "timestamp": int(time.time()),
                "path": str(request.url.path)
            },
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    async def _handle_authorization_error(self, request: Request, exc: AuthorizationError) -> JSONResponse:
        """处理授权异常"""
        return JSONResponse(
            status_code=403,
            content={
                "success": False,
                "code": ResponseCode.FORBIDDEN.code,
                "message": exc.message,
                "data": {
                    "required_permission": getattr(exc, 'required_permission', None)
                },
                "timestamp": int(time.time()),
                "path": str(request.url.path)
            }
        )
    
    async def _handle_not_found_error(self, request: Request, exc: ResourceNotFoundError) -> JSONResponse:
        """处理资源不存在异常"""
        return JSONResponse(
            status_code=404,
            content={
                "success": False,
                "code": ResponseCode.NOT_FOUND.code,
                "message": exc.message,
                "data": {
                    "resource_type": getattr(exc, 'resource_type', None),
                    "resource_id": getattr(exc, 'resource_id', None)
                },
                "timestamp": int(time.time()),
                "path": str(request.url.path)
            }
        )
    
    async def _handle_database_error(self, request: Request, exc: DatabaseError) -> JSONResponse:
        """处理数据库异常"""
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "code": ResponseCode.INTERNAL_ERROR.code,
                "message": "数据库操作失败",
                "data": None,
                "timestamp": int(time.time()),
                "path": str(request.url.path)
            }
        )
    
    async def _handle_http_exception(self, request: Request, exc: HTTPException) -> JSONResponse:
        """处理HTTP异常"""
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "success": False,
                "code": f"HTTP_{exc.status_code}",
                "message": exc.detail,
                "data": None,
                "timestamp": int(time.time()),
                "path": str(request.url.path)
            }
        )
    
    async def _handle_value_error(self, request: Request, exc: ValueError) -> JSONResponse:
        """处理值错误"""
        return JSONResponse(
            status_code=ResponseCode.BAD_REQUEST.code,
            content={
                "success": False,
                "code": ResponseCode.BAD_REQUEST.code,
                "message": f"参数值错误: {str(exc)}",
                "data": None,
                "timestamp": int(time.time()),
                "path": str(request.url.path)
            }
        )
    
    async def _handle_type_error(self, request: Request, exc: TypeError) -> JSONResponse:
        """处理类型错误"""
        return JSONResponse(
            status_code=ResponseCode.BAD_REQUEST.code,
            content={
                "success": False,
                "code": ResponseCode.BAD_REQUEST.code,
                "message": f"参数类型错误: {str(exc)}",
                "data": None,
                "timestamp": int(time.time()),
                "path": str(request.url.path)
            }
        )
    
    async def _handle_generic_error(self, request: Request, exc: Exception) -> JSONResponse:
        """处理通用异常"""
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "code": ResponseCode.INTERNAL_ERROR.code,
                "message": "系统内部错误",
                "data": None,
                "timestamp": int(time.time()),
                "path": str(request.url.path)
            }
        )
    
    async def _log_exception(self, request: Request, exc: Exception, process_time: float):
        """记录异常日志"""
        
        # 获取请求信息
        client_ip = request.client.host if request.client else "unknown"
        method = request.method
        url = str(request.url)
        
        # 构建日志信息
        log_data = {
            "method": method,
            "url": url,
            "client_ip": client_ip,
            "process_time": f"{process_time:.3f}s",
            "exception_type": type(exc).__name__,
            "exception_message": str(exc)
        }
        
        # 根据异常类型决定日志级别
        if isinstance(exc, (BusinessLogicError, ValidationError)):
            logger.info(f"业务异常: {log_data}")
        elif isinstance(exc, (AuthenticationError, AuthorizationError)):
            logger.warning(f"认证/授权异常: {log_data}")
        elif isinstance(exc, HTTPException) and exc.status_code < 500:
            logger.info(f"HTTP客户端错误: {log_data}")
        else:
            # 记录完整的堆栈跟踪
            logger.error(
                f"系统异常: {log_data}\n"
                f"堆栈跟踪:\n{traceback.format_exc()}"
            )
