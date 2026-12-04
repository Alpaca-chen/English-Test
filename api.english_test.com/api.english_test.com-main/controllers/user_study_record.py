"""
UserStudyRecord控制器层
提供user_study_record表的基础CRUD操作
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import Depends

from core.database import get_db
from models.user_study_record import UserStudyRecord
from schemas.user_study_record import UserStudyRecordCreate, UserStudyRecordUpdate, UserStudyRecordInDB
from utils.custom_exceptions import ServiceError, NotFoundError, ConflictError


class UserStudyRecordController:
    """
    UserStudyRecord控制器类
    处理user_study_record相关的基础CRUD操作
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_user_study_record(self, user_study_record_data: UserStudyRecordCreate) -> UserStudyRecordInDB:
        """
        创建新的user_study_record记录
        
        Args:
            user_study_record_data: 创建数据
            
        Returns:
            创建的user_study_record记录
            
        Raises:
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_user_study_record = UserStudyRecord(**user_study_record_data.model_dump())
            
            self.db.add(db_user_study_record)
            self.db.commit()
            self.db.refresh(db_user_study_record)
            
            return UserStudyRecordInDB.model_validate(db_user_study_record)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"创建user_study_record失败: {str(e)}")
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"创建user_study_record时发生错误: {str(e)}")
    
    async def get_user_study_record_by_id(self, record_id: str) -> Optional[UserStudyRecordInDB]:
        """
        根据ID获取user_study_record记录
        
        Args:
            record_id: user_study_record的主键ID
            
        Returns:
            user_study_record记录或None
        """
        try:
            db_user_study_record = self.db.query(UserStudyRecord).filter(UserStudyRecord.record_id == record_id).first()
            
            if db_user_study_record:
                return UserStudyRecordInDB.model_validate(db_user_study_record)
            return None
            
        except Exception as e:
            raise ServiceError(f"查询user_study_record时发生错误: {str(e)}")
    
    async def get_all_user_study_record(
        self, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[UserStudyRecordInDB]:
        """
        获取所有user_study_record记录（分页）
        
        Args:
            skip: 跳过记录数
            limit: 限制记录数
            
        Returns:
            user_study_record记录列表
        """
        try:
            db_user_study_record_list = (
                self.db.query(UserStudyRecord)
                .offset(skip)
                .limit(limit)
                .all()
            )
            
            return [UserStudyRecordInDB.model_validate(item) for item in db_user_study_record_list]
            
        except Exception as e:
            raise ServiceError(f"查询user_study_record列表时发生错误: {str(e)}")
    
    async def count_user_study_record(self) -> int:
        """
        获取user_study_record记录总数
        
        Returns:
            user_study_record记录总数
            
        Raises:
            ServiceError: 查询错误
        """
        try:
            total = self.db.query(UserStudyRecord).count()
            return total
            
        except Exception as e:
            raise ServiceError(f"统计user_study_record记录数时发生错误: {str(e)}")
    
    async def update_user_study_record(
        self, 
        record_id: str, 
        user_study_record_data: UserStudyRecordUpdate
    ) -> Optional[UserStudyRecordInDB]:
        """
        更新user_study_record记录
        
        Args:
            record_id: user_study_record的主键ID
            user_study_record_data: 更新数据
            
        Returns:
            更新后的user_study_record记录或None
            
        Raises:
            NotFoundError: 当记录不存在时
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_user_study_record = self.db.query(UserStudyRecord).filter(UserStudyRecord.record_id == record_id).first()
            
            if not db_user_study_record:
                raise NotFoundError(f"UserStudyRecord记录不存在: {record_id}")
            
            # 更新字段
            update_data = user_study_record_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_user_study_record, field, value)
            
            self.db.commit()
            self.db.refresh(db_user_study_record)
            
            return UserStudyRecordInDB.model_validate(db_user_study_record)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"更新user_study_record失败: {str(e)}")
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"更新user_study_record时发生错误: {str(e)}")
    
    async def delete_user_study_record(self, record_id: str) -> bool:
        """
        删除user_study_record记录
        
        Args:
            record_id: user_study_record的主键ID
            
        Returns:
            是否删除成功
            
        Raises:
            NotFoundError: 当记录不存在时
            ServiceError: 其他服务错误
        """
        try:
            db_user_study_record = self.db.query(UserStudyRecord).filter(UserStudyRecord.record_id == record_id).first()
            
            if not db_user_study_record:
                raise NotFoundError(f"UserStudyRecord记录不存在: {record_id}")
            
            self.db.delete(db_user_study_record)
            self.db.commit()
            
            return True
            
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"删除user_study_record时发生错误: {str(e)}")
    


# 创建控制器实例的工厂函数
def get_user_study_record_controller(db: Session = Depends(get_db)) -> UserStudyRecordController:
    """获取UserStudyRecord控制器实例"""
    return UserStudyRecordController(db)

# 添加命名兼容性别名（用于下划线表名）
User_study_recordController = UserStudyRecordController
