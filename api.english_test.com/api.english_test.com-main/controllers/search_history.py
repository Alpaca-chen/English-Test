"""
SearchHistory控制器层
提供search_history表的基础CRUD操作
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import Depends

from core.database import get_db
from models.search_history import SearchHistory
from schemas.search_history import SearchHistoryCreate, SearchHistoryUpdate, SearchHistoryInDB
from utils.custom_exceptions import ServiceError, NotFoundError, ConflictError


class SearchHistoryController:
    """
    SearchHistory控制器类
    处理search_history相关的基础CRUD操作
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_search_history(self, search_history_data: SearchHistoryCreate) -> SearchHistoryInDB:
        """
        创建新的search_history记录
        
        Args:
            search_history_data: 创建数据
            
        Returns:
            创建的search_history记录
            
        Raises:
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_search_history = SearchHistory(**search_history_data.model_dump())
            
            self.db.add(db_search_history)
            self.db.commit()
            self.db.refresh(db_search_history)
            
            return SearchHistoryInDB.model_validate(db_search_history)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"创建search_history失败: {str(e)}")
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"创建search_history时发生错误: {str(e)}")
    
    async def get_search_history_by_id(self, search_id: str) -> Optional[SearchHistoryInDB]:
        """
        根据ID获取search_history记录
        
        Args:
            search_id: search_history的主键ID
            
        Returns:
            search_history记录或None
        """
        try:
            db_search_history = self.db.query(SearchHistory).filter(SearchHistory.search_id == search_id).first()
            
            if db_search_history:
                return SearchHistoryInDB.model_validate(db_search_history)
            return None
            
        except Exception as e:
            raise ServiceError(f"查询search_history时发生错误: {str(e)}")
    
    async def get_all_search_history(
        self, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[SearchHistoryInDB]:
        """
        获取所有search_history记录（分页）
        
        Args:
            skip: 跳过记录数
            limit: 限制记录数
            
        Returns:
            search_history记录列表
        """
        try:
            db_search_history_list = (
                self.db.query(SearchHistory)
                .offset(skip)
                .limit(limit)
                .all()
            )
            
            return [SearchHistoryInDB.model_validate(item) for item in db_search_history_list]
            
        except Exception as e:
            raise ServiceError(f"查询search_history列表时发生错误: {str(e)}")
    
    async def count_search_history(self) -> int:
        """
        获取search_history记录总数
        
        Returns:
            search_history记录总数
            
        Raises:
            ServiceError: 查询错误
        """
        try:
            total = self.db.query(SearchHistory).count()
            return total
            
        except Exception as e:
            raise ServiceError(f"统计search_history记录数时发生错误: {str(e)}")
    
    async def update_search_history(
        self, 
        search_id: str, 
        search_history_data: SearchHistoryUpdate
    ) -> Optional[SearchHistoryInDB]:
        """
        更新search_history记录
        
        Args:
            search_id: search_history的主键ID
            search_history_data: 更新数据
            
        Returns:
            更新后的search_history记录或None
            
        Raises:
            NotFoundError: 当记录不存在时
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_search_history = self.db.query(SearchHistory).filter(SearchHistory.search_id == search_id).first()
            
            if not db_search_history:
                raise NotFoundError(f"SearchHistory记录不存在: {search_id}")
            
            # 更新字段
            update_data = search_history_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_search_history, field, value)
            
            self.db.commit()
            self.db.refresh(db_search_history)
            
            return SearchHistoryInDB.model_validate(db_search_history)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"更新search_history失败: {str(e)}")
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"更新search_history时发生错误: {str(e)}")
    
    async def delete_search_history(self, search_id: str) -> bool:
        """
        删除search_history记录
        
        Args:
            search_id: search_history的主键ID
            
        Returns:
            是否删除成功
            
        Raises:
            NotFoundError: 当记录不存在时
            ServiceError: 其他服务错误
        """
        try:
            db_search_history = self.db.query(SearchHistory).filter(SearchHistory.search_id == search_id).first()
            
            if not db_search_history:
                raise NotFoundError(f"SearchHistory记录不存在: {search_id}")
            
            self.db.delete(db_search_history)
            self.db.commit()
            
            return True
            
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"删除search_history时发生错误: {str(e)}")
    


# 创建控制器实例的工厂函数
def get_search_history_controller(db: Session = Depends(get_db)) -> SearchHistoryController:
    """获取SearchHistory控制器实例"""
    return SearchHistoryController(db)

# 添加命名兼容性别名（用于下划线表名）
Search_historyController = SearchHistoryController
