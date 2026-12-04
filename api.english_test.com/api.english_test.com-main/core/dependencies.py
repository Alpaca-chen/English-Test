"""
依赖注入容器配置
提供FastAPI应用的全局依赖项管理
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from typing import Generator, Optional, Dict, Any
import logging
from functools import lru_cache

from .database import get_db
from .security import SecurityManager
from utils.custom_exceptions import AuthenticationError, AuthorizationError

logger = logging.getLogger(__name__)

# 安全认证方案
security_scheme = HTTPBearer(auto_error=False)


class DependencyContainer:
    """依赖注入容器"""
    
    def __init__(self):
        self._instances: Dict[str, Any] = {}
        self._security_manager = SecurityManager()
    
    def register_singleton(self, key: str, instance: Any):
        """注册单例依赖"""
        self._instances[key] = instance
        logger.info(f"注册单例依赖: {key}")
    
    def get_instance(self, key: str) -> Any:
        """获取依赖实例"""
        return self._instances.get(key)
    
    def clear(self):
        """清空容器"""
        self._instances.clear()
        logger.info("依赖容器已清空")


# 全局依赖容器
container = DependencyContainer()


@lru_cache()
def get_settings():
    """
    获取应用设置 - 单例模式
    
    Returns:
        Settings: 应用配置对象
    """
    from app.config import settings
    return settings


async def get_current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security_scheme),
    db: Session = Depends(get_db)
) -> Optional[Dict[str, Any]]:
    """
    获取当前认证用户
    
    Args:
        credentials: JWT令牌凭据
        db: 数据库会话
        
    Returns:
        Optional[Dict]: 用户信息字典或None
        
    Raises:
        AuthenticationError: 认证失败
    """
    if not credentials:
        return None
    
    try:
        # 验证JWT令牌
        user_info = container._security_manager.verify_jwt_token(credentials.credentials)
        
        if not user_info:
            raise AuthenticationError("无效的认证令牌")
        
        # 可以在这里添加用户存在性验证
        # user = db.query(User).filter(User.id == user_info["user_id"]).first()
        # if not user or not user.is_active:
        #     raise AuthenticationError("用户不存在或已禁用")
        
        return user_info
        
    except Exception as e:
        logger.warning(f"用户认证失败: {e}")
        raise AuthenticationError("认证失败")


async def require_authentication(
    current_user: Optional[Dict[str, Any]] = Depends(get_current_user)
) -> Dict[str, Any]:
    """
    要求用户认证的依赖
    
    Args:
        current_user: 当前用户信息
        
    Returns:
        Dict: 认证用户信息
        
    Raises:
        HTTPException: 401未认证
    """
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="需要认证访问",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return current_user


async def get_current_admin_user(
    current_user: Dict[str, Any] = Depends(require_authentication)
) -> Dict[str, Any]:
    """
    要求管理员权限的依赖
    
    Args:
        current_user: 当前认证用户
        
    Returns:
        Dict: 管理员用户信息
        
    Raises:
        HTTPException: 403权限不足
    """
    if current_user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="需要管理员权限"
        )
    
    return current_user


async def get_pagination_params(
    page: int = 1,
    size: int = 20,
    max_size: int = 100
) -> Dict[str, int]:
    """
    获取分页参数依赖
    
    Args:
        page: 页码(从1开始)
        size: 每页大小
        max_size: 最大每页大小
        
    Returns:
        Dict: 分页参数
        
    Raises:
        HTTPException: 参数无效
    """
    if page < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="页码必须大于0"
        )
    
    if size < 1 or size > max_size:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"每页大小必须在1到{max_size}之间"
        )
    
    return {
        "offset": (page - 1) * size,
        "limit": size,
        "page": page,
        "size": size
    }


def get_request_id() -> str:
    """
    获取请求ID依赖
    
    Returns:
        str: 唯一请求标识符
    """
    import uuid
    return str(uuid.uuid4())


class CommonDependencies:
    """常用依赖项集合"""
    
    @staticmethod
    def get_db_session() -> Generator[Session, None, None]:
        """获取数据库会话"""
        return get_db()
    
    @staticmethod
    def get_current_user_optional() -> Optional[Dict[str, Any]]:
        """获取当前用户(可选)"""
        return Depends(get_current_user)
    
    @staticmethod
    def require_auth() -> Dict[str, Any]:
        """要求认证"""
        return Depends(require_authentication)
    
    @staticmethod  
    def require_admin() -> Dict[str, Any]:
        """要求管理员权限"""
        return Depends(require_admin_role)
    
    @staticmethod
    def get_pagination() -> Dict[str, int]:
        """获取分页参数"""
        return Depends(get_pagination_params)


# 导出主要组件
__all__ = [
    "container",
    "get_settings",
    "get_current_user",
    "require_authentication", 
    "require_admin_role",
    "get_pagination_params",
    "get_request_id",
    "CommonDependencies"
]
