"""
Pydantic schemas: search_suggestion_log
"""

from pydantic import BaseModel, field_validator
from typing import Optional, List, Literal
from datetime import datetime

class SearchSuggestionLogBase(BaseModel):
    """基础schema，用于创建和更新"""
    user_id: str = 'string'
    word_id: str = 'string'
    input_keyword: str = 'string'
    suggested_word: str = 'string'
    suggestion_rank: int = 0
    is_clicked: int = 0
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'







class SearchSuggestionLogCreate(BaseModel):
    """创建schema"""
    log_id: str  # 非自增主键，创建时必须提供
    user_id: str = 'string'
    word_id: str = 'string'
    input_keyword: str = 'string'
    suggested_word: str = 'string'
    suggestion_rank: int = 0
    is_clicked: int = 0
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'








class SearchSuggestionLogUpdate(BaseModel):
    """更新schema - 所有字段都是可选的"""
    user_id: Optional[str] = None
    word_id: Optional[str] = None
    input_keyword: Optional[str] = None
    suggested_word: Optional[str] = None
    suggestion_rank: Optional[int] = None
    is_clicked: Optional[int] = None
    is_deleted: Optional[int] = None
    gmt_create: Optional[datetime] = None
    gmt_modified: Optional[datetime] = None

class SearchSuggestionLogInDB(SearchSuggestionLogBase):
    """数据库schema - 包含所有字段"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    log_id: str = ''
    user_id: str = ''
    word_id: str = ''
    input_keyword: str = ''
    suggested_word: str = ''
    suggestion_rank: int = 0
    is_clicked: int = 0
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'
    
    

class SearchSuggestionLogResponse(SearchSuggestionLogInDB):
    """响应schema"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    pass

# 添加兼容性别名，用于 __init__.py 导入
SearchSuggestionLogSchema = SearchSuggestionLogResponse

# 添加命名兼容性别名（用于下划线表名）
Search_suggestion_logSchema = SearchSuggestionLogResponse
Search_suggestion_logCreate = SearchSuggestionLogCreate
Search_suggestion_logUpdate = SearchSuggestionLogUpdate

# 添加兼容性别名
SearchSuggestionLogSchema = SearchSuggestionLogResponse