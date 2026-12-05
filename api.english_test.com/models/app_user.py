"""
SQLAlchemy模型: app_user
"""


from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy import func
from sqlalchemy.orm import relationship

from core.database import Base

class AppUser(Base):
    __tablename__ = "app_user"
    # 集合/枚举字段元数据
    _set_fields = []
    _enum_fields = []
    _json_fields = []
    
    user_id = Column(String(22), primary_key=True, nullable=False)
    nickname = Column(String(50), nullable=False)
    avatar_url = Column(String(500), default=None)
    gender = Column(Integer, nullable=False, default=0)
    wx_openid = Column(String(100), default=None)
    phone_number = Column(String(100), default=None)
    total_learned_words = Column(Integer, nullable=False, default=0)
    user_status = Column(Integer, nullable=False, default=1)
    is_deleted = Column(Integer, nullable=False, default=0)
    register_time = Column(DateTime, nullable=False, server_default=func.now())
    gmt_create = Column(DateTime, nullable=False, server_default=func.now())
    gmt_modified = Column(DateTime, nullable=False, server_default=func.now())

# 添加命名兼容性别名（用于下划线表名）
App_user = AppUser
