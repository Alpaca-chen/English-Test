"""
应用配置
基于环境变量的配置管理
"""

from pydantic import  Field
from pydantic_settings import BaseSettings

from typing import List, Optional
from pathlib import Path
import os

from dotenv import load_dotenv
# 显式加载 .env 文件
load_dotenv()

class Settings(BaseSettings):
    """应用设置"""
    
    # 基本配置
    PROJECT_NAME: str = Field(default="FastAPI Project", alias="PROJECT_NAME")
    ENVIRONMENT: str = Field(default="development", alias="ENVIRONMENT")
    DEBUG: bool = Field(default=True, alias="DEBUG")
    HOST: str = Field(default="0.0.0.0", alias="HOST")
    PORT: int = Field(default=8000, alias="PORT")
    WORKERS: int = Field(default=1, alias="WORKERS")
    
    # API配置
    API_V1_STR: str = Field(default="/api/v1", alias="API_V1_STR")
    
    # 数据库配置
    DATABASE_URL: str = Field(alias="DATABASE_URL")
    DATABASE_ECHO: bool = Field(default=False, alias="DATABASE_ECHO")
    MAX_CONNECTIONS_COUNT: int = Field(default=10, alias="MAX_CONNECTIONS_COUNT")
    MIN_CONNECTIONS_COUNT: int = Field(default=1, alias="MIN_CONNECTIONS_COUNT")
    
    # 安全配置
    SECRET_KEY: str = Field(alias="SECRET_KEY")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30, alias="ACCESS_TOKEN_EXPIRE_MINUTES")
    REFRESH_TOKEN_EXPIRE_DAYS: int = Field(default=7, alias="REFRESH_TOKEN_EXPIRE_DAYS")
    ALGORITHM: str = Field(default="HS256", alias="ALGORITHM")
    
    # CORS配置
    CORS_ORIGINS: List[str] = Field(
        default=["*"],
        alias="CORS_ORIGINS"
    )
    
    # 缓存配置
    USE_REDIS_CACHE: bool = Field(default=False, alias="USE_REDIS_CACHE")
    REDIS_URL: str = Field(default="redis://localhost:6379/0", alias="REDIS_URL")
    CACHE_TTL: int = Field(default=3600, alias="CACHE_TTL")  # 1小时
    
    # 日志配置
    LOG_LEVEL: str = Field(default="INFO", alias="LOG_LEVEL")
    LOG_FILE: Optional[str] = Field(default=None, alias="LOG_FILE")
    LOG_FORMAT: str = Field(
        default="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        alias="LOG_FORMAT"
    )
    
    # 速率限制配置
    ENABLE_RATE_LIMIT: bool = Field(default=True, alias="ENABLE_RATE_LIMIT")
    RATE_LIMIT_CALLS: int = Field(default=100, alias="RATE_LIMIT_CALLS")
    RATE_LIMIT_PERIOD: int = Field(default=60, alias="RATE_LIMIT_PERIOD")  # 秒
    
    # 生产环境安全配置
    ALLOWED_HOSTS: List[str] = Field(default=["*"], alias="ALLOWED_HOSTS")
    
    # 文档认证配置
    DOCS_USERNAME: str = Field(default="admin", alias="DOCS_USERNAME")
    DOCS_PASSWORD: str = Field(default="admin123", alias="DOCS_PASSWORD")
    DOCS_AUTH_ENABLED: Optional[bool] = Field(default=None, alias="DOCS_AUTH_ENABLED")
    DOCS_SESSION_TIMEOUT: int = Field(default=3600, alias="DOCS_SESSION_TIMEOUT")  # 1小时
    
    class Config:
        env_file = "../../../../output/dist_20251211_125736/.env"
        env_file_encoding = "utf-8"
        case_sensitive = True
    
    @property
    def is_development(self) -> bool:
        """是否为开发环境"""
        return self.ENVIRONMENT == "development"
    
    @property
    def is_production(self) -> bool:
        """是否为生产环境"""
        return self.ENVIRONMENT == "production"
    
    @property
    def is_testing(self) -> bool:
        """是否为测试环境"""
        return self.ENVIRONMENT == "testing"
    
    @property  
    def database_url_with_driver(self) -> str:
        """获取包含正确驱动的数据库URL"""
        url = self.DATABASE_URL
        
        # 如果是MySQL URL但没有指定驱动，使用PyMySQL
        if "mysql://" in url and "+pymysql" not in url:
            url = url.replace("mysql://", "mysql+pymysql://")
        
        return url
    
    @property
    def docs_auth_enabled(self) -> bool:
        """是否启用文档认证
        
        自动检测逻辑:
        1. 如果显式设置了 DOCS_AUTH_ENABLED，使用该值
        2. 否则，根据环境自动检测：
           - 生产环境 (production): 启用认证
           - 开发环境 (development): 禁用认证
           - 测试环境 (testing): 禁用认证
           - 其他环境: 启用认证（安全优先）
        """
        if self.DOCS_AUTH_ENABLED is not None:
            return self.DOCS_AUTH_ENABLED
        
        # 自动检测：仅在开发和测试环境中禁用，其他环境启用
        return not (self.is_development or self.is_testing)
    
    @property
    def docs_credentials(self) -> dict:
        """获取文档认证凭据
        
        Returns:
            dict: 包含用户名和密码的字典
        """
        return {
            "username": self.DOCS_USERNAME,
            "password": self.DOCS_PASSWORD
        }
    
    def validate_docs_auth_config(self) -> bool:
        """验证文档认证配置是否有效
        
        Returns:
            bool: 配置是否有效
        """
        if not self.docs_auth_enabled:
            return True
            
        # 检查用户名和密码是否为空
        if not self.DOCS_USERNAME or not self.DOCS_PASSWORD:
            return False
            
        # 检查密码强度（至少6位）
        if len(self.DOCS_PASSWORD) < 6:
            return False
            
        return True


# 创建全局设置实例
settings = Settings()


def get_settings() -> Settings:
    """获取设置实例（依赖注入用）"""
    return settings
