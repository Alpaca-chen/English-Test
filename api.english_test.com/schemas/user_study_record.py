"""
Pydantic schemas: user_study_record
"""

from pydantic import BaseModel, field_validator
from typing import Optional, List, Literal
from datetime import datetime

class UserStudyRecordBase(BaseModel):
    """基础schema，用于创建和更新"""
    user_id: str = 'string'
    plan_id: Optional[str] = None
    book_id: str = 'string'
    word_learn_count: int = 0
    study_date: datetime = '2025-01-01'
    study_type: int = 1
    study_result: int = 1
    is_mastered: int = 0
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'







class UserStudyRecordCreate(BaseModel):
    """创建schema"""
    record_id: str  # 非自增主键，创建时必须提供
    user_id: str = 'string'
    plan_id: Optional[str] = None
    book_id: str = 'string'
    word_learn_count: int = 0
    study_date: datetime = '2025-01-01'
    study_type: int = 1
    study_result: int = 1
    is_mastered: int = 0
    is_deleted: int = 0








class UserStudyRecordUpdate(BaseModel):
    """更新schema - 所有字段都是可选的"""
    user_id: Optional[str] = None
    plan_id: Optional[str] = None
    book_id: Optional[str] = None
    word_learn_count: Optional[int] = None
    study_date: Optional[datetime] = None
    study_type: Optional[int] = None
    study_result: Optional[int] = None
    is_mastered: Optional[int] = None
    is_deleted: Optional[int] = None
    gmt_create: Optional[datetime] = None
    gmt_modified: Optional[datetime] = None

class UserStudyRecordInDB(UserStudyRecordBase):
    """数据库schema - 包含所有字段"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    record_id: str = ''
    user_id: str = ''
    plan_id: Optional[str] = None
    book_id: str = ''
    word_learn_count: int = 0
    study_date: datetime = datetime.now()
    study_type: int = 1
    study_result: int = 1
    is_mastered: int = 0
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'
    
    

class UserStudyRecordResponse(UserStudyRecordInDB):
    """响应schema"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    pass

# 添加兼容性别名，用于 __init__.py 导入
UserStudyRecordSchema = UserStudyRecordResponse

# 添加命名兼容性别名（用于下划线表名）
User_study_recordSchema = UserStudyRecordResponse
User_study_recordCreate = UserStudyRecordCreate
User_study_recordUpdate = UserStudyRecordUpdate

# 添加兼容性别名
UserStudyRecordSchema = UserStudyRecordResponse