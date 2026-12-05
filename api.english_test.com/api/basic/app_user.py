"""
AppUser 基础CRUD API路由 - 模板生成，请勿手动修改
提供app_user的基础RESTful API接口

⚠️ 注意：此文件由模板自动生成，表结构变化时会被覆盖
⚠️ 复杂业务逻辑接口请在 api/business/app_user_business.py 中定义
"""

from typing import List, Union
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.app_user import (
    AppUserCreate, AppUserUpdate, 
    AppUserInDB, AppUserResponse
)
from schemas.response import SuccessResponse, ErrorResponse, PaginationResponse, success_response, error_response, pagination_response
from controllers.app_user import get_app_user_controller, AppUserController
from utils.custom_exceptions import NotFoundError, ConflictError, ServiceError
from utils.response_code import ResponseCode

router = APIRouter(
    prefix="/app_user",
    tags=["app_user-basic"],  # 标记为基础CRUD接口
    responses={404: {"description": "Not found"}}
)


@router.post(
    "/", 
    response_model=Union[SuccessResponse[AppUserResponse], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="创建app_user",
    description="创建一个新的app_user记录"
)
async def create_app_user(
    app_user_data: AppUserCreate,
    controller: AppUserController = Depends(get_app_user_controller)
) -> Union[SuccessResponse[AppUserResponse], ErrorResponse]:
    """
    创建新的app_user记录
    
    - **app_user_data**: 创建app_user所需的数据
    """
    try:
        new_app_user = await controller.create_app_user(app_user_data)
        return success_response(
            data=AppUserResponse(**new_app_user.model_dump()),
            message="app_user创建成功"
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
    "/{user_id}", 
    response_model=Union[SuccessResponse[AppUserResponse], ErrorResponse],
    summary="获取app_user详情",
    description="根据ID获取特定app_user的详细信息"
)
async def get_app_user(
    user_id: str,
    controller: AppUserController = Depends(get_app_user_controller)
) -> Union[SuccessResponse[AppUserResponse], ErrorResponse]:
    """
    获取特定app_user的详细信息
    
    - **user_id**: app_user的唯一标识符
    """
    try:
        app_user = await controller.get_app_user_by_id(user_id)
        return success_response(
            data=AppUserResponse(**app_user.model_dump()),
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
    response_model=Union[PaginationResponse[AppUserResponse], ErrorResponse],
    summary="获取app_user列表", 
    description="获取app_user列表，支持分页"
)
async def get_app_user_list(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回的记录数限制"),
    controller: AppUserController = Depends(get_app_user_controller)
) -> Union[PaginationResponse[AppUserResponse], ErrorResponse]:
    """
    获取app_user列表
    
    - **skip**: 跳过的记录数（用于分页）
    - **limit**: 返回的最大记录数
    """
    try:
        app_user_list = await controller.get_all_app_user(skip=skip, limit=limit)
        total = await controller.count_app_user()
        return pagination_response(
            data=[AppUserResponse(**item.model_dump()) for item in app_user_list],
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
    "/{user_id}",
    response_model=Union[SuccessResponse[AppUserResponse], ErrorResponse],
    summary="更新app_user",
    description="根据ID更新特定app_user的信息"
)
async def update_app_user(
    user_id: str,
    app_user_data: AppUserUpdate,
    controller: AppUserController = Depends(get_app_user_controller)
) -> Union[SuccessResponse[AppUserResponse], ErrorResponse]:
    """
    更新特定app_user的信息
    
    - **user_id**: app_user的唯一标识符
    - **app_user_data**: 更新app_user的数据（只需要提供要更新的字段）
    """
    try:
        updated_app_user = await controller.update_app_user(user_id, app_user_data)
        return success_response(
            data=AppUserResponse(**updated_app_user.model_dump()),
            message="app_user更新成功"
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
    "/{user_id}",
    response_model=Union[SuccessResponse[dict], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="删除app_user",
    description="根据ID删除特定app_user"
)
async def delete_app_user(
    user_id: str,
    controller: AppUserController = Depends(get_app_user_controller)
) -> Union[SuccessResponse[dict], ErrorResponse]:
    """
    删除特定app_user
    
    - **user_id**: app_user的唯一标识符
    """
    try:
        await controller.delete_app_user(user_id)
        return success_response(
            data={"deleted": True, "user_id": user_id},
            message="app_user删除成功"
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
