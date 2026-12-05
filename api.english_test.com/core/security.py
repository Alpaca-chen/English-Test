"""
安全工具模块
提供JWT认证、密码加密、权限验证等安全功能
"""

from jose import jwt, JWTError, ExpiredSignatureError
import bcrypt
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List
import secrets
import hashlib
import logging
from functools import wraps

logger = logging.getLogger(__name__)

# 默认配置 - 生产环境应从配置文件读取
DEFAULT_SECRET_KEY = "your-secret-key-change-in-production"
DEFAULT_ALGORITHM = "HS256"
DEFAULT_ACCESS_TOKEN_EXPIRE_MINUTES = 30
DEFAULT_REFRESH_TOKEN_EXPIRE_DAYS = 7


class SecurityManager:
    """安全管理器"""
    
    def __init__(
        self,
        secret_key: str = DEFAULT_SECRET_KEY,
        algorithm: str = DEFAULT_ALGORITHM,
        access_token_expire_minutes: int = DEFAULT_ACCESS_TOKEN_EXPIRE_MINUTES,
        refresh_token_expire_days: int = DEFAULT_REFRESH_TOKEN_EXPIRE_DAYS
    ):
        self.secret_key = secret_key
        self.algorithm = algorithm
        self.access_token_expire_minutes = access_token_expire_minutes
        self.refresh_token_expire_days = refresh_token_expire_days
    
    def hash_password(self, password: str) -> str:
        """
        对密码进行哈希加密
        
        Args:
            password: 原始密码
            
        Returns:
            str: 加密后的密码哈希
        """
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """
        验证密码
        
        Args:
            plain_password: 原始密码
            hashed_password: 已加密的密码哈希
            
        Returns:
            bool: 密码是否正确
        """
        try:
            return bcrypt.checkpw(
                plain_password.encode('utf-8'),
                hashed_password.encode('utf-8')
            )
        except Exception as e:
            logger.warning(f"密码验证异常: {e}")
            return False
    
    def create_access_token(
        self,
        data: Dict[str, Any],
        expires_delta: Optional[timedelta] = None
    ) -> str:
        """
        创建JWT访问令牌
        
        Args:
            data: 要编码的数据
            expires_delta: 过期时间增量
            
        Returns:
            str: JWT令牌
        """
        to_encode = data.copy()
        
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=self.access_token_expire_minutes)
        
        to_encode.update({
            "exp": expire,
            "iat": datetime.utcnow(),
            "type": "access"
        })
        
        try:
            encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
            return encoded_jwt
        except Exception as e:
            logger.error(f"JWT令牌创建失败: {e}")
            raise
    
    def create_refresh_token(self, data: Dict[str, Any]) -> str:
        """
        创建JWT刷新令牌
        
        Args:
            data: 要编码的数据
            
        Returns:
            str: JWT刷新令牌
        """
        to_encode = data.copy()
        expire = datetime.utcnow() + timedelta(days=self.refresh_token_expire_days)
        
        to_encode.update({
            "exp": expire,
            "iat": datetime.utcnow(),
            "type": "refresh"
        })
        
        try:
            encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
            return encoded_jwt
        except Exception as e:
            logger.error(f"刷新令牌创建失败: {e}")
            raise
    
    def verify_jwt_token(self, token: str) -> Optional[Dict[str, Any]]:
        """
        验证JWT令牌
        
        Args:
            token: JWT令牌
            
        Returns:
            Optional[Dict]: 解码后的数据或None
        """
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            
            # 检查令牌类型
            token_type = payload.get("type", "access")
            if token_type not in ["access", "refresh"]:
                logger.warning(f"无效的令牌类型: {token_type}")
                return None
            
            # 移除内部字段
            payload.pop("exp", None)
            payload.pop("iat", None)
            payload.pop("type", None)
            
            return payload
            
        except ExpiredSignatureError:
            logger.warning("JWT令牌已过期")
            return None
        except JWTError as e:
            logger.warning(f"JWT令牌验证失败: {e}")
            return None
        except Exception as e:
            logger.error(f"令牌验证异常: {e}")
            return None
    
    def generate_secure_random_string(self, length: int = 32) -> str:
        """
        生成安全的随机字符串
        
        Args:
            length: 字符串长度
            
        Returns:
            str: 随机字符串
        """
        return secrets.token_urlsafe(length)
    
    def generate_api_key(self, prefix: str = "api") -> str:
        """
        生成API密钥
        
        Args:
            prefix: 密钥前缀
            
        Returns:
            str: API密钥
        """
        random_part = self.generate_secure_random_string(32)
        return f"{prefix}_{random_part}"
    
    def hash_api_key(self, api_key: str) -> str:
        """
        对API密钥进行哈希
        
        Args:
            api_key: API密钥
            
        Returns:
            str: 哈希后的密钥
        """
        return hashlib.sha256(api_key.encode()).hexdigest()

    def encrypt(self, data: str) -> str:
        """
        AES-256-CBC加密数据
        
        Args:
            data: 要加密的原始字符串
            
        Returns:
            str: 加密后的base64字符串
        """
        try:
            # 创建加密器
            cipher = Cipher(
                algorithms.AES(self.aes_key),
                modes.CBC(self.iv),
                backend=self.backend
            )
            encryptor = cipher.encryptor()
            
            # 对数据进行填充并加密
            padder = padding.PKCS7(128).padder()
            padded_data = padder.update(data.encode()) + padder.finalize()
            encrypted_data = encryptor.update(padded_data) + encryptor.finalize()
            
            # 返回base64编码的加密结果
            return base64.b64encode(encrypted_data).decode('utf-8')
        except Exception as e:
            logger.error(f"AES加密失败: {e}")
            raise
    
    def decrypt(self, encrypted_data: str) -> str:
        """
        AES-256-CBC解密数据
        
        Args:
            encrypted_data: 加密后的base64字符串
            
        Returns:
            str: 解密后的原始字符串
        """
        try:
            # 解码base64数据
            decoded_data = base64.b64decode(encrypted_data.encode('utf-8'))
            
            # 创建解密器
            cipher = Cipher(
                algorithms.AES(self.aes_key),
                modes.CBC(self.iv),
                backend=self.backend
            )
            decryptor = cipher.decryptor()
            
            # 解密并去除填充
            decrypted_padded = decryptor.update(decoded_data) + decryptor.finalize()
            unpadder = padding.PKCS7(128).unpadder()
            decrypted_data = unpadder.update(decrypted_padded) + unpadder.finalize()
            
            return decrypted_data.decode('utf-8')
        except Exception as e:
            logger.error(f"AES解密失败: {e}")
            raise

class PermissionChecker:
    """权限检查器"""
    
    @staticmethod
    def has_permission(user_permissions: List[str], required_permission: str) -> bool:
        """
        检查用户是否具有指定权限
        
        Args:
            user_permissions: 用户权限列表
            required_permission: 需要的权限
            
        Returns:
            bool: 是否具有权限
        """
        return required_permission in user_permissions
    
    @staticmethod
    def has_any_permission(user_permissions: List[str], required_permissions: List[str]) -> bool:
        """
        检查用户是否具有任意一个指定权限
        
        Args:
            user_permissions: 用户权限列表
            required_permissions: 需要的权限列表
            
        Returns:
            bool: 是否具有任意权限
        """
        return any(perm in user_permissions for perm in required_permissions)
    
    @staticmethod
    def has_all_permissions(user_permissions: List[str], required_permissions: List[str]) -> bool:
        """
        检查用户是否具有所有指定权限
        
        Args:
            user_permissions: 用户权限列表
            required_permissions: 需要的权限列表
            
        Returns:
            bool: 是否具有所有权限
        """
        return all(perm in user_permissions for perm in required_permissions)


def require_permissions(permissions: List[str]):
    """
    权限验证装饰器
    
    Args:
        permissions: 需要的权限列表
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # 这里应该从请求上下文获取用户权限
            # 具体实现取决于应用架构
            user_permissions = kwargs.get('user_permissions', [])
            
            if not PermissionChecker.has_all_permissions(user_permissions, permissions):
                raise Exception("权限不足")
            
            return func(*args, **kwargs)
        return wrapper
    return decorator





# 创建默认安全管理器实例
default_security_manager = SecurityManager()

# 导出主要组件
__all__ = [
    "SecurityManager",
    "PermissionChecker",
    "require_permissions",
    "default_security_manager"
]
