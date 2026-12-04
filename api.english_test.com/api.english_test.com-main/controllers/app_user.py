"""
AppUser控制器层
提供app_user表的基础CRUD操作
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import Depends

from core.database import get_db
from models.app_user import AppUser
from schemas.app_user import AppUserCreate, AppUserUpdate, AppUserInDB
from utils.custom_exceptions import ServiceError, NotFoundError, ConflictError


class AppUserController:
    """
    AppUser控制器类
    处理app_user相关的基础CRUD操作
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_app_user(self, app_user_data: AppUserCreate) -> AppUserInDB:
        """
        创建新的app_user记录
        
        Args:
            app_user_data: 创建数据
            
        Returns:
            创建的app_user记录
            
        Raises:
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_app_user = AppUser(**app_user_data.model_dump())
            
            self.db.add(db_app_user)
            self.db.commit()
            self.db.refresh(db_app_user)
            
            return AppUserInDB.model_validate(db_app_user)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"创建app_user失败: {str(e)}")
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"创建app_user时发生错误: {str(e)}")
    
    async def get_app_user_by_id(self, user_id: str) -> Optional[AppUserInDB]:
        """
        根据ID获取app_user记录
        
        Args:
            user_id: app_user的主键ID
            
        Returns:
            app_user记录或None
        """
        try:
            db_app_user = self.db.query(AppUser).filter(AppUser.user_id == user_id).first()
            
            if db_app_user:
                return AppUserInDB.model_validate(db_app_user)
            return None
            
        except Exception as e:
            raise ServiceError(f"查询app_user时发生错误: {str(e)}")
    
    async def get_all_app_user(
        self, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[AppUserInDB]:
        """
        获取所有app_user记录（分页）
        
        Args:
            skip: 跳过记录数
            limit: 限制记录数
            
        Returns:
            app_user记录列表
        """
        try:
            db_app_user_list = (
                self.db.query(AppUser)
                .offset(skip)
                .limit(limit)
                .all()
            )
            
            return [AppUserInDB.model_validate(item) for item in db_app_user_list]
            
        except Exception as e:
            raise ServiceError(f"查询app_user列表时发生错误: {str(e)}")
    
    async def count_app_user(self) -> int:
        """
        获取app_user记录总数
        
        Returns:
            app_user记录总数
            
        Raises:
            ServiceError: 查询错误
        """
        try:
            total = self.db.query(AppUser).count()
            return total
            
        except Exception as e:
            raise ServiceError(f"统计app_user记录数时发生错误: {str(e)}")
    
    async def update_app_user(
        self, 
        user_id: str, 
        app_user_data: AppUserUpdate
    ) -> Optional[AppUserInDB]:
        """
        更新app_user记录
        
        Args:
            user_id: app_user的主键ID
            app_user_data: 更新数据
            
        Returns:
            更新后的app_user记录或None
            
        Raises:
            NotFoundError: 当记录不存在时
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_app_user = self.db.query(AppUser).filter(AppUser.user_id == user_id).first()
            
            if not db_app_user:
                raise NotFoundError(f"AppUser记录不存在: {user_id}")
            
            # 更新字段
            update_data = app_user_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_app_user, field, value)
            
            self.db.commit()
            self.db.refresh(db_app_user)
            
            return AppUserInDB.model_validate(db_app_user)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"更新app_user失败: {str(e)}")
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"更新app_user时发生错误: {str(e)}")
    
    async def delete_app_user(self, user_id: str) -> bool:
        """
        删除app_user记录
        
        Args:
            user_id: app_user的主键ID
            
        Returns:
            是否删除成功
            
        Raises:
            NotFoundError: 当记录不存在时
            ServiceError: 其他服务错误
        """
        try:
            db_app_user = self.db.query(AppUser).filter(AppUser.user_id == user_id).first()
            
            if not db_app_user:
                raise NotFoundError(f"AppUser记录不存在: {user_id}")
            
            self.db.delete(db_app_user)
            self.db.commit()
            
            return True
            
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"删除app_user时发生错误: {str(e)}")
    


# 创建控制器实例的工厂函数
def get_app_user_controller(db: Session = Depends(get_db)) -> AppUserController:
    """获取AppUser控制器实例"""
    return AppUserController(db)

# 添加命名兼容性别名（用于下划线表名）
App_userController = AppUserController
