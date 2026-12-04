"""
Pydantic schemas: vocabulary_book
"""

from pydantic import BaseModel, field_validator
from typing import Optional, List, Literal
from datetime import datetime

class VocabularyBookBase(BaseModel):
    """基础schema，用于创建和更新"""
    book_name: str = 'string'
    cover_image: Optional[str] = None
    word_count: int = 0
    study_count: int = 0
    status: int = 1
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'







class VocabularyBookCreate(BaseModel):
    """创建schema"""
    book_id: str  # 非自增主键，创建时必须提供
    book_name: str = 'string'
    cover_image: Optional[str] = None
    word_count: int = 0
    study_count: int = 0
    status: int = 1
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'








class VocabularyBookUpdate(BaseModel):
    """更新schema - 所有字段都是可选的"""
    book_name: Optional[str] = None
    cover_image: Optional[str] = None
    word_count: Optional[int] = None
    study_count: Optional[int] = None
    status: Optional[int] = None
    is_deleted: Optional[int] = None
    gmt_create: Optional[datetime] = None
    gmt_modified: Optional[datetime] = None

class VocabularyBookInDB(VocabularyBookBase):
    """数据库schema - 包含所有字段"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    book_id: str = ''
    book_name: str = ''
    cover_image: Optional[str] = None
    word_count: int = 0
    study_count: int = 0
    status: int = 1
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'
    
    

class VocabularyBookResponse(VocabularyBookInDB):
    """响应schema"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    pass

# 添加兼容性别名，用于 __init__.py 导入
VocabularyBookSchema = VocabularyBookResponse

# 添加命名兼容性别名（用于下划线表名）
Vocabulary_bookSchema = VocabularyBookResponse
Vocabulary_bookCreate = VocabularyBookCreate
Vocabulary_bookUpdate = VocabularyBookUpdate

# 添加兼容性别名
VocabularyBookSchema = VocabularyBookResponse