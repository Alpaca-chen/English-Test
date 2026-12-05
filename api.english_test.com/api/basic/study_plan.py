"""
StudyPlan 基础CRUD API路由 - 模板生成，请勿手动修改
提供study_plan的基础RESTful API接口

⚠️ 注意：此文件由模板自动生成，表结构变化时会被覆盖
⚠️ 复杂业务逻辑接口请在 api/business/study_plan_business.py 中定义
"""

from typing import List, Union
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.study_plan import (
    StudyPlanCreate, StudyPlanUpdate, 
    StudyPlanInDB, StudyPlanResponse
)
from schemas.response import SuccessResponse, ErrorResponse, PaginationResponse, success_response, error_response, pagination_response
from controllers.study_plan import get_study_plan_controller, StudyPlanController
from utils.custom_exceptions import NotFoundError, ConflictError, ServiceError
from utils.response_code import ResponseCode

router = APIRouter(
    prefix="/study_plan",
    tags=["study_plan-basic"],  # 标记为基础CRUD接口
    responses={404: {"description": "Not found"}}
)


@router.post(
    "/", 
    response_model=Union[SuccessResponse[StudyPlanResponse], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="创建study_plan",
    description="创建一个新的study_plan记录"
)
async def create_study_plan(
    study_plan_data: StudyPlanCreate,
    controller: StudyPlanController = Depends(get_study_plan_controller)
) -> Union[SuccessResponse[StudyPlanResponse], ErrorResponse]:
    """
    创建新的study_plan记录
    
    - **study_plan_data**: 创建study_plan所需的数据
    """
    try:
        new_study_plan = await controller.create_study_plan(study_plan_data)
        return success_response(
            data=StudyPlanResponse(**new_study_plan.model_dump()),
            message="study_plan创建成功"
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
    "/{plan_id}", 
    response_model=Union[SuccessResponse[StudyPlanResponse], ErrorResponse],
    summary="获取study_plan详情",
    description="根据ID获取特定study_plan的详细信息"
)
async def get_study_plan(
    plan_id: str,
    controller: StudyPlanController = Depends(get_study_plan_controller)
) -> Union[SuccessResponse[StudyPlanResponse], ErrorResponse]:
    """
    获取特定study_plan的详细信息
    
    - **plan_id**: study_plan的唯一标识符
    """
    try:
        study_plan = await controller.get_study_plan_by_id(plan_id)
        return success_response(
            data=StudyPlanResponse(**study_plan.model_dump()),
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
    response_model=Union[PaginationResponse[StudyPlanResponse], ErrorResponse],
    summary="获取study_plan列表", 
    description="获取study_plan列表，支持分页"
)
async def get_study_plan_list(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回的记录数限制"),
    controller: StudyPlanController = Depends(get_study_plan_controller)
) -> Union[PaginationResponse[StudyPlanResponse], ErrorResponse]:
    """
    获取study_plan列表
    
    - **skip**: 跳过的记录数（用于分页）
    - **limit**: 返回的最大记录数
    """
    try:
        study_plan_list = await controller.get_all_study_plan(skip=skip, limit=limit)
        total = await controller.count_study_plan()
        return pagination_response(
            data=[StudyPlanResponse(**item.model_dump()) for item in study_plan_list],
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
    "/{plan_id}",
    response_model=Union[SuccessResponse[StudyPlanResponse], ErrorResponse],
    summary="更新study_plan",
    description="根据ID更新特定study_plan的信息"
)
async def update_study_plan(
    plan_id: str,
    study_plan_data: StudyPlanUpdate,
    controller: StudyPlanController = Depends(get_study_plan_controller)
) -> Union[SuccessResponse[StudyPlanResponse], ErrorResponse]:
    """
    更新特定study_plan的信息
    
    - **plan_id**: study_plan的唯一标识符
    - **study_plan_data**: 更新study_plan的数据（只需要提供要更新的字段）
    """
    try:
        updated_study_plan = await controller.update_study_plan(plan_id, study_plan_data)
        return success_response(
            data=StudyPlanResponse(**updated_study_plan.model_dump()),
            message="study_plan更新成功"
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
    "/{plan_id}",
    response_model=Union[SuccessResponse[dict], ErrorResponse],
    status_code=status.HTTP_200_OK,
    summary="删除study_plan",
    description="根据ID删除特定study_plan"
)
async def delete_study_plan(
    plan_id: str,
    controller: StudyPlanController = Depends(get_study_plan_controller)
) -> Union[SuccessResponse[dict], ErrorResponse]:
    """
    删除特定study_plan
    
    - **plan_id**: study_plan的唯一标识符
    """
    try:
        await controller.delete_study_plan(plan_id)
        return success_response(
            data={"deleted": True, "plan_id": plan_id},
            message="study_plan删除成功"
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
