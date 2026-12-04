"""
SQLAlchemy模型: user_daily_statistics
"""


from sqlalchemy import Column, Date, DateTime, Integer, String
from sqlalchemy import func
from sqlalchemy.orm import relationship

from core.database import Base

class UserDailyStatistics(Base):
    __tablename__ = "user_daily_statistics"
    # 集合/枚举字段元数据
    _set_fields = []
    _enum_fields = []
    _json_fields = []
    
    stat_id = Column(String(22), primary_key=True, nullable=False)
    user_id = Column(String(22), nullable=False)
    stat_date = Column(Date, nullable=False)
    new_learned_words = Column(Integer, nullable=False, default=0)
    tested_words = Column(Integer, nullable=False, default=0)
    correct_count = Column(Integer, nullable=False, default=0)
    error_count = Column(Integer, nullable=False, default=0)
    book_id = Column(String(22), nullable=False)
    is_deleted = Column(Integer, nullable=False, default=0)
    gmt_create = Column(DateTime, nullable=False, server_default=func.now())
    gmt_modified = Column(DateTime, nullable=False, server_default=func.now())

# 添加命名兼容性别名（用于下划线表名）
User_daily_statistics = UserDailyStatistics
