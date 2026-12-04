"""
UserVocabularyBank 基础CRUD API路由 - 模板生成，请勿手动修改
提供user_vocabulary_bank的基础RESTful API接口

⚠️ 注意：此文件由模板自动生成，表结构变化时会被覆盖
⚠️ 复杂业务逻辑接口请在 api/business/user_vocabulary_bank_business.py 中定义
"""

from typing import List, Union
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.user_vocabulary_bank import (
    UserVocabularyBankCreate, UserVocabularyBankUpdate, 
    UserVocabularyBankInDB, UserVocabularyBankResponse
)
from schemas.response import SuccessResponse, ErrorResponse, PaginationResponse, success_response, error_response, pagination_response
from controllers.user_vocabulary_bank import get_user_vocabulary_bank_controller, UserVocabularyBankController
from utils.custom_exceptions import NotFoundError, ConflictError, ServiceError
from utils.response_code import ResponseCode

router = APIRouter(
    prefix="/user_vocabulary_bank",
    tags=["user_vocabulary_bank-basic"],  # 标记为基础CRUD接口
    responses={404: {"description": "Not found"}}
)


@router.post(
    "/", 
    response_model=Union[SuccessResponse[UserVocabularyBankResponse], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="创建user_vocabulary_bank",
    description="创建一个新的user_vocabulary_bank记录"
)
async def create_user_vocabulary_bank(
    user_vocabulary_bank_data: UserVocabularyBankCreate,
    controller: UserVocabularyBankController = Depends(get_user_vocabulary_bank_controller)
) -> Union[SuccessResponse[UserVocabularyBankResponse], ErrorResponse]:
    """
    创建新的user_vocabulary_bank记录
    
    - **user_vocabulary_bank_data**: 创建user_vocabulary_bank所需的数据
    """
    try:
        new_user_vocabulary_bank = await controller.create_user_vocabulary_bank(user_vocabulary_bank_data)
        return success_response(
            data=UserVocabularyBankResponse(**new_user_vocabulary_bank.model_dump()),
            message="user_vocabulary_bank创建成功"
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
    "/{bank_id}", 
    response_model=Union[SuccessResponse[UserVocabularyBankResponse], ErrorResponse],
    summary="获取user_vocabulary_bank详情",
    description="根据ID获取特定user_vocabulary_bank的详细信息"
)
async def get_user_vocabulary_bank(
    bank_id: str,
    controller: UserVocabularyBankController = Depends(get_user_vocabulary_bank_controller)
) -> Union[SuccessResponse[UserVocabularyBankResponse], ErrorResponse]:
    """
    获取特定user_vocabulary_bank的详细信息
    
    - **bank_id**: user_vocabulary_bank的唯一标识符
    """
    try:
        user_vocabulary_bank = await controller.get_user_vocabulary_bank_by_id(bank_id)
        return success_response(
            data=UserVocabularyBankResponse(**user_vocabulary_bank.model_dump()),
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
    response_model=Union[PaginationResponse[UserVocabularyBankResponse], ErrorResponse],
    summary="获取user_vocabulary_bank列表", 
    description="获取user_vocabulary_bank列表，支持分页"
)
async def get_user_vocabulary_bank_list(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回的记录数限制"),
    controller: UserVocabularyBankController = Depends(get_user_vocabulary_bank_controller)
) -> Union[PaginationResponse[UserVocabularyBankResponse], ErrorResponse]:
    """
    获取user_vocabulary_bank列表
    
    - **skip**: 跳过的记录数（用于分页）
    - **limit**: 返回的最大记录数
    """
    try:
        user_vocabulary_bank_list = await controller.get_all_user_vocabulary_bank(skip=skip, limit=limit)
        total = await controller.count_user_vocabulary_bank()
        return pagination_response(
            data=[UserVocabularyBankResponse(**item.model_dump()) for item in user_vocabulary_bank_list],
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
    "/{bank_id}",
    response_model=Union[SuccessResponse[UserVocabularyBankResponse], ErrorResponse],
    summary="更新user_vocabulary_bank",
    description="根据ID更新特定user_vocabulary_bank的信息"
)
async def update_user_vocabulary_bank(
    bank_id: str,
    user_vocabulary_bank_data: UserVocabularyBankUpdate,
    controller: UserVocabularyBankController = Depends(get_user_vocabulary_bank_controller)
) -> Union[SuccessResponse[UserVocabularyBankResponse], ErrorResponse]:
    """
    更新特定user_vocabulary_bank的信息
    
    - **bank_id**: user_vocabulary_bank的唯一标识符
    - **user_vocabulary_bank_data**: 更新user_vocabulary_bank的数据（只需要提供要更新的字段）
    """
    try:
        updated_user_vocabulary_bank = await controller.update_user_vocabulary_bank(bank_id, user_vocabulary_bank_data)
        return success_response(
            data=UserVocabularyBankResponse(**updated_user_vocabulary_bank.model_dump()),
            message="user_vocabulary_bank更新成功"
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
    "/{bank_id}",
    response_model=Union[SuccessResponse[dict], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="删除user_vocabulary_bank",
    description="根据ID删除特定user_vocabulary_bank"
)
async def delete_user_vocabulary_bank(
    bank_id: str,
    controller: UserVocabularyBankController = Depends(get_user_vocabulary_bank_controller)
) -> Union[SuccessResponse[dict], ErrorResponse]:
    """
    删除特定user_vocabulary_bank
    
    - **bank_id**: user_vocabulary_bank的唯一标识符
    """
    try:
        await controller.delete_user_vocabulary_bank(bank_id)
        return success_response(
            data={"deleted": True, "bank_id": bank_id},
            message="user_vocabulary_bank删除成功"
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
