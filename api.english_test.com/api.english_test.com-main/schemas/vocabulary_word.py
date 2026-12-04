"""
Pydantic schemas: vocabulary_word
"""

from pydantic import BaseModel, field_validator
from typing import Optional, List, Literal
from datetime import datetime

class VocabularyWordBase(BaseModel):
    """基础schema，用于创建和更新"""
    book_id: str = 'string'
    english_word: str = 'string'
    phonetic_us: Optional[str] = None
    phonetic_uk: Optional[str] = None
    chinese_meaning: str = 'string'
    word_image: Optional[str] = None
    example_sentence: Optional[str] = None
    example_translation: Optional[str] = None
    word_type: Optional[str] = None
    word_root: Optional[str] = None
    english_derivative: Optional[str] = None
    study_count: int = 0
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'







class VocabularyWordCreate(BaseModel):
    """创建schema"""
    word_id: str  # 非自增主键，创建时必须提供
    book_id: str = 'string'
    english_word: str = 'string'
    phonetic_us: Optional[str] = None
    phonetic_uk: Optional[str] = None
    chinese_meaning: str = 'string'
    word_image: Optional[str] = None
    example_sentence: Optional[str] = None
    example_translation: Optional[str] = None
    word_type: Optional[str] = None
    word_root: Optional[str] = None
    english_derivative: Optional[str] = None
    study_count: int = 0
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'








class VocabularyWordUpdate(BaseModel):
    """更新schema - 所有字段都是可选的"""
    book_id: Optional[str] = None
    english_word: Optional[str] = None
    phonetic_us: Optional[str] = None
    phonetic_uk: Optional[str] = None
    chinese_meaning: Optional[str] = None
    word_image: Optional[str] = None
    example_sentence: Optional[str] = None
    example_translation: Optional[str] = None
    word_type: Optional[str] = None
    word_root: Optional[str] = None
    english_derivative: Optional[str] = None
    study_count: Optional[int] = None
    is_deleted: Optional[int] = None
    gmt_create: Optional[datetime] = None
    gmt_modified: Optional[datetime] = None

class VocabularyWordInDB(VocabularyWordBase):
    """数据库schema - 包含所有字段"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    word_id: str = ''
    book_id: str = ''
    english_word: str = ''
    phonetic_us: Optional[str] = None
    phonetic_uk: Optional[str] = None
    chinese_meaning: str = ''
    word_image: Optional[str] = None
    example_sentence: Optional[str] = None
    example_translation: Optional[str] = None
    word_type: Optional[str] = None
    word_root: Optional[str] = None
    english_derivative: Optional[str] = None
    study_count: int = 0
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'
    
    

class VocabularyWordResponse(VocabularyWordInDB):
    """响应schema"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    pass

# 添加兼容性别名，用于 __init__.py 导入
VocabularyWordSchema = VocabularyWordResponse

# 添加命名兼容性别名（用于下划线表名）
Vocabulary_wordSchema = VocabularyWordResponse
Vocabulary_wordCreate = VocabularyWordCreate
Vocabulary_wordUpdate = VocabularyWordUpdate

# 添加兼容性别名
VocabularyWordSchema = VocabularyWordResponse