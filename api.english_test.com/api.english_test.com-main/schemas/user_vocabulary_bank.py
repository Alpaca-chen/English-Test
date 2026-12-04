"""
Pydantic schemas: user_vocabulary_bank
"""

from pydantic import BaseModel, field_validator
from typing import Optional, List, Literal
from datetime import datetime

class UserVocabularyBankBase(BaseModel):
    """基础schema，用于创建和更新"""
    user_id: str = 'string'
    book_id: str = 'string'
    word_id: str = 'string'
    add_time: datetime = 'CURRENT_TIMESTAMP'
    mastery_level: int = 0
    error_count: int = 0
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'







class UserVocabularyBankCreate(BaseModel):
    """创建schema"""
    bank_id: str  # 非自增主键，创建时必须提供
    user_id: str = 'string'
    book_id: str = 'string'
    word_id: str = 'string'
    add_time: Optional[datetime] = None
    mastery_level: int = 0
    error_count: int = 0
    is_deleted: int = 0








class UserVocabularyBankUpdate(BaseModel):
    """更新schema - 所有字段都是可选的"""
    user_id: Optional[str] = None
    book_id: Optional[str] = None
    word_id: Optional[str] = None
    add_time: Optional[datetime] = None
    mastery_level: Optional[int] = None
    error_count: Optional[int] = None
    is_deleted: Optional[int] = None
    gmt_create: Optional[datetime] = None
    gmt_modified: Optional[datetime] = None

class UserVocabularyBankInDB(UserVocabularyBankBase):
    """数据库schema - 包含所有字段"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    bank_id: str = ''
    user_id: str = ''
    book_id: str = ''
    word_id: str = ''
    add_time: datetime = 'CURRENT_TIMESTAMP'
    mastery_level: int = 0
    error_count: int = 0
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'
    
    

class UserVocabularyBankResponse(UserVocabularyBankInDB):
    """响应schema"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    pass

# 添加兼容性别名，用于 __init__.py 导入
UserVocabularyBankSchema = UserVocabularyBankResponse

# 添加命名兼容性别名（用于下划线表名）
User_vocabulary_bankSchema = UserVocabularyBankResponse
User_vocabulary_bankCreate = UserVocabularyBankCreate
User_vocabulary_bankUpdate = UserVocabularyBankUpdate

# 添加兼容性别名
UserVocabularyBankSchema = UserVocabularyBankResponse