"""
Pydantic schemas: user_daily_statistics
"""

from pydantic import BaseModel, field_validator
from typing import Optional, List, Literal
from datetime import datetime

class UserDailyStatisticsBase(BaseModel):
    """基础schema，用于创建和更新"""
    user_id: str = 'string'
    stat_date: datetime = '2025-01-01'
    new_learned_words: int = 0
    tested_words: int = 0
    correct_count: int = 0
    error_count: int = 0
    book_id: str = 'string'
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'







class UserDailyStatisticsCreate(BaseModel):
    """创建schema"""
    stat_id: str  # 非自增主键，创建时必须提供
    user_id: str = 'string'
    stat_date: datetime = '2025-01-01'
    new_learned_words: int = 0
    tested_words: int = 0
    correct_count: int = 0
    error_count: int = 0
    book_id: str = 'string'
    is_deleted: int = 0








class UserDailyStatisticsUpdate(BaseModel):
    """更新schema - 所有字段都是可选的"""
    user_id: Optional[str] = None
    stat_date: Optional[datetime] = None
    new_learned_words: Optional[int] = None
    tested_words: Optional[int] = None
    correct_count: Optional[int] = None
    error_count: Optional[int] = None
    book_id: Optional[str] = None
    is_deleted: Optional[int] = None
    gmt_create: Optional[datetime] = None
    gmt_modified: Optional[datetime] = None

class UserDailyStatisticsInDB(UserDailyStatisticsBase):
    """数据库schema - 包含所有字段"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    stat_id: str = ''
    user_id: str = ''
    stat_date: datetime = datetime.now()
    new_learned_words: int = 0
    tested_words: int = 0
    correct_count: int = 0
    error_count: int = 0
    book_id: str = ''
    is_deleted: int = 0
    gmt_create: datetime = 'CURRENT_TIMESTAMP'
    gmt_modified: datetime = 'CURRENT_TIMESTAMP'
    
    

class UserDailyStatisticsResponse(UserDailyStatisticsInDB):
    """响应schema"""
    model_config = {
        'from_attributes': True,
        'ser_json_bytes': 'base64'
    }
    pass

# 添加兼容性别名，用于 __init__.py 导入
UserDailyStatisticsSchema = UserDailyStatisticsResponse

# 添加命名兼容性别名（用于下划线表名）
User_daily_statisticsSchema = UserDailyStatisticsResponse
User_daily_statisticsCreate = UserDailyStatisticsCreate
User_daily_statisticsUpdate = UserDailyStatisticsUpdate

# 添加兼容性别名
UserDailyStatisticsSchema = UserDailyStatisticsResponse