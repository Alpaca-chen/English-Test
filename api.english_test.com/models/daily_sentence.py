"""
SQLAlchemy模型: daily_sentence
"""


from sqlalchemy import Column, Date, DateTime, Integer, String, Text
from sqlalchemy import func
from sqlalchemy.orm import relationship

from core.database import Base

class DailySentence(Base):
    __tablename__ = "daily_sentence"
    # 集合/枚举字段元数据
    _set_fields = []
    _enum_fields = []
    _json_fields = []
    
    sentence_id = Column(String(22), primary_key=True, nullable=False)
    english_text = Column(Text, nullable=False)
    chinese_translation = Column(Text, nullable=False)
    sentence_date = Column(Date, nullable=False)
    is_published = Column(Integer, nullable=False, default=1)
    is_deleted = Column(Integer, nullable=False, default=0)
    create_time = Column(DateTime, nullable=False, server_default=func.now())
    update_time = Column(DateTime, nullable=False, server_default=func.now())

# 添加命名兼容性别名（用于下划线表名）
Daily_sentence = DailySentence
