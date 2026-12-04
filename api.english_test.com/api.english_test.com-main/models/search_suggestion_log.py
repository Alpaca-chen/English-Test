"""
SQLAlchemy模型: search_suggestion_log
"""


from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy import func
from sqlalchemy.orm import relationship

from core.database import Base

class SearchSuggestionLog(Base):
    __tablename__ = "search_suggestion_log"
    # 集合/枚举字段元数据
    _set_fields = []
    _enum_fields = []
    _json_fields = []
    
    log_id = Column(String(22), primary_key=True, nullable=False)
    user_id = Column(String(22), nullable=False)
    word_id = Column(String(22), nullable=False)
    input_keyword = Column(String(100), nullable=False)
    suggested_word = Column(String(100), nullable=False)
    suggestion_rank = Column(Integer, nullable=False, default=0)
    is_clicked = Column(Integer, nullable=False, default=0)
    is_deleted = Column(Integer, nullable=False, default=0)
    gmt_create = Column(DateTime, nullable=False, server_default=func.now())
    gmt_modified = Column(DateTime, nullable=False, server_default=func.now())

# 添加命名兼容性别名（用于下划线表名）
Search_suggestion_log = SearchSuggestionLog
