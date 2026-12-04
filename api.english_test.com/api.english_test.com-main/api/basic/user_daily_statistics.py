"""
UserDailyStatistics 基础CRUD API路由 - 模板生成，请勿手动修改
提供user_daily_statistics的基础RESTful API接口

⚠️ 注意：此文件由模板自动生成，表结构变化时会被覆盖
⚠️ 复杂业务逻辑接口请在 api/business/user_daily_statistics_business.py 中定义
"""

from typing import List, Union
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.user_daily_statistics import (
    UserDailyStatisticsCreate, UserDailyStatisticsUpdate, 
    UserDailyStatisticsInDB, UserDailyStatisticsResponse
)
from schemas.response import SuccessResponse, ErrorResponse, PaginationResponse, success_response, error_response, pagination_response
from controllers.user_daily_statistics import get_user_daily_statistics_controller, UserDailyStatisticsController
from utils.custom_exceptions import NotFoundError, ConflictError, ServiceError
from utils.response_code import ResponseCode

router = APIRouter(
    prefix="/user_daily_statistics",
    tags=["user_daily_statistics-basic"],  # 标记为基础CRUD接口
    responses={404: {"description": "Not found"}}
)


@router.post(
    "/", 
    response_model=Union[SuccessResponse[UserDailyStatisticsResponse], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="创建user_daily_statistics",
    description="创建一个新的user_daily_statistics记录"
)
async def create_user_daily_statistics(
    user_daily_statistics_data: UserDailyStatisticsCreate,
    controller: UserDailyStatisticsController = Depends(get_user_daily_statistics_controller)
) -> Union[SuccessResponse[UserDailyStatisticsResponse], ErrorResponse]:
    """
    创建新的user_daily_statistics记录
    
    - **user_daily_statistics_data**: 创建user_daily_statistics所需的数据
    """
    try:
        new_user_daily_statistics = await controller.create_user_daily_statistics(user_daily_statistics_data)
        return success_response(
            data=UserDailyStatisticsResponse(**new_user_daily_statistics.model_dump()),
            message="user_daily_statistics创建成功"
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
    "/{stat_id}", 
    response_model=Union[SuccessResponse[UserDailyStatisticsResponse], ErrorResponse],
    summary="获取user_daily_statistics详情",
    description="根据ID获取特定user_daily_statistics的详细信息"
)
async def get_user_daily_statistics(
    stat_id: str,
    controller: UserDailyStatisticsController = Depends(get_user_daily_statistics_controller)
) -> Union[SuccessResponse[UserDailyStatisticsResponse], ErrorResponse]:
    """
    获取特定user_daily_statistics的详细信息
    
    - **stat_id**: user_daily_statistics的唯一标识符
    """
    try:
        user_daily_statistics = await controller.get_user_daily_statistics_by_id(stat_id)
        return success_response(
            data=UserDailyStatisticsResponse(**user_daily_statistics.model_dump()),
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
    response_model=Union[PaginationResponse[UserDailyStatisticsResponse], ErrorResponse],
    summary="获取user_daily_statistics列表", 
    description="获取user_daily_statistics列表，支持分页"
)
async def get_user_daily_statistics_list(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回的记录数限制"),
    controller: UserDailyStatisticsController = Depends(get_user_daily_statistics_controller)
) -> Union[PaginationResponse[UserDailyStatisticsResponse], ErrorResponse]:
    """
    获取user_daily_statistics列表
    
    - **skip**: 跳过的记录数（用于分页）
    - **limit**: 返回的最大记录数
    """
    try:
        user_daily_statistics_list = await controller.get_all_user_daily_statistics(skip=skip, limit=limit)
        total = await controller.count_user_daily_statistics()
        return pagination_response(
            data=[UserDailyStatisticsResponse(**item.model_dump()) for item in user_daily_statistics_list],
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
    "/{stat_id}",
    response_model=Union[SuccessResponse[UserDailyStatisticsResponse], ErrorResponse],
    summary="更新user_daily_statistics",
    description="根据ID更新特定user_daily_statistics的信息"
)
async def update_user_daily_statistics(
    stat_id: str,
    user_daily_statistics_data: UserDailyStatisticsUpdate,
    controller: UserDailyStatisticsController = Depends(get_user_daily_statistics_controller)
) -> Union[SuccessResponse[UserDailyStatisticsResponse], ErrorResponse]:
    """
    更新特定user_daily_statistics的信息
    
    - **stat_id**: user_daily_statistics的唯一标识符
    - **user_daily_statistics_data**: 更新user_daily_statistics的数据（只需要提供要更新的字段）
    """
    try:
        updated_user_daily_statistics = await controller.update_user_daily_statistics(stat_id, user_daily_statistics_data)
        return success_response(
            data=UserDailyStatisticsResponse(**updated_user_daily_statistics.model_dump()),
            message="user_daily_statistics更新成功"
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
    "/{stat_id}",
    response_model=Union[SuccessResponse[dict], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="删除user_daily_statistics",
    description="根据ID删除特定user_daily_statistics"
)
async def delete_user_daily_statistics(
    stat_id: str,
    controller: UserDailyStatisticsController = Depends(get_user_daily_statistics_controller)
) -> Union[SuccessResponse[dict], ErrorResponse]:
    """
    删除特定user_daily_statistics
    
    - **stat_id**: user_daily_statistics的唯一标识符
    """
    try:
        await controller.delete_user_daily_statistics(stat_id)
        return success_response(
            data={"deleted": True, "stat_id": stat_id},
            message="user_daily_statistics删除成功"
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
