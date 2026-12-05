#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:errorReaponse.py
# author:mayunxian
# datetime:2025/7/18 0:32
# software: PyCharm
"""
this is function  description 
"""
from .baseReaponse import BaseResponse
from utils.response_code import ResponseCode

class ErrorResponse(BaseResponse[None]):
    """错误响应模型"""
    pass

def error_response(response_code: ResponseCode, detail: str = None)-> ErrorResponse:
    """创建错误响应"""
    return ErrorResponse(
        code=response_code.code,
        message=detail or response_code.message,
        data=None,
    )