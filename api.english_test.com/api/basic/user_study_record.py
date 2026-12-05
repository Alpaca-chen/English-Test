"""
UserStudyRecord 基础CRUD API路由 - 模板生成，请勿手动修改
提供user_study_record的基础RESTful API接口

⚠️ 注意：此文件由模板自动生成，表结构变化时会被覆盖
⚠️ 复杂业务逻辑接口请在 api/business/user_study_record_business.py 中定义
"""

from typing import List, Union
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.user_study_record import (
    UserStudyRecordCreate, UserStudyRecordUpdate, 
    UserStudyRecordInDB, UserStudyRecordResponse
)
from schemas.response import SuccessResponse, ErrorResponse, PaginationResponse, success_response, error_response, pagination_response
from controllers.user_study_record import get_user_study_record_controller, UserStudyRecordController
from utils.custom_exceptions import NotFoundError, ConflictError, ServiceError
from utils.response_code import ResponseCode

router = APIRouter(
    prefix="/user_study_record",
    tags=["user_study_record-basic"],  # 标记为基础CRUD接口
    responses={404: {"description": "Not found"}}
)


@router.post(
    "/", 
    response_model=Union[SuccessResponse[UserStudyRecordResponse], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="创建user_study_record",
    description="创建一个新的user_study_record记录"
)
async def create_user_study_record(
    user_study_record_data: UserStudyRecordCreate,
    controller: UserStudyRecordController = Depends(get_user_study_record_controller)
) -> Union[SuccessResponse[UserStudyRecordResponse], ErrorResponse]:
    """
    创建新的user_study_record记录
    
    - **user_study_record_data**: 创建user_study_record所需的数据
    """
    try:
        new_user_study_record = await controller.create_user_study_record(user_study_record_data)
        return success_response(
            data=UserStudyRecordResponse(**new_user_study_record.model_dump()),
            message="user_study_record创建成功"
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
    "/{record_id}", 
    response_model=Union[SuccessResponse[UserStudyRecordResponse], ErrorResponse],
    summary="获取user_study_record详情",
    description="根据ID获取特定user_study_record的详细信息"
)
async def get_user_study_record(
    record_id: str,
    controller: UserStudyRecordController = Depends(get_user_study_record_controller)
) -> Union[SuccessResponse[UserStudyRecordResponse], ErrorResponse]:
    """
    获取特定user_study_record的详细信息
    
    - **record_id**: user_study_record的唯一标识符
    """
    try:
        user_study_record = await controller.get_user_study_record_by_id(record_id)
        return success_response(
            data=UserStudyRecordResponse(**user_study_record.model_dump()),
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
    response_model=Union[PaginationResponse[UserStudyRecordResponse], ErrorResponse],
    summary="获取user_study_record列表", 
    description="获取user_study_record列表，支持分页"
)
async def get_user_study_record_list(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回的记录数限制"),
    controller: UserStudyRecordController = Depends(get_user_study_record_controller)
) -> Union[PaginationResponse[UserStudyRecordResponse], ErrorResponse]:
    """
    获取user_study_record列表
    
    - **skip**: 跳过的记录数（用于分页）
    - **limit**: 返回的最大记录数
    """
    try:
        user_study_record_list = await controller.get_all_user_study_record(skip=skip, limit=limit)
        total = await controller.count_user_study_record()
        return pagination_response(
            data=[UserStudyRecordResponse(**item.model_dump()) for item in user_study_record_list],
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
    "/{record_id}",
    response_model=Union[SuccessResponse[UserStudyRecordResponse], ErrorResponse],
    summary="更新user_study_record",
    description="根据ID更新特定user_study_record的信息"
)
async def update_user_study_record(
    record_id: str,
    user_study_record_data: UserStudyRecordUpdate,
    controller: UserStudyRecordController = Depends(get_user_study_record_controller)
) -> Union[SuccessResponse[UserStudyRecordResponse], ErrorResponse]:
    """
    更新特定user_study_record的信息
    
    - **record_id**: user_study_record的唯一标识符
    - **user_study_record_data**: 更新user_study_record的数据（只需要提供要更新的字段）
    """
    try:
        updated_user_study_record = await controller.update_user_study_record(record_id, user_study_record_data)
        return success_response(
            data=UserStudyRecordResponse(**updated_user_study_record.model_dump()),
            message="user_study_record更新成功"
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
    "/{record_id}",
    response_model=Union[SuccessResponse[dict], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="删除user_study_record",
    description="根据ID删除特定user_study_record"
)
async def delete_user_study_record(
    record_id: str,
    controller: UserStudyRecordController = Depends(get_user_study_record_controller)
) -> Union[SuccessResponse[dict], ErrorResponse]:
    """
    删除特定user_study_record
    
    - **record_id**: user_study_record的唯一标识符
    """
    try:
        await controller.delete_user_study_record(record_id)
        return success_response(
            data={"deleted": True, "record_id": record_id},
            message="user_study_record删除成功"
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
