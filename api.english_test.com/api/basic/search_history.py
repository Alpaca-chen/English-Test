"""
SearchHistory 基础CRUD API路由 - 模板生成，请勿手动修改
提供search_history的基础RESTful API接口

⚠️ 注意：此文件由模板自动生成，表结构变化时会被覆盖
⚠️ 复杂业务逻辑接口请在 api/business/search_history_business.py 中定义
"""

from typing import List, Union
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.search_history import (
    SearchHistoryCreate, SearchHistoryUpdate, 
    SearchHistoryInDB, SearchHistoryResponse
)
from schemas.response import SuccessResponse, ErrorResponse, PaginationResponse, success_response, error_response, pagination_response
from controllers.search_history import get_search_history_controller, SearchHistoryController
from utils.custom_exceptions import NotFoundError, ConflictError, ServiceError
from utils.response_code import ResponseCode

router = APIRouter(
    prefix="/search_history",
    tags=["search_history-basic"],  # 标记为基础CRUD接口
    responses={404: {"description": "Not found"}}
)


@router.post(
    "/", 
    response_model=Union[SuccessResponse[SearchHistoryResponse], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="创建search_history",
    description="创建一个新的search_history记录"
)
async def create_search_history(
    search_history_data: SearchHistoryCreate,
    controller: SearchHistoryController = Depends(get_search_history_controller)
) -> Union[SuccessResponse[SearchHistoryResponse], ErrorResponse]:
    """
    创建新的search_history记录
    
    - **search_history_data**: 创建search_history所需的数据
    """
    try:
        new_search_history = await controller.create_search_history(search_history_data)
        return success_response(
            data=SearchHistoryResponse(**new_search_history.model_dump()),
            message="search_history创建成功"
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
    "/{search_id}", 
    response_model=Union[SuccessResponse[SearchHistoryResponse], ErrorResponse],
    summary="获取search_history详情",
    description="根据ID获取特定search_history的详细信息"
)
async def get_search_history(
    search_id: str,
    controller: SearchHistoryController = Depends(get_search_history_controller)
) -> Union[SuccessResponse[SearchHistoryResponse], ErrorResponse]:
    """
    获取特定search_history的详细信息
    
    - **search_id**: search_history的唯一标识符
    """
    try:
        search_history = await controller.get_search_history_by_id(search_id)
        return success_response(
            data=SearchHistoryResponse(**search_history.model_dump()),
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
    response_model=Union[PaginationResponse[SearchHistoryResponse], ErrorResponse],
    summary="获取search_history列表", 
    description="获取search_history列表，支持分页"
)
async def get_search_history_list(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回的记录数限制"),
    controller: SearchHistoryController = Depends(get_search_history_controller)
) -> Union[PaginationResponse[SearchHistoryResponse], ErrorResponse]:
    """
    获取search_history列表
    
    - **skip**: 跳过的记录数（用于分页）
    - **limit**: 返回的最大记录数
    """
    try:
        search_history_list = await controller.get_all_search_history(skip=skip, limit=limit)
        total = await controller.count_search_history()
        return pagination_response(
            data=[SearchHistoryResponse(**item.model_dump()) for item in search_history_list],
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
    "/{search_id}",
    response_model=Union[SuccessResponse[SearchHistoryResponse], ErrorResponse],
    summary="更新search_history",
    description="根据ID更新特定search_history的信息"
)
async def update_search_history(
    search_id: str,
    search_history_data: SearchHistoryUpdate,
    controller: SearchHistoryController = Depends(get_search_history_controller)
) -> Union[SuccessResponse[SearchHistoryResponse], ErrorResponse]:
    """
    更新特定search_history的信息
    
    - **search_id**: search_history的唯一标识符
    - **search_history_data**: 更新search_history的数据（只需要提供要更新的字段）
    """
    try:
        updated_search_history = await controller.update_search_history(search_id, search_history_data)
        return success_response(
            data=SearchHistoryResponse(**updated_search_history.model_dump()),
            message="search_history更新成功"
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
    "/{search_id}",
    response_model=Union[SuccessResponse[dict], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="删除search_history",
    description="根据ID删除特定search_history"
)
async def delete_search_history(
    search_id: str,
    controller: SearchHistoryController = Depends(get_search_history_controller)
) -> Union[SuccessResponse[dict], ErrorResponse]:
    """
    删除特定search_history
    
    - **search_id**: search_history的唯一标识符
    """
    try:
        await controller.delete_search_history(search_id)
        return success_response(
            data={"deleted": True, "search_id": search_id},
            message="search_history删除成功"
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
