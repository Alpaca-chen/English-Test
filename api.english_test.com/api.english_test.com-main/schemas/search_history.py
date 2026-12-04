"""
Pydantic schemas: search_history
"""

from pydantic import BaseModel, field_validator
from typing import Optional, List, Literal
from datetime import datetime

class SearchHistoryBase(BaseModel):
    """基础schema，用于创建和更新"""
    user_id: str = 'string'
    is_from_suggestion: int = 0
    suggested_word_id: Optional[str] = None
    search_result_count: int = 0
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'







class SearchHistoryCreate(BaseModel):
    """创建schema"""
    search_id: str  # 非自增主键，创建时必须提供
    user_id: str = 'string'
    is_from_suggestion: int = 0
    suggested_word_id: Optional[str] = None
    search_result_count: int = 0
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'








class SearchHistoryUpdate(BaseModel):
    """更新schema - 所有字段都是可选的"""
    user_id: Optional[str] = None
    is_from_suggestion: Optional[int] = None
    suggested_word_id: Optional[str] = None
    search_result_count: Optional[int] = None
    is_deleted: Optional[int] = None
    gmt_create: Optional[datetime] = None
    gmt_modified: Optional[datetime] = None

class SearchHistoryInDB(SearchHistoryBase):
    """数据库schema - 包含所有字段"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    search_id: str = ''
    user_id: str = ''
    is_from_suggestion: int = 0
    suggested_word_id: Optional[str] = None
    search_result_count: int = 0
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'
    
    

class SearchHistoryResponse(SearchHistoryInDB):
    """响应schema"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    pass

# 添加兼容性别名，用于 __init__.py 导入
SearchHistorySchema = SearchHistoryResponse

# 添加命名兼容性别名（用于下划线表名）
Search_historySchema = SearchHistoryResponse
Search_historyCreate = SearchHistoryCreate
Search_historyUpdate = SearchHistoryUpdate

# 添加兼容性别名
SearchHistorySchema = SearchHistoryResponse