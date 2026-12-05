"""
SQLAlchemy模型: study_plan
"""


from sqlalchemy import Column, Date, DateTime, Integer, String
from sqlalchemy import func
from sqlalchemy.orm import relationship

from core.database import Base

class StudyPlan(Base):
    __tablename__ = "study_plan"
    # 集合/枚举字段元数据
    _set_fields = []
    _enum_fields = []
    _json_fields = []
    
    plan_id = Column(String(22), primary_key=True, nullable=False)
    user_id = Column(String(22), nullable=False)
    plan_name = Column(String(100), nullable=False)
    book_id = Column(String(22), nullable=False)
    word_count = Column(Integer, nullable=False, default=0)
    daily_words = Column(Integer, nullable=False, default=0)
    learned_words = Column(Integer, nullable=False, default=0)
    is_active = Column(Integer, nullable=False, default=0)
    start_date = Column(Date, default=None)
    end_date = Column(Date, default=None)
    plan_status = Column(Integer, nullable=False, default=1)
    is_deleted = Column(Integer, nullable=False, default=0)
    gmt_create = Column(DateTime, nullable=False, server_default=func.now())
    gmt_modified = Column(DateTime, nullable=False, server_default=func.now())

# 添加命名兼容性别名（用于下划线表名）
Study_plan = StudyPlan
