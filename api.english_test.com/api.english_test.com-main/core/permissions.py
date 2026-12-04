"""
基于用户的权限配置系统
"""

from typing import Optional
from fastapi import HTTPException

def check_user_permission(user_id: int, resource: str, action: str) -> bool:
    """检查用户权限"""
    # 实现用户级权限检查逻辑
    return True

def require_owner_or_admin(user_id: int, resource_owner_id: int) -> bool:
    """要求资源所有者或管理员权限"""
    return user_id == resource_owner_id or is_admin(user_id)

def is_admin(user_id: int) -> bool:
    """检查是否为管理员"""
    # 实现管理员检查逻辑
    return False
