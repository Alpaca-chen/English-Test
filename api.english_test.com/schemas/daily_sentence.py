"""
Pydantic schemas: daily_sentence
"""

from pydantic import BaseModel, field_validator
from typing import Optional, List, Literal
from datetime import datetime

class DailySentenceBase(BaseModel):
    """基础schema，用于创建和更新"""
    english_text: str = 'string'
    chinese_translation: str = 'string'
    sentence_date: datetime = '2025-01-01'
    is_published: int = 1
    is_deleted: int = 0
    create_time: datetime = 'CURRENT_TIMESTAMP'
    update_time: datetime = 'CURRENT_TIMESTAMP'







class DailySentenceCreate(BaseModel):
    """创建schema"""
    sentence_id: str  # 非自增主键，创建时必须提供
    english_text: str = 'string'
    chinese_translation: str = 'string'
    sentence_date: datetime = '2025-01-01'
    is_published: int = 1
    is_deleted: int = 0
    create_time: datetime = 'CURRENT_TIMESTAMP'
    update_time: datetime = 'CURRENT_TIMESTAMP'








class DailySentenceUpdate(BaseModel):
    """更新schema - 所有字段都是可选的"""
    english_text: Optional[str] = None
    chinese_translation: Optional[str] = None
    sentence_date: Optional[datetime] = None
    is_published: Optional[int] = None
    is_deleted: Optional[int] = None
    create_time: Optional[datetime] = None
    update_time: Optional[datetime] = None

class DailySentenceInDB(DailySentenceBase):
    """数据库schema - 包含所有字段"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    sentence_id: str = ''
    english_text: str = ''
    chinese_translation: str = ''
    sentence_date: datetime = datetime.now()
    is_published: int = 1
    is_deleted: int = 0
    create_time: datetime = 'CURRENT_TIMESTAMP'
    update_time: datetime = 'CURRENT_TIMESTAMP'
    
    

class DailySentenceResponse(DailySentenceInDB):
    """响应schema"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    pass

# 添加兼容性别名，用于 __init__.py 导入
DailySentenceSchema = DailySentenceResponse

# 添加命名兼容性别名（用于下划线表名）
Daily_sentenceSchema = DailySentenceResponse
Daily_sentenceCreate = DailySentenceCreate
Daily_sentenceUpdate = DailySentenceUpdate

# 添加兼容性别名
DailySentenceSchema = DailySentenceResponse