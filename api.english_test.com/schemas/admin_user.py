"""
Pydantic schemas: admin_user
"""

from pydantic import BaseModel, field_validator
from typing import Optional, List, Literal
from datetime import datetime

class AdminUserBase(BaseModel):
    """基础schema，用于创建和更新"""
    username: str = 'string'
    password_hash: str = 'string'
    real_name: Optional[str] = None
    status: int = 1
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'







class AdminUserCreate(BaseModel):
    """创建schema"""
    admin_id: str  # 非自增主键，创建时必须提供
    username: str = 'string'
    password_hash: str = 'string'
    real_name: Optional[str] = None
    status: int = 1
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'








class AdminUserUpdate(BaseModel):
    """更新schema - 所有字段都是可选的"""
    username: Optional[str] = None
    password_hash: Optional[str] = None
    real_name: Optional[str] = None
    status: Optional[int] = None
    is_deleted: Optional[int] = None
    gmt_create: Optional[datetime] = None
    gmt_modified: Optional[datetime] = None

class AdminUserInDB(AdminUserBase):
    """数据库schema - 包含所有字段"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    admin_id: str = ''
    username: str = ''
    password_hash: str = ''
    real_name: Optional[str] = None
    status: int = 1
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'
    
    

class AdminUserResponse(AdminUserInDB):
    """响应schema"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    pass

# 添加兼容性别名，用于 __init__.py 导入
AdminUserSchema = AdminUserResponse

# 添加命名兼容性别名（用于下划线表名）
Admin_userSchema = AdminUserResponse
Admin_userCreate = AdminUserCreate
Admin_userUpdate = AdminUserUpdate

# 添加兼容性别名
AdminUserSchema = AdminUserResponse