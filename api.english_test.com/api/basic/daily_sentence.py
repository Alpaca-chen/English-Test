"""
DailySentence 基础CRUD API路由 - 模板生成，请勿手动修改
提供daily_sentence的基础RESTful API接口

⚠️ 注意：此文件由模板自动生成，表结构变化时会被覆盖
⚠️ 复杂业务逻辑接口请在 api/business/daily_sentence_business.py 中定义
"""

from typing import List, Union
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.daily_sentence import (
    DailySentenceCreate, DailySentenceUpdate, 
    DailySentenceInDB, DailySentenceResponse
)
from schemas.response import SuccessResponse, ErrorResponse, PaginationResponse, success_response, error_response, pagination_response
from controllers.daily_sentence import get_daily_sentence_controller, DailySentenceController
from utils.custom_exceptions import NotFoundError, ConflictError, ServiceError
from utils.response_code import ResponseCode

router = APIRouter(
    prefix="/daily_sentence",
    tags=["daily_sentence-basic"],  # 标记为基础CRUD接口
    responses={404: {"description": "Not found"}}
)


@router.post(
    "/", 
    response_model=Union[SuccessResponse[DailySentenceResponse], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="创建daily_sentence",
    description="创建一个新的daily_sentence记录"
)
async def create_daily_sentence(
    daily_sentence_data: DailySentenceCreate,
    controller: DailySentenceController = Depends(get_daily_sentence_controller)
) -> Union[SuccessResponse[DailySentenceResponse], ErrorResponse]:
    """
    创建新的daily_sentence记录
    
    - **daily_sentence_data**: 创建daily_sentence所需的数据
    """
    try:
        new_daily_sentence = await controller.create_daily_sentence(daily_sentence_data)
        return success_response(
            data=DailySentenceResponse(**new_daily_sentence.model_dump()),
            message="daily_sentence创建成功"
        )
        
    except ConflictError as e:
        return error_response(
            ResponseCode.CONFLICT,
            detail=str(e)
        )
    except ServiceError as e:
        return error_response(
            ResponseCode.INTERNAL_ERROR,
            detail=str(e)
        )
    except Exception as e:
        return error_response(
            ResponseCode.INTERNAL_ERROR,
            detail=f"操作失败: {str(e)}"
        )


@router.get(
    "/{sentence_id}", 
    response_model=Union[SuccessResponse[DailySentenceResponse], ErrorResponse],
    summary="获取daily_sentence详情",
    description="根据ID获取特定daily_sentence的详细信息"
)
async def get_daily_sentence(
    sentence_id: str,
    controller: DailySentenceController = Depends(get_daily_sentence_controller)
) -> Union[SuccessResponse[DailySentenceResponse], ErrorResponse]:
    """
    获取特定daily_sentence的详细信息
    
    - **sentence_id**: daily_sentence的唯一标识符
    """
    try:
        daily_sentence = await controller.get_daily_sentence_by_id(sentence_id)
        return success_response(
            data=DailySentenceResponse(**daily_sentence.model_dump()),
            message="查询成功"
        )
        
    except NotFoundError as e:
        return error_response(
            ResponseCode.NOT_FOUND,
            detail=str(e)
        )
    except ServiceError as e:
        return error_response(
            ResponseCode.INTERNAL_ERROR,
            detail=str(e)
        )
    except Exception as e:
        return error_response(
            ResponseCode.INTERNAL_ERROR,
            detail=f"操作失败: {str(e)}"
        )


@router.get(
    "/",
    response_model=Union[PaginationResponse[DailySentenceResponse], ErrorResponse],
    summary="获取daily_sentence列表", 
    description="获取daily_sentence列表，支持分页"
)
async def get_daily_sentence_list(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回的记录数限制"),
    controller: DailySentenceController = Depends(get_daily_sentence_controller)
) -> Union[PaginationResponse[DailySentenceResponse], ErrorResponse]:
    """
    获取daily_sentence列表
    
    - **skip**: 跳过的记录数（用于分页）
    - **limit**: 返回的最大记录数
    """
    try:
        daily_sentence_list = await controller.get_all_daily_sentence(skip=skip, limit=limit)
        total = await controller.count_daily_sentence()
        return pagination_response(
            data=[DailySentenceResponse(**item.model_dump()) for item in daily_sentence_list],
            page=(skip // limit) + 1,
            page_size=limit,
            total=total
        )
        
    except ServiceError as e:
        return error_response(
            ResponseCode.INTERNAL_ERROR,
            detail=str(e)
        )
    except Exception as e:
        return error_response(
            ResponseCode.INTERNAL_ERROR,
            detail=f"操作失败: {str(e)}"
        )


@router.put(
    "/{sentence_id}",
    response_model=Union[SuccessResponse[DailySentenceResponse], ErrorResponse],
    summary="更新daily_sentence",
    description="根据ID更新特定daily_sentence的信息"
)
async def update_daily_sentence(
    sentence_id: str,
    daily_sentence_data: DailySentenceUpdate,
    controller: DailySentenceController = Depends(get_daily_sentence_controller)
) -> Union[SuccessResponse[DailySentenceResponse], ErrorResponse]:
    """
    更新特定daily_sentence的信息
    
    - **sentence_id**: daily_sentence的唯一标识符
    - **daily_sentence_data**: 更新daily_sentence的数据（只需要提供要更新的字段）
    """
    try:
        updated_daily_sentence = await controller.update_daily_sentence(sentence_id, daily_sentence_data)
        return success_response(
            data=DailySentenceResponse(**updated_daily_sentence.model_dump()),
            message="daily_sentence更新成功"
        )
        
    except NotFoundError as e:
        return error_response(
            ResponseCode.NOT_FOUND,
            detail=str(e)
        )
    except ConflictError as e:
        return error_response(
            ResponseCode.CONFLICT,
            detail=str(e)
        )
    except ServiceError as e:
        return error_response(
            ResponseCode.INTERNAL_ERROR,
            detail=str(e)
        )
    except Exception as e:
        return error_response(
            ResponseCode.INTERNAL_ERROR,
            detail=f"操作失败: {str(e)}"
        )


@router.delete(
    "/{sentence_id}",
    response_model=Union[SuccessResponse[dict], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="删除daily_sentence",
    description="根据ID删除特定daily_sentence"
)
async def delete_daily_sentence(
    sentence_id: str,
    controller: DailySentenceController = Depends(get_daily_sentence_controller)
) -> Union[SuccessResponse[dict], ErrorResponse]:
    """
    删除特定daily_sentence
    
    - **sentence_id**: daily_sentence的唯一标识符
    """
    try:
        await controller.delete_daily_sentence(sentence_id)
        return success_response(
            data={"deleted": True, "sentence_id": sentence_id},
            message="daily_sentence删除成功"
        )
        
    except NotFoundError as e:
        return error_response(
            ResponseCode.NOT_FOUND,
            detail=str(e)
        )
    except ServiceError as e:
        return error_response(
            ResponseCode.INTERNAL_ERROR,
            detail=str(e)
        )
    except Exception as e:
        return error_response(
            ResponseCode.INTERNAL_ERROR,
            detail=f"操作失败: {str(e)}"
        )
