"""
UserDailyStatistics控制器层
提供user_daily_statistics表的基础CRUD操作
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import Depends

from core.database import get_db
from models.user_daily_statistics import UserDailyStatistics
from schemas.user_daily_statistics import UserDailyStatisticsCreate, UserDailyStatisticsUpdate, UserDailyStatisticsInDB
from utils.custom_exceptions import ServiceError, NotFoundError, ConflictError


class UserDailyStatisticsController:
    """
    UserDailyStatistics控制器类
    处理user_daily_statistics相关的基础CRUD操作
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_user_daily_statistics(self, user_daily_statistics_data: UserDailyStatisticsCreate) -> UserDailyStatisticsInDB:
        """
        创建新的user_daily_statistics记录
        
        Args:
            user_daily_statistics_data: 创建数据
            
        Returns:
            创建的user_daily_statistics记录
            
        Raises:
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_user_daily_statistics = UserDailyStatistics(**user_daily_statistics_data.model_dump())
            
            self.db.add(db_user_daily_statistics)
            self.db.commit()
            self.db.refresh(db_user_daily_statistics)
            
            return UserDailyStatisticsInDB.model_validate(db_user_daily_statistics)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"创建user_daily_statistics失败: {str(e)}")
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"创建user_daily_statistics时发生错误: {str(e)}")
    
    async def get_user_daily_statistics_by_id(self, stat_id: str) -> Optional[UserDailyStatisticsInDB]:
        """
        根据ID获取user_daily_statistics记录
        
        Args:
            stat_id: user_daily_statistics的主键ID
            
        Returns:
            user_daily_statistics记录或None
        """
        try:
            db_user_daily_statistics = self.db.query(UserDailyStatistics).filter(UserDailyStatistics.stat_id == stat_id).first()
            
            if db_user_daily_statistics:
                return UserDailyStatisticsInDB.model_validate(db_user_daily_statistics)
            return None
            
        except Exception as e:
            raise ServiceError(f"查询user_daily_statistics时发生错误: {str(e)}")
    
    async def get_all_user_daily_statistics(
        self, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[UserDailyStatisticsInDB]:
        """
        获取所有user_daily_statistics记录（分页）
        
        Args:
            skip: 跳过记录数
            limit: 限制记录数
            
        Returns:
            user_daily_statistics记录列表
        """
        try:
            db_user_daily_statistics_list = (
                self.db.query(UserDailyStatistics)
                .offset(skip)
                .limit(limit)
                .all()
            )
            
            return [UserDailyStatisticsInDB.model_validate(item) for item in db_user_daily_statistics_list]
            
        except Exception as e:
            raise ServiceError(f"查询user_daily_statistics列表时发生错误: {str(e)}")
    
    async def count_user_daily_statistics(self) -> int:
        """
        获取user_daily_statistics记录总数
        
        Returns:
            user_daily_statistics记录总数
            
        Raises:
            ServiceError: 查询错误
        """
        try:
            total = self.db.query(UserDailyStatistics).count()
            return total
            
        except Exception as e:
            raise ServiceError(f"统计user_daily_statistics记录数时发生错误: {str(e)}")
    
    async def update_user_daily_statistics(
        self, 
        stat_id: str, 
        user_daily_statistics_data: UserDailyStatisticsUpdate
    ) -> Optional[UserDailyStatisticsInDB]:
        """
        更新user_daily_statistics记录
        
        Args:
            stat_id: user_daily_statistics的主键ID
            user_daily_statistics_data: 更新数据
            
        Returns:
            更新后的user_daily_statistics记录或None
            
        Raises:
            NotFoundError: 当记录不存在时
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_user_daily_statistics = self.db.query(UserDailyStatistics).filter(UserDailyStatistics.stat_id == stat_id).first()
            
            if not db_user_daily_statistics:
                raise NotFoundError(f"UserDailyStatistics记录不存在: {stat_id}")
            
            # 更新字段
            update_data = user_daily_statistics_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_user_daily_statistics, field, value)
            
            self.db.commit()
            self.db.refresh(db_user_daily_statistics)
            
            return UserDailyStatisticsInDB.model_validate(db_user_daily_statistics)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"更新user_daily_statistics失败: {str(e)}")
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"更新user_daily_statistics时发生错误: {str(e)}")
    
    async def delete_user_daily_statistics(self, stat_id: str) -> bool:
        """
        删除user_daily_statistics记录
        
        Args:
            stat_id: user_daily_statistics的主键ID
            
        Returns:
            是否删除成功
            
        Raises:
            NotFoundError: 当记录不存在时
            ServiceError: 其他服务错误
        """
        try:
            db_user_daily_statistics = self.db.query(UserDailyStatistics).filter(UserDailyStatistics.stat_id == stat_id).first()
            
            if not db_user_daily_statistics:
                raise NotFoundError(f"UserDailyStatistics记录不存在: {stat_id}")
            
            self.db.delete(db_user_daily_statistics)
            self.db.commit()
            
            return True
            
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"删除user_daily_statistics时发生错误: {str(e)}")
    


# 创建控制器实例的工厂函数
def get_user_daily_statistics_controller(db: Session = Depends(get_db)) -> UserDailyStatisticsController:
    """获取UserDailyStatistics控制器实例"""
    return UserDailyStatisticsController(db)

# 添加命名兼容性别名（用于下划线表名）
User_daily_statisticsController = UserDailyStatisticsController
