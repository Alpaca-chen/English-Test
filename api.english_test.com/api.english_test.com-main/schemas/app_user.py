"""
Pydantic schemas: app_user
"""

from pydantic import BaseModel, field_validator
from typing import Optional, List, Literal
from datetime import datetime

class AppUserBase(BaseModel):
    """基础schema，用于创建和更新"""
    nickname: str = 'string'
    avatar_url: Optional[str] = None
    gender: int = 0
    wx_openid: Optional[str] = None
    phone_number: Optional[str] = None
    total_learned_words: int = 0
    user_status: int = 1
    is_deleted: int = 0
    register_time: datetime = 'CURRENT_TIMESTAMP'
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'







class AppUserCreate(BaseModel):
    """创建schema"""
    user_id: str  # 非自增主键，创建时必须提供
    nickname: str = 'string'
    avatar_url: Optional[str] = None
    gender: int = 0
    wx_openid: Optional[str] = None
    phone_number: Optional[str] = None
    total_learned_words: int = 0
    user_status: int = 1
    is_deleted: int = 0
    register_time: datetime = 'CURRENT_TIMESTAMP'
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'








class AppUserUpdate(BaseModel):
    """更新schema - 所有字段都是可选的"""
    nickname: Optional[str] = None
    avatar_url: Optional[str] = None
    gender: Optional[int] = None
    wx_openid: Optional[str] = None
    phone_number: Optional[str] = None
    total_learned_words: Optional[int] = None
    user_status: Optional[int] = None
    is_deleted: Optional[int] = None
    register_time: Optional[datetime] = None
    gmt_create: Optional[datetime] = None
    gmt_modified: Optional[datetime] = None

class AppUserInDB(AppUserBase):
    """数据库schema - 包含所有字段"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    user_id: str = ''
    nickname: str = ''
    avatar_url: Optional[str] = None
    gender: int = 0
    wx_openid: Optional[str] = None
    phone_number: Optional[str] = None
    total_learned_words: int = 0
    user_status: int = 1
    is_deleted: int = 0
    register_time: datetime = 'CURRENT_TIMESTAMP'
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'
    
    

class AppUserResponse(AppUserInDB):
    """响应schema"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    pass

# 添加兼容性别名，用于 __init__.py 导入
AppUserSchema = AppUserResponse

# 添加命名兼容性别名（用于下划线表名）
App_userSchema = AppUserResponse
App_userCreate = AppUserCreate
App_userUpdate = AppUserUpdate

# 添加兼容性别名
AppUserSchema = AppUserResponse