"""
VocabularyBook 基础CRUD API路由 - 模板生成，请勿手动修改
提供vocabulary_book的基础RESTful API接口

⚠️ 注意：此文件由模板自动生成，表结构变化时会被覆盖
⚠️ 复杂业务逻辑接口请在 api/business/vocabulary_book_business.py 中定义
"""

from typing import List, Union
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.vocabulary_book import (
    VocabularyBookCreate, VocabularyBookUpdate, 
    VocabularyBookInDB, VocabularyBookResponse
)
from schemas.response import SuccessResponse, ErrorResponse, PaginationResponse, success_response, error_response, pagination_response
from controllers.vocabulary_book import get_vocabulary_book_controller, VocabularyBookController
from utils.custom_exceptions import NotFoundError, ConflictError, ServiceError
from utils.response_code import ResponseCode

router = APIRouter(
    prefix="/vocabulary_book",
    tags=["vocabulary_book-basic"],  # 标记为基础CRUD接口
    responses={404: {"description": "Not found"}}
)


@router.post(
    "/", 
    response_model=Union[SuccessResponse[VocabularyBookResponse], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="创建vocabulary_book",
    description="创建一个新的vocabulary_book记录"
)
async def create_vocabulary_book(
    vocabulary_book_data: VocabularyBookCreate,
    controller: VocabularyBookController = Depends(get_vocabulary_book_controller)
) -> Union[SuccessResponse[VocabularyBookResponse], ErrorResponse]:
    """
    创建新的vocabulary_book记录
    
    - **vocabulary_book_data**: 创建vocabulary_book所需的数据
    """
    try:
        new_vocabulary_book = await controller.create_vocabulary_book(vocabulary_book_data)
        return success_response(
            data=VocabularyBookResponse(**new_vocabulary_book.model_dump()),
            message="vocabulary_book创建成功"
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
    "/{book_id}", 
    response_model=Union[SuccessResponse[VocabularyBookResponse], ErrorResponse],
    summary="获取vocabulary_book详情",
    description="根据ID获取特定vocabulary_book的详细信息"
)
async def get_vocabulary_book(
    book_id: str,
    controller: VocabularyBookController = Depends(get_vocabulary_book_controller)
) -> Union[SuccessResponse[VocabularyBookResponse], ErrorResponse]:
    """
    获取特定vocabulary_book的详细信息
    
    - **book_id**: vocabulary_book的唯一标识符
    """
    try:
        vocabulary_book = await controller.get_vocabulary_book_by_id(book_id)
        return success_response(
            data=VocabularyBookResponse(**vocabulary_book.model_dump()),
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
    response_model=Union[PaginationResponse[VocabularyBookResponse], ErrorResponse],
    summary="获取vocabulary_book列表", 
    description="获取vocabulary_book列表，支持分页"
)
async def get_vocabulary_book_list(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回的记录数限制"),
    controller: VocabularyBookController = Depends(get_vocabulary_book_controller)
) -> Union[PaginationResponse[VocabularyBookResponse], ErrorResponse]:
    """
    获取vocabulary_book列表
    
    - **skip**: 跳过的记录数（用于分页）
    - **limit**: 返回的最大记录数
    """
    try:
        vocabulary_book_list = await controller.get_all_vocabulary_book(skip=skip, limit=limit)
        total = await controller.count_vocabulary_book()
        return pagination_response(
            data=[VocabularyBookResponse(**item.model_dump()) for item in vocabulary_book_list],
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
    "/{book_id}",
    response_model=Union[SuccessResponse[VocabularyBookResponse], ErrorResponse],
    summary="更新vocabulary_book",
    description="根据ID更新特定vocabulary_book的信息"
)
async def update_vocabulary_book(
    book_id: str,
    vocabulary_book_data: VocabularyBookUpdate,
    controller: VocabularyBookController = Depends(get_vocabulary_book_controller)
) -> Union[SuccessResponse[VocabularyBookResponse], ErrorResponse]:
    """
    更新特定vocabulary_book的信息
    
    - **book_id**: vocabulary_book的唯一标识符
    - **vocabulary_book_data**: 更新vocabulary_book的数据（只需要提供要更新的字段）
    """
    try:
        updated_vocabulary_book = await controller.update_vocabulary_book(book_id, vocabulary_book_data)
        return success_response(
            data=VocabularyBookResponse(**updated_vocabulary_book.model_dump()),
            message="vocabulary_book更新成功"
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
    "/{book_id}",
    response_model=Union[SuccessResponse[dict], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="删除vocabulary_book",
    description="根据ID删除特定vocabulary_book"
)
async def delete_vocabulary_book(
    book_id: str,
    controller: VocabularyBookController = Depends(get_vocabulary_book_controller)
) -> Union[SuccessResponse[dict], ErrorResponse]:
    """
    删除特定vocabulary_book
    
    - **book_id**: vocabulary_book的唯一标识符
    """
    try:
        await controller.delete_vocabulary_book(book_id)
        return success_response(
            data={"deleted": True, "book_id": book_id},
            message="vocabulary_book删除成功"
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
