#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:baseReaponse.py
# author:mayunxian
# datetime:2025/7/18 0:31
# software: PyCharm
"""
    基础响应模型
"""
from pydantic import BaseModel, Field, ConfigDict
from typing import Generic, TypeVar,Optional
from datetime import datetime

T = TypeVar('T')

class BaseResponse(BaseModel, Generic[T]):
    """基础响应模型"""
    model_config = ConfigDict(from_attributes=True)

    code: int = Field(..., description="响应码")
    message: str = Field(..., description="响应消息")
    data: Optional[T] = Field(None, description="响应数据")
