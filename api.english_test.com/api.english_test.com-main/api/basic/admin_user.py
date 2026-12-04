"""
AdminUser 基础CRUD API路由 - 模板生成，请勿手动修改
提供admin_user的基础RESTful API接口

⚠️ 注意：此文件由模板自动生成，表结构变化时会被覆盖
⚠️ 复杂业务逻辑接口请在 api/business/admin_user_business.py 中定义
"""

from typing import List, Union
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.admin_user import (
    AdminUserCreate, AdminUserUpdate, 
    AdminUserInDB, AdminUserResponse
)
from schemas.response import SuccessResponse, ErrorResponse, PaginationResponse, success_response, error_response, pagination_response
from controllers.admin_user import get_admin_user_controller, AdminUserController
from utils.custom_exceptions import NotFoundError, ConflictError, ServiceError
from utils.response_code import ResponseCode

router = APIRouter(
    prefix="/admin_user",
    tags=["admin_user-basic"],  # 标记为基础CRUD接口
    responses={404: {"description": "Not found"}}
)


@router.post(
    "/", 
    response_model=Union[SuccessResponse[AdminUserResponse], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="创建admin_user",
    description="创建一个新的admin_user记录"
)
async def create_admin_user(
    admin_user_data: AdminUserCreate,
    controller: AdminUserController = Depends(get_admin_user_controller)
) -> Union[SuccessResponse[AdminUserResponse], ErrorResponse]:
    """
    创建新的admin_user记录
    
    - **admin_user_data**: 创建admin_user所需的数据
    """
    try:
        new_admin_user = await controller.create_admin_user(admin_user_data)
        return success_response(
            data=AdminUserResponse(**new_admin_user.model_dump()),
            message="admin_user创建成功"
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
    "/{admin_id}", 
    response_model=Union[SuccessResponse[AdminUserResponse], ErrorResponse],
    summary="获取admin_user详情",
    description="根据ID获取特定admin_user的详细信息"
)
async def get_admin_user(
    admin_id: str,
    controller: AdminUserController = Depends(get_admin_user_controller)
) -> Union[SuccessResponse[AdminUserResponse], ErrorResponse]:
    """
    获取特定admin_user的详细信息
    
    - **admin_id**: admin_user的唯一标识符
    """
    try:
        admin_user = await controller.get_admin_user_by_id(admin_id)
        return success_response(
            data=AdminUserResponse(**admin_user.model_dump()),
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
    response_model=Union[PaginationResponse[AdminUserResponse], ErrorResponse],
    summary="获取admin_user列表", 
    description="获取admin_user列表，支持分页"
)
async def get_admin_user_list(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回的记录数限制"),
    controller: AdminUserController = Depends(get_admin_user_controller)
) -> Union[PaginationResponse[AdminUserResponse], ErrorResponse]:
    """
    获取admin_user列表
    
    - **skip**: 跳过的记录数（用于分页）
    - **limit**: 返回的最大记录数
    """
    try:
        admin_user_list = await controller.get_all_admin_user(skip=skip, limit=limit)
        total = await controller.count_admin_user()
        return pagination_response(
            data=[AdminUserResponse(**item.model_dump()) for item in admin_user_list],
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
    "/{admin_id}",
    response_model=Union[SuccessResponse[AdminUserResponse], ErrorResponse],
    summary="更新admin_user",
    description="根据ID更新特定admin_user的信息"
)
async def update_admin_user(
    admin_id: str,
    admin_user_data: AdminUserUpdate,
    controller: AdminUserController = Depends(get_admin_user_controller)
) -> Union[SuccessResponse[AdminUserResponse], ErrorResponse]:
    """
    更新特定admin_user的信息
    
    - **admin_id**: admin_user的唯一标识符
    - **admin_user_data**: 更新admin_user的数据（只需要提供要更新的字段）
    """
    try:
        updated_admin_user = await controller.update_admin_user(admin_id, admin_user_data)
        return success_response(
            data=AdminUserResponse(**updated_admin_user.model_dump()),
            message="admin_user更新成功"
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
    "/{admin_id}",
    response_model=Union[SuccessResponse[dict], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="删除admin_user",
    description="根据ID删除特定admin_user"
)
async def delete_admin_user(
    admin_id: str,
    controller: AdminUserController = Depends(get_admin_user_controller)
) -> Union[SuccessResponse[dict], ErrorResponse]:
    """
    删除特定admin_user
    
    - **admin_id**: admin_user的唯一标识符
    """
    try:
        await controller.delete_admin_user(admin_id)
        return success_response(
            data={"deleted": True, "admin_id": admin_id},
            message="admin_user删除成功"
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
