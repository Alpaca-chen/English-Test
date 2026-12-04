"""
StudyPlan控制器层
提供study_plan表的基础CRUD操作
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import Depends

from core.database import get_db
from models.study_plan import StudyPlan
from schemas.study_plan import StudyPlanCreate, StudyPlanUpdate, StudyPlanInDB
from utils.custom_exceptions import ServiceError, NotFoundError, ConflictError


class StudyPlanController:
    """
    StudyPlan控制器类
    处理study_plan相关的基础CRUD操作
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_study_plan(self, study_plan_data: StudyPlanCreate) -> StudyPlanInDB:
        """
        创建新的study_plan记录
        
        Args:
            study_plan_data: 创建数据
            
        Returns:
            创建的study_plan记录
            
        Raises:
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_study_plan = StudyPlan(**study_plan_data.model_dump())
            
            self.db.add(db_study_plan)
            self.db.commit()
            self.db.refresh(db_study_plan)
            
            return StudyPlanInDB.model_validate(db_study_plan)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"创建study_plan失败: {str(e)}")
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"创建study_plan时发生错误: {str(e)}")
    
    async def get_study_plan_by_id(self, plan_id: str) -> Optional[StudyPlanInDB]:
        """
        根据ID获取study_plan记录
        
        Args:
            plan_id: study_plan的主键ID
            
        Returns:
            study_plan记录或None
        """
        try:
            db_study_plan = self.db.query(StudyPlan).filter(StudyPlan.plan_id == plan_id).first()
            
            if db_study_plan:
                return StudyPlanInDB.model_validate(db_study_plan)
            return None
            
        except Exception as e:
            raise ServiceError(f"查询study_plan时发生错误: {str(e)}")
    
    async def get_all_study_plan(
        self, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[StudyPlanInDB]:
        """
        获取所有study_plan记录（分页）
        
        Args:
            skip: 跳过记录数
            limit: 限制记录数
            
        Returns:
            study_plan记录列表
        """
        try:
            db_study_plan_list = (
                self.db.query(StudyPlan)
                .offset(skip)
                .limit(limit)
                .all()
            )
            
            return [StudyPlanInDB.model_validate(item) for item in db_study_plan_list]
            
        except Exception as e:
            raise ServiceError(f"查询study_plan列表时发生错误: {str(e)}")
    
    async def count_study_plan(self) -> int:
        """
        获取study_plan记录总数
        
        Returns:
            study_plan记录总数
            
        Raises:
            ServiceError: 查询错误
        """
        try:
            total = self.db.query(StudyPlan).count()
            return total
            
        except Exception as e:
            raise ServiceError(f"统计study_plan记录数时发生错误: {str(e)}")
    
    async def update_study_plan(
        self, 
        plan_id: str, 
        study_plan_data: StudyPlanUpdate
    ) -> Optional[StudyPlanInDB]:
        """
        更新study_plan记录
        
        Args:
            plan_id: study_plan的主键ID
            study_plan_data: 更新数据
            
        Returns:
            更新后的study_plan记录或None
            
        Raises:
            NotFoundError: 当记录不存在时
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_study_plan = self.db.query(StudyPlan).filter(StudyPlan.plan_id == plan_id).first()
            
            if not db_study_plan:
                raise NotFoundError(f"StudyPlan记录不存在: {plan_id}")
            
            # 更新字段
            update_data = study_plan_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_study_plan, field, value)
            
            self.db.commit()
            self.db.refresh(db_study_plan)
            
            return StudyPlanInDB.model_validate(db_study_plan)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"更新study_plan失败: {str(e)}")
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"更新study_plan时发生错误: {str(e)}")
    
    async def delete_study_plan(self, plan_id: str) -> bool:
        """
        删除study_plan记录
        
        Args:
            plan_id: study_plan的主键ID
            
        Returns:
            是否删除成功
            
        Raises:
            NotFoundError: 当记录不存在时
            ServiceError: 其他服务错误
        """
        try:
            db_study_plan = self.db.query(StudyPlan).filter(StudyPlan.plan_id == plan_id).first()
            
            if not db_study_plan:
                raise NotFoundError(f"StudyPlan记录不存在: {plan_id}")
            
            self.db.delete(db_study_plan)
            self.db.commit()
            
            return True
            
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"删除study_plan时发生错误: {str(e)}")
    


# 创建控制器实例的工厂函数
def get_study_plan_controller(db: Session = Depends(get_db)) -> StudyPlanController:
    """获取StudyPlan控制器实例"""
    return StudyPlanController(db)

# 添加命名兼容性别名（用于下划线表名）
Study_planController = StudyPlanController
