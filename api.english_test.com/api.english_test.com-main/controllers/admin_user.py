"""
AdminUser控制器层
提供admin_user表的基础CRUD操作
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import Depends

from core.database import get_db
from models.admin_user import AdminUser
from schemas.admin_user import AdminUserCreate, AdminUserUpdate, AdminUserInDB
from utils.custom_exceptions import ServiceError, NotFoundError, ConflictError


class AdminUserController:
    """
    AdminUser控制器类
    处理admin_user相关的基础CRUD操作
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_admin_user(self, admin_user_data: AdminUserCreate) -> AdminUserInDB:
        """
        创建新的admin_user记录
        
        Args:
            admin_user_data: 创建数据
            
        Returns:
            创建的admin_user记录
            
        Raises:
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_admin_user = AdminUser(**admin_user_data.model_dump())
            
            self.db.add(db_admin_user)
            self.db.commit()
            self.db.refresh(db_admin_user)
            
            return AdminUserInDB.model_validate(db_admin_user)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"创建admin_user失败: {str(e)}")
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"创建admin_user时发生错误: {str(e)}")
    
    async def get_admin_user_by_id(self, admin_id: str) -> Optional[AdminUserInDB]:
        """
        根据ID获取admin_user记录
        
        Args:
            admin_id: admin_user的主键ID
            
        Returns:
            admin_user记录或None
        """
        try:
            db_admin_user = self.db.query(AdminUser).filter(AdminUser.admin_id == admin_id).first()
            
            if db_admin_user:
                return AdminUserInDB.model_validate(db_admin_user)
            return None
            
        except Exception as e:
            raise ServiceError(f"查询admin_user时发生错误: {str(e)}")
    
    async def get_all_admin_user(
        self, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[AdminUserInDB]:
        """
        获取所有admin_user记录（分页）
        
        Args:
            skip: 跳过记录数
            limit: 限制记录数
            
        Returns:
            admin_user记录列表
        """
        try:
            db_admin_user_list = (
                self.db.query(AdminUser)
                .offset(skip)
                .limit(limit)
                .all()
            )
            
            return [AdminUserInDB.model_validate(item) for item in db_admin_user_list]
            
        except Exception as e:
            raise ServiceError(f"查询admin_user列表时发生错误: {str(e)}")
    
    async def count_admin_user(self) -> int:
        """
        获取admin_user记录总数
        
        Returns:
            admin_user记录总数
            
        Raises:
            ServiceError: 查询错误
        """
        try:
            total = self.db.query(AdminUser).count()
            return total
            
        except Exception as e:
            raise ServiceError(f"统计admin_user记录数时发生错误: {str(e)}")
    
    async def update_admin_user(
        self, 
        admin_id: str, 
        admin_user_data: AdminUserUpdate
    ) -> Optional[AdminUserInDB]:
        """
        更新admin_user记录
        
        Args:
            admin_id: admin_user的主键ID
            admin_user_data: 更新数据
            
        Returns:
            更新后的admin_user记录或None
            
        Raises:
            NotFoundError: 当记录不存在时
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_admin_user = self.db.query(AdminUser).filter(AdminUser.admin_id == admin_id).first()
            
            if not db_admin_user:
                raise NotFoundError(f"AdminUser记录不存在: {admin_id}")
            
            # 更新字段
            update_data = admin_user_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_admin_user, field, value)
            
            self.db.commit()
            self.db.refresh(db_admin_user)
            
            return AdminUserInDB.model_validate(db_admin_user)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"更新admin_user失败: {str(e)}")
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"更新admin_user时发生错误: {str(e)}")
    
    async def delete_admin_user(self, admin_id: str) -> bool:
        """
        删除admin_user记录
        
        Args:
            admin_id: admin_user的主键ID
            
        Returns:
            是否删除成功
            
        Raises:
            NotFoundError: 当记录不存在时
            ServiceError: 其他服务错误
        """
        try:
            db_admin_user = self.db.query(AdminUser).filter(AdminUser.admin_id == admin_id).first()
            
            if not db_admin_user:
                raise NotFoundError(f"AdminUser记录不存在: {admin_id}")
            
            self.db.delete(db_admin_user)
            self.db.commit()
            
            return True
            
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"删除admin_user时发生错误: {str(e)}")
    


# 创建控制器实例的工厂函数
def get_admin_user_controller(db: Session = Depends(get_db)) -> AdminUserController:
    """获取AdminUser控制器实例"""
    return AdminUserController(db)

# 添加命名兼容性别名（用于下划线表名）
Admin_userController = AdminUserController
