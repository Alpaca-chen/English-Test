"""
Pydantic schemas: study_plan
"""

from pydantic import BaseModel, field_validator
from typing import Optional, List, Literal
from datetime import datetime

class StudyPlanBase(BaseModel):
    """基础schema，用于创建和更新"""
    user_id: str = 'string'
    plan_name: str = 'string'
    book_id: str = 'string'
    word_count: int = 0
    daily_words: int = 0
    learned_words: int = 0
    is_active: int = 0
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    plan_status: int = 1
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'







class StudyPlanCreate(BaseModel):
    """创建schema"""
    plan_id: str  # 非自增主键，创建时必须提供
    user_id: str = 'string'
    plan_name: str = 'string'
    book_id: str = 'string'
    word_count: int = 0
    daily_words: int = 0
    learned_words: int = 0
    is_active: int = 0
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    plan_status: int = 1
    is_deleted: int = 0








class StudyPlanUpdate(BaseModel):
    """更新schema - 所有字段都是可选的"""
    user_id: Optional[str] = None
    plan_name: Optional[str] = None
    book_id: Optional[str] = None
    word_count: Optional[int] = None
    daily_words: Optional[int] = None
    learned_words: Optional[int] = None
    is_active: Optional[int] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    plan_status: Optional[int] = None
    is_deleted: Optional[int] = None
    gmt_create: Optional[datetime] = None
    gmt_modified: Optional[datetime] = None

class StudyPlanInDB(StudyPlanBase):
    """数据库schema - 包含所有字段"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    plan_id: str = ''
    user_id: str = ''
    plan_name: str = ''
    book_id: str = ''
    word_count: int = 0
    daily_words: int = 0
    learned_words: int = 0
    is_active: int = 0
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    plan_status: int = 1
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'
    
    

class StudyPlanResponse(StudyPlanInDB):
    """响应schema"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    pass

# 添加兼容性别名，用于 __init__.py 导入
StudyPlanSchema = StudyPlanResponse

# 添加命名兼容性别名（用于下划线表名）
Study_planSchema = StudyPlanResponse
Study_planCreate = StudyPlanCreate
Study_planUpdate = StudyPlanUpdate

# 添加兼容性别名
StudyPlanSchema = StudyPlanResponse