#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:successReaponse.py
# author:mayunxian
# datetime:2025/7/18 0:32
# software: PyCharm
"""
this is function  description 
"""
from typing import Any

from .baseReaponse import BaseResponse,T
from utils.response_code import ResponseCode

class SuccessResponse(BaseResponse[T]):
    """成功响应模型"""
    pass

def success_response(
        data: Any = None,
        message: str = "操作成功",
        response_code:ResponseCode = ResponseCode.SUCCESS
)-> SuccessResponse:
    """创建成功响应模型"""
    return SuccessResponse(
        code=response_code.code,
        message=message,
        data=data,
    )