"""
SQLAlchemy模型: user_vocabulary_bank
"""


from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy import func
from sqlalchemy.orm import relationship

from core.database import Base

class UserVocabularyBank(Base):
    __tablename__ = "user_vocabulary_bank"
    # 集合/枚举字段元数据
    _set_fields = []
    _enum_fields = []
    _json_fields = []
    
    bank_id = Column(String(22), primary_key=True, nullable=False)
    user_id = Column(String(22), nullable=False)
    book_id = Column(String(22), nullable=False)
    word_id = Column(String(22), nullable=False)
    add_time = Column(DateTime, nullable=False, server_default=func.now())
    mastery_level = Column(Integer, nullable=False, default=0)
    error_count = Column(Integer, nullable=False, default=0)
    is_deleted = Column(Integer, nullable=False, default=0)
    gmt_create = Column(DateTime, nullable=False, server_default=func.now())
    gmt_modified = Column(DateTime, nullable=False, server_default=func.now())

# 添加命名兼容性别名（用于下划线表名）
User_vocabulary_bank = UserVocabularyBank
