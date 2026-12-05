"""
SQLAlchemy模型: user_study_record
"""


from sqlalchemy import Column, Date, DateTime, Integer, String
from sqlalchemy import func
from sqlalchemy.orm import relationship

from core.database import Base

class UserStudyRecord(Base):
    __tablename__ = "user_study_record"
    # 集合/枚举字段元数据
    _set_fields = []
    _enum_fields = []
    _json_fields = []
    
    record_id = Column(String(22), primary_key=True, nullable=False)
    user_id = Column(String(22), nullable=False)
    plan_id = Column(String(22), default=None)
    book_id = Column(String(22), nullable=False)
    word_learn_count = Column(Integer, nullable=False)
    study_date = Column(Date, nullable=False)
    study_type = Column(Integer, nullable=False, default=1)
    study_result = Column(Integer, nullable=False, default=1)
    is_mastered = Column(Integer, nullable=False, default=0)
    is_deleted = Column(Integer, nullable=False, default=0)
    gmt_create = Column(DateTime, nullable=False, server_default=func.now())
    gmt_modified = Column(DateTime, nullable=False, server_default=func.now())

# 添加命名兼容性别名（用于下划线表名）
User_study_record = UserStudyRecord
