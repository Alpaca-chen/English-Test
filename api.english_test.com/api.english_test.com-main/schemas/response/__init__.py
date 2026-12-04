#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:__init__.py
# author:mayunxian
# datetime:2025/7/18 0:33
# software: PyCharm
"""
    响应模型
"""

"""导入响应模型"""
from .baseReaponse import BaseResponse
from .errorReaponse import ErrorResponse
from .paginationReaponse import PaginationResponse
from .successReaponse import SuccessResponse


"""导入便捷函数"""
from .paginationReaponse import pagination_response
from .successReaponse import success_response
from .errorReaponse import error_response

__all__=[
    # 响应模型
    "BaseResponse",
    "ErrorResponse",
    "PaginationResponse",
    "SuccessResponse",

    # 便捷函数
    "pagination_response",
    "success_response",
    "error_response"
]
