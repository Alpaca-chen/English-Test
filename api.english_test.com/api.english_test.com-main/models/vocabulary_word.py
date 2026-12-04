"""
SQLAlchemy模型: vocabulary_word
"""


from sqlalchemy import Column, DateTime, Integer, String, Text
from sqlalchemy import func
from sqlalchemy.orm import relationship

from core.database import Base

class VocabularyWord(Base):
    __tablename__ = "vocabulary_word"
    # 集合/枚举字段元数据
    _set_fields = []
    _enum_fields = []
    _json_fields = []
    
    word_id = Column(String(22), primary_key=True, nullable=False)
    book_id = Column(String(22), nullable=False)
    english_word = Column(String(20), nullable=False)
    phonetic_us = Column(String(100), default=None)
    phonetic_uk = Column(String(100), default=None)
    chinese_meaning = Column(Text, nullable=False)
    word_image = Column(String(500), default=None)
    example_sentence = Column(Text)
    example_translation = Column(Text)
    word_type = Column(String(50), default=None)
    word_root = Column(String(50), default=None)
    english_derivative = Column(String(20), default=None)
    study_count = Column(Integer, nullable=False, default=0)
    is_deleted = Column(Integer, nullable=False, default=0)
    gmt_create = Column(DateTime, nullable=False, server_default=func.now())
    gmt_modified = Column(DateTime, nullable=False, server_default=func.now())

# 添加命名兼容性别名（用于下划线表名）
Vocabulary_word = VocabularyWord
