"""
自定义异常体系
定义应用中使用的所有自定义异常类
"""

from typing import Optional, Dict, Any
from fastapi import HTTPException, status


class BaseCustomException(Exception):
    """自定义异常基类"""
    
    def __init__(
        self,
        message: str,
        error_code: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None
    ):
        self.message = message
        self.error_code = error_code or self.__class__.__name__
        self.details = details or {}
        super().__init__(self.message)
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        return {
            "error_code": self.error_code,
            "message": self.message,
            "details": self.details
        }


# ========== 认证授权异常 ==========

class AuthenticationError(BaseCustomException):
    """认证失败异常"""
    pass


class AuthorizationError(BaseCustomException):
    """授权失败异常"""
    pass


class InvalidCredentialsError(AuthenticationError):
    """无效凭据异常"""
    pass


class TokenExpiredError(AuthenticationError):
    """令牌过期异常"""
    pass


class InvalidTokenError(AuthenticationError):
    """无效令牌异常"""
    pass


class PermissionDeniedError(AuthorizationError):
    """权限拒绝异常"""
    pass


# ========== 业务逻辑异常 ==========

class BusinessLogicError(BaseCustomException):
    """业务逻辑异常基类"""
    pass


class ValidationError(BusinessLogicError):
    """数据验证异常"""
    pass


class NotFoundError(BusinessLogicError):
    """资源不存在异常"""
    pass


class ResourceNotFoundError(BusinessLogicError):
    """资源未找到异常（别名）"""
    pass


class ConflictError(BusinessLogicError):
    """资源冲突异常"""
    pass


class DuplicateError(ConflictError):
    """重复资源异常"""
    pass


class ServiceError(BusinessLogicError):
    """服务层异常"""
    pass


class ExternalServiceError(ServiceError):
    """外部服务异常"""
    pass


# ========== 数据库异常 ==========

class DatabaseError(BaseCustomException):
    """数据库异常基类"""
    pass


class ConnectionError(DatabaseError):
    """数据库连接异常"""
    pass


class IntegrityError(DatabaseError):
    """数据完整性异常"""
    pass


class TransactionError(DatabaseError):
    """事务异常"""
    pass


# ========== 文件处理异常 ==========

class FileError(BaseCustomException):
    """文件处理异常基类"""
    pass


class FileNotFoundError(FileError):
    """文件不存在异常"""
    pass


class FileUploadError(FileError):
    """文件上传异常"""
    pass


class FileValidationError(FileError):
    """文件验证异常"""
    pass


class FileSizeError(FileValidationError):
    """文件大小异常"""
    pass


class FileTypeError(FileValidationError):
    """文件类型异常"""
    pass


# ========== 网络和API异常 ==========

class APIError(BaseCustomException):
    """API异常基类"""
    pass


class RateLimitError(APIError):
    """速率限制异常"""
    pass


# 别名兼容性
RateLimitException = RateLimitError


class RequestTimeoutError(APIError):
    """请求超时异常"""
    pass


class InvalidRequestError(APIError):
    """无效请求异常"""
    pass


# ========== 配置异常 ==========

class ConfigurationError(BaseCustomException):
    """配置异常"""
    pass


class MissingConfigError(ConfigurationError):
    """缺少配置异常"""
    pass


class InvalidConfigError(ConfigurationError):
    """无效配置异常"""
    pass


# ========== HTTP异常映射 ==========

def map_to_http_exception(exc: BaseCustomException) -> HTTPException:
    """
    将自定义异常映射为HTTP异常
    
    Args:
        exc: 自定义异常实例
        
    Returns:
        HTTPException: 对应的HTTP异常
    """
    # 认证异常 -> 401
    if isinstance(exc, (AuthenticationError, TokenExpiredError, InvalidTokenError)):
        return HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=exc.to_dict(),
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    # 授权异常 -> 403
    elif isinstance(exc, (AuthorizationError, PermissionDeniedError)):
        return HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=exc.to_dict()
        )
    
    # 资源不存在 -> 404
    elif isinstance(exc, (NotFoundError, ResourceNotFoundError)):
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=exc.to_dict()
        )
    
    # 冲突异常 -> 409
    elif isinstance(exc, (ConflictError, DuplicateError)):
        return HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=exc.to_dict()
        )
    
    # 验证异常 -> 422
    elif isinstance(exc, ValidationError):
        return HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=exc.to_dict()
        )
    
    # 速率限制 -> 429
    elif isinstance(exc, RateLimitError):
        return HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=exc.to_dict()
        )
    
    # 其他异常 -> 500
    else:
        return HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=exc.to_dict()
        )


# ========== 异常工厂 ==========

class ExceptionFactory:
    """异常工厂类"""
    
    @staticmethod
    def create_validation_error(field: str, message: str) -> ValidationError:
        """创建验证异常"""
        return ValidationError(
            message=f"字段验证失败: {field}",
            details={"field": field, "validation_message": message}
        )
    
    @staticmethod
    def create_not_found_error(resource: str, identifier: Any) -> NotFoundError:
        """创建资源不存在异常"""
        return NotFoundError(
            message=f"{resource}不存在",
            details={"resource": resource, "identifier": str(identifier)}
        )
    
    @staticmethod
    def create_duplicate_error(resource: str, field: str, value: Any) -> DuplicateError:
        """创建重复资源异常"""
        return DuplicateError(
            message=f"{resource}已存在",
            details={"resource": resource, "field": field, "value": str(value)}
        )
    
    @staticmethod
    def create_permission_denied_error(action: str, resource: str) -> PermissionDeniedError:
        """创建权限拒绝异常"""
        return PermissionDeniedError(
            message=f"无权限执行操作: {action}",
            details={"action": action, "resource": resource}
        )


# ========== 异常处理装饰器 ==========

from functools import wraps
from typing import Callable, Type, Union
import logging

logger = logging.getLogger(__name__)


def handle_exceptions(
    *exception_types: Type[Exception],
    default_message: str = "操作失败",
    log_error: bool = True
):
    """
    异常处理装饰器
    
    Args:
        exception_types: 要处理的异常类型
        default_message: 默认错误消息
        log_error: 是否记录错误日志
    """
    def decorator(func: Callable):
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            try:
                return await func(*args, **kwargs)
            except exception_types as e:
                if log_error:
                    logger.error(f"函数 {func.__name__} 执行异常: {e}")
                
                if isinstance(e, BaseCustomException):
                    raise e
                else:
                    raise ServiceError(
                        message=default_message,
                        details={"original_error": str(e)}
                    )
        
        @wraps(func)
        def sync_wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except exception_types as e:
                if log_error:
                    logger.error(f"函数 {func.__name__} 执行异常: {e}")
                
                if isinstance(e, BaseCustomException):
                    raise e
                else:
                    raise ServiceError(
                        message=default_message,
                        details={"original_error": str(e)}
                    )
        
        # 根据函数类型返回对应的包装器
        import asyncio
        if asyncio.iscoroutinefunction(func):
            return async_wrapper
        else:
            return sync_wrapper
    
    return decorator


# 导出主要组件
__all__ = [
    # 基础异常
    "BaseCustomException",
    
    # 认证授权异常
    "AuthenticationError",
    "AuthorizationError", 
    "InvalidCredentialsError",
    "TokenExpiredError",
    "InvalidTokenError",
    "PermissionDeniedError",
    
    # 业务逻辑异常
    "BusinessLogicError",
    "ValidationError",
    "NotFoundError",
    "ResourceNotFoundError",
    "ConflictError",
    "DuplicateError",
    "ServiceError",
    "ExternalServiceError",
    
    # 数据库异常
    "DatabaseError",
    "ConnectionError",
    "IntegrityError",
    "TransactionError",
    
    # 文件处理异常
    "FileError",
    "FileNotFoundError",
    "FileUploadError",
    "FileValidationError",
    "FileSizeError",
    "FileTypeError",
    
    # 网络和API异常
    "APIError",
    "RateLimitError",
    "RequestTimeoutError",
    "InvalidRequestError",
    
    # 配置异常
    "ConfigurationError",
    "MissingConfigError",
    "InvalidConfigError",
    
    # 工具函数
    "map_to_http_exception",
    "ExceptionFactory",
    "handle_exceptions"
]
