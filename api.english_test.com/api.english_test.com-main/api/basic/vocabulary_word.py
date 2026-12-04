"""
VocabularyWord 基础CRUD API路由 - 模板生成，请勿手动修改
提供vocabulary_word的基础RESTful API接口

⚠️ 注意：此文件由模板自动生成，表结构变化时会被覆盖
⚠️ 复杂业务逻辑接口请在 api/business/vocabulary_word_business.py 中定义
"""

from typing import List, Union
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.vocabulary_word import (
    VocabularyWordCreate, VocabularyWordUpdate, 
    VocabularyWordInDB, VocabularyWordResponse
)
from schemas.response import SuccessResponse, ErrorResponse, PaginationResponse, success_response, error_response, pagination_response
from controllers.vocabulary_word import get_vocabulary_word_controller, VocabularyWordController
from utils.custom_exceptions import NotFoundError, ConflictError, ServiceError
from utils.response_code import ResponseCode

router = APIRouter(
    prefix="/vocabulary_word",
    tags=["vocabulary_word-basic"],  # 标记为基础CRUD接口
    responses={404: {"description": "Not found"}}
)


@router.post(
    "/", 
    response_model=Union[SuccessResponse[VocabularyWordResponse], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="创建vocabulary_word",
    description="创建一个新的vocabulary_word记录"
)
async def create_vocabulary_word(
    vocabulary_word_data: VocabularyWordCreate,
    controller: VocabularyWordController = Depends(get_vocabulary_word_controller)
) -> Union[SuccessResponse[VocabularyWordResponse], ErrorResponse]:
    """
    创建新的vocabulary_word记录
    
    - **vocabulary_word_data**: 创建vocabulary_word所需的数据
    """
    try:
        new_vocabulary_word = await controller.create_vocabulary_word(vocabulary_word_data)
        return success_response(
            data=VocabularyWordResponse(**new_vocabulary_word.model_dump()),
            message="vocabulary_word创建成功"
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
    "/{word_id}", 
    response_model=Union[SuccessResponse[VocabularyWordResponse], ErrorResponse],
    summary="获取vocabulary_word详情",
    description="根据ID获取特定vocabulary_word的详细信息"
)
async def get_vocabulary_word(
    word_id: str,
    controller: VocabularyWordController = Depends(get_vocabulary_word_controller)
) -> Union[SuccessResponse[VocabularyWordResponse], ErrorResponse]:
    """
    获取特定vocabulary_word的详细信息
    
    - **word_id**: vocabulary_word的唯一标识符
    """
    try:
        vocabulary_word = await controller.get_vocabulary_word_by_id(word_id)
        return success_response(
            data=VocabularyWordResponse(**vocabulary_word.model_dump()),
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
    response_model=Union[PaginationResponse[VocabularyWordResponse], ErrorResponse],
    summary="获取vocabulary_word列表", 
    description="获取vocabulary_word列表，支持分页"
)
async def get_vocabulary_word_list(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回的记录数限制"),
    controller: VocabularyWordController = Depends(get_vocabulary_word_controller)
) -> Union[PaginationResponse[VocabularyWordResponse], ErrorResponse]:
    """
    获取vocabulary_word列表
    
    - **skip**: 跳过的记录数（用于分页）
    - **limit**: 返回的最大记录数
    """
    try:
        vocabulary_word_list = await controller.get_all_vocabulary_word(skip=skip, limit=limit)
        total = await controller.count_vocabulary_word()
        return pagination_response(
            data=[VocabularyWordResponse(**item.model_dump()) for item in vocabulary_word_list],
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


@router.get(
    "/book/{book_id}",
    response_model=Union[PaginationResponse[VocabularyWordResponse], ErrorResponse],
    summary="按book_id获取单词列表",
    description="根据book_id获取该词书中的所有单词"
)
async def get_vocabulary_words_by_book(
    book_id: str,
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回的记录数限制"),
    db: Session = Depends(get_db)
) -> Union[PaginationResponse[VocabularyWordResponse], ErrorResponse]:
    """
    根据book_id获取该词书中的所有单词
    
    - **book_id**: 词书的唯一标识符
    - **skip**: 跳过的记录数（用于分页）
    - **limit**: 返回的最大记录数
    """
    try:
        from models.vocabulary_word import VocabularyWord
        
        # 查询该book_id下的所有单词
        query = db.query(VocabularyWord).filter(
            VocabularyWord.book_id == book_id,
            VocabularyWord.is_deleted == 0
        )
        
        total = query.count()
        vocabulary_word_list = query.offset(skip).limit(limit).all()
        
        # 将SQLAlchemy对象转换为字典，使用正确的字段名
        word_responses = []
        for item in vocabulary_word_list:
            word_dict = {
                'word_id': item.word_id,
                'book_id': item.book_id,
                'english_word': item.english_word,
                'phonetic_us': item.phonetic_us,
                'phonetic_uk': item.phonetic_uk,
                'chinese_meaning': item.chinese_meaning,
                'word_image': item.word_image,
                'example_sentence': item.example_sentence,
                'example_translation': item.example_translation,
                'word_type': item.word_type,
                'word_root': item.word_root,
                'english_derivative': item.english_derivative,
                'study_count': item.study_count,
                'is_deleted': item.is_deleted,
                'gmt_create': item.gmt_create,
                'gmt_modified': item.gmt_modified
            }
            word_responses.append(VocabularyWordResponse(**word_dict))
        
        return pagination_response(
            data=word_responses,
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
    "/{word_id}",
    response_model=Union[SuccessResponse[VocabularyWordResponse], ErrorResponse],
    summary="更新vocabulary_word",
    description="根据ID更新特定vocabulary_word的信息"
)
async def update_vocabulary_word(
    word_id: str,
    vocabulary_word_data: VocabularyWordUpdate,
    controller: VocabularyWordController = Depends(get_vocabulary_word_controller)
) -> Union[SuccessResponse[VocabularyWordResponse], ErrorResponse]:
    """
    更新特定vocabulary_word的信息
    
    - **word_id**: vocabulary_word的唯一标识符
    - **vocabulary_word_data**: 更新vocabulary_word的数据（只需要提供要更新的字段）
    """
    try:
        updated_vocabulary_word = await controller.update_vocabulary_word(word_id, vocabulary_word_data)
        return success_response(
            data=VocabularyWordResponse(**updated_vocabulary_word.model_dump()),
            message="vocabulary_word更新成功"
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
    "/{word_id}",
    response_model=Union[SuccessResponse[dict], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="删除vocabulary_word",
    description="根据ID删除特定vocabulary_word"
)
async def delete_vocabulary_word(
    word_id: str,
    controller: VocabularyWordController = Depends(get_vocabulary_word_controller)
) -> Union[SuccessResponse[dict], ErrorResponse]:
    """
    删除特定vocabulary_word
    
    - **word_id**: vocabulary_word的唯一标识符
    """
    try:
        await controller.delete_vocabulary_word(word_id)
        return success_response(
            data={"deleted": True, "word_id": word_id},
            message="vocabulary_word删除成功"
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
