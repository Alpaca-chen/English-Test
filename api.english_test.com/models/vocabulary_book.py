"""
SQLAlchemy模型: vocabulary_book
"""


from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy import func
from sqlalchemy.orm import relationship

from core.database import Base

class VocabularyBook(Base):
    __tablename__ = "vocabulary_book"
    # 集合/枚举字段元数据
    _set_fields = []
    _enum_fields = []
    _json_fields = []
    
    book_id = Column(String(22), primary_key=True, nullable=False)
    book_name = Column(String(100), nullable=False)
    cover_image = Column(String(500), default=None)
    word_count = Column(Integer, nullable=False, default=0)
    study_count = Column(Integer, nullable=False, default=0)
    status = Column(Integer, nullable=False, default=1)
    is_deleted = Column(Integer, nullable=False, default=0)
    gmt_create = Column(DateTime, nullable=False, server_default=func.now())
    gmt_modified = Column(DateTime, nullable=False, server_default=func.now())

# 添加命名兼容性别名（用于下划线表名）
Vocabulary_book = VocabularyBook
