#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:paginationReaponse.py
# author:mayunxian
# datetime:2025/7/18 0:33
# software: PyCharm
"""
    分页响应模型
"""

from .baseReaponse import BaseResponse,T
from typing import List,Any
from pydantic import BaseModel,Field


class PaginationMeta(BaseModel):
    """分页信息模型"""
    page: int = Field(..., description="当前页码", ge=1)
    page_size: int = Field(..., description="每页数量", ge=1, le=100)
    total: int = Field(..., description="总记录数", ge=0)
    total_pages: int = Field(..., description="总页数", ge=0)
    has_next: bool = Field(..., description="是否有下一页")
    has_prev: bool = Field(..., description="是否有上一页")


class PaginationResponse(BaseResponse[List[T]]):
    """分页响应模型"""
    meta: PaginationMeta = Field(..., description="分页信息")

def pagination_response(
    data: List[Any],
    page: int,
    page_size: int,
    total: int,
    message: str = "查询成功"
) -> PaginationResponse:
    total_pages = (total + page_size - 1) // page_size if total > 0 else 0
    meta = PaginationMeta(
        page=page,
        page_size=page_size,
        total=total,
        total_pages=total_pages,
        has_next=page < total_pages,
        has_prev=page > 1
    )
    return PaginationResponse(
        code=200,
        message=message,
        data=data,
        meta=meta
    )
