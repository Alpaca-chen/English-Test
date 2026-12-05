"""
SearchSuggestionLog 基础CRUD API路由 - 模板生成，请勿手动修改
提供search_suggestion_log的基础RESTful API接口

⚠️ 注意：此文件由模板自动生成，表结构变化时会被覆盖
⚠️ 复杂业务逻辑接口请在 api/business/search_suggestion_log_business.py 中定义
"""

from typing import List, Union
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.search_suggestion_log import (
    SearchSuggestionLogCreate, SearchSuggestionLogUpdate, 
    SearchSuggestionLogInDB, SearchSuggestionLogResponse
)
from schemas.response import SuccessResponse, ErrorResponse, PaginationResponse, success_response, error_response, pagination_response
from controllers.search_suggestion_log import get_search_suggestion_log_controller, SearchSuggestionLogController
from utils.custom_exceptions import NotFoundError, ConflictError, ServiceError
from utils.response_code import ResponseCode

router = APIRouter(
    prefix="/search_suggestion_log",
    tags=["search_suggestion_log-basic"],  # 标记为基础CRUD接口
    responses={404: {"description": "Not found"}}
)


@router.post(
    "/", 
    response_model=Union[SuccessResponse[SearchSuggestionLogResponse], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="创建search_suggestion_log",
    description="创建一个新的search_suggestion_log记录"
)
async def create_search_suggestion_log(
    search_suggestion_log_data: SearchSuggestionLogCreate,
    controller: SearchSuggestionLogController = Depends(get_search_suggestion_log_controller)
) -> Union[SuccessResponse[SearchSuggestionLogResponse], ErrorResponse]:
    """
    创建新的search_suggestion_log记录
    
    - **search_suggestion_log_data**: 创建search_suggestion_log所需的数据
    """
    try:
        new_search_suggestion_log = await controller.create_search_suggestion_log(search_suggestion_log_data)
        return success_response(
            data=SearchSuggestionLogResponse(**new_search_suggestion_log.model_dump()),
            message="search_suggestion_log创建成功"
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
    "/{log_id}", 
    response_model=Union[SuccessResponse[SearchSuggestionLogResponse], ErrorResponse],
    summary="获取search_suggestion_log详情",
    description="根据ID获取特定search_suggestion_log的详细信息"
)
async def get_search_suggestion_log(
    log_id: str,
    controller: SearchSuggestionLogController = Depends(get_search_suggestion_log_controller)
) -> Union[SuccessResponse[SearchSuggestionLogResponse], ErrorResponse]:
    """
    获取特定search_suggestion_log的详细信息
    
    - **log_id**: search_suggestion_log的唯一标识符
    """
    try:
        search_suggestion_log = await controller.get_search_suggestion_log_by_id(log_id)
        return success_response(
            data=SearchSuggestionLogResponse(**search_suggestion_log.model_dump()),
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
    response_model=Union[PaginationResponse[SearchSuggestionLogResponse], ErrorResponse],
    summary="获取search_suggestion_log列表", 
    description="获取search_suggestion_log列表，支持分页"
)
async def get_search_suggestion_log_list(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回的记录数限制"),
    controller: SearchSuggestionLogController = Depends(get_search_suggestion_log_controller)
) -> Union[PaginationResponse[SearchSuggestionLogResponse], ErrorResponse]:
    """
    获取search_suggestion_log列表
    
    - **skip**: 跳过的记录数（用于分页）
    - **limit**: 返回的最大记录数
    """
    try:
        search_suggestion_log_list = await controller.get_all_search_suggestion_log(skip=skip, limit=limit)
        total = await controller.count_search_suggestion_log()
        return pagination_response(
            data=[SearchSuggestionLogResponse(**item.model_dump()) for item in search_suggestion_log_list],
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
    "/{log_id}",
    response_model=Union[SuccessResponse[SearchSuggestionLogResponse], ErrorResponse],
    summary="更新search_suggestion_log",
    description="根据ID更新特定search_suggestion_log的信息"
)
async def update_search_suggestion_log(
    log_id: str,
    search_suggestion_log_data: SearchSuggestionLogUpdate,
    controller: SearchSuggestionLogController = Depends(get_search_suggestion_log_controller)
) -> Union[SuccessResponse[SearchSuggestionLogResponse], ErrorResponse]:
    """
    更新特定search_suggestion_log的信息
    
    - **log_id**: search_suggestion_log的唯一标识符
    - **search_suggestion_log_data**: 更新search_suggestion_log的数据（只需要提供要更新的字段）
    """
    try:
        updated_search_suggestion_log = await controller.update_search_suggestion_log(log_id, search_suggestion_log_data)
        return success_response(
            data=SearchSuggestionLogResponse(**updated_search_suggestion_log.model_dump()),
            message="search_suggestion_log更新成功"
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
    "/{log_id}",
    response_model=Union[SuccessResponse[dict], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="删除search_suggestion_log",
    description="根据ID删除特定search_suggestion_log"
)
async def delete_search_suggestion_log(
    log_id: str,
    controller: SearchSuggestionLogController = Depends(get_search_suggestion_log_controller)
) -> Union[SuccessResponse[dict], ErrorResponse]:
    """
    删除特定search_suggestion_log
    
    - **log_id**: search_suggestion_log的唯一标识符
    """
    try:
        await controller.delete_search_suggestion_log(log_id)
        return success_response(
            data={"deleted": True, "log_id": log_id},
            message="search_suggestion_log删除成功"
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
