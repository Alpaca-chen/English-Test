"""
SQLAlchemy模型: search_history
"""


from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy import func
from sqlalchemy.orm import relationship

from core.database import Base

class SearchHistory(Base):
    __tablename__ = "search_history"
    # 集合/枚举字段元数据
    _set_fields = []
    _enum_fields = []
    _json_fields = []
    
    search_id = Column(String(22), primary_key=True, nullable=False)
    user_id = Column(String(22), nullable=False)
    is_from_suggestion = Column(Integer, nullable=False, default=0)
    suggested_word_id = Column(String(22), default=None)
    search_result_count = Column(Integer, nullable=False, default=0)
    is_deleted = Column(Integer, nullable=False, default=0)
    gmt_create = Column(DateTime, nullable=False, server_default=func.now())
    gmt_modified = Column(DateTime, nullable=False, server_default=func.now())

# 添加命名兼容性别名（用于下划线表名）
Search_history = SearchHistory
