"""
SearchSuggestionLog控制器层
提供search_suggestion_log表的基础CRUD操作
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import Depends

from core.database import get_db
from models.search_suggestion_log import SearchSuggestionLog
from schemas.search_suggestion_log import SearchSuggestionLogCreate, SearchSuggestionLogUpdate, SearchSuggestionLogInDB
from utils.custom_exceptions import ServiceError, NotFoundError, ConflictError


class SearchSuggestionLogController:
    """
    SearchSuggestionLog控制器类
    处理search_suggestion_log相关的基础CRUD操作
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_search_suggestion_log(self, search_suggestion_log_data: SearchSuggestionLogCreate) -> SearchSuggestionLogInDB:
        """
        创建新的search_suggestion_log记录
        
        Args:
            search_suggestion_log_data: 创建数据
            
        Returns:
            创建的search_suggestion_log记录
            
        Raises:
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_search_suggestion_log = SearchSuggestionLog(**search_suggestion_log_data.model_dump())
            
            self.db.add(db_search_suggestion_log)
            self.db.commit()
            self.db.refresh(db_search_suggestion_log)
            
            return SearchSuggestionLogInDB.model_validate(db_search_suggestion_log)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"创建search_suggestion_log失败: {str(e)}")
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"创建search_suggestion_log时发生错误: {str(e)}")
    
    async def get_search_suggestion_log_by_id(self, log_id: str) -> Optional[SearchSuggestionLogInDB]:
        """
        根据ID获取search_suggestion_log记录
        
        Args:
            log_id: search_suggestion_log的主键ID
            
        Returns:
            search_suggestion_log记录或None
        """
        try:
            db_search_suggestion_log = self.db.query(SearchSuggestionLog).filter(SearchSuggestionLog.log_id == log_id).first()
            
            if db_search_suggestion_log:
                return SearchSuggestionLogInDB.model_validate(db_search_suggestion_log)
            return None
            
        except Exception as e:
            raise ServiceError(f"查询search_suggestion_log时发生错误: {str(e)}")
    
    async def get_all_search_suggestion_log(
        self, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[SearchSuggestionLogInDB]:
        """
        获取所有search_suggestion_log记录（分页）
        
        Args:
            skip: 跳过记录数
            limit: 限制记录数
            
        Returns:
            search_suggestion_log记录列表
        """
        try:
            db_search_suggestion_log_list = (
                self.db.query(SearchSuggestionLog)
                .offset(skip)
                .limit(limit)
                .all()
            )
            
            return [SearchSuggestionLogInDB.model_validate(item) for item in db_search_suggestion_log_list]
            
        except Exception as e:
            raise ServiceError(f"查询search_suggestion_log列表时发生错误: {str(e)}")
    
    async def count_search_suggestion_log(self) -> int:
        """
        获取search_suggestion_log记录总数
        
        Returns:
            search_suggestion_log记录总数
            
        Raises:
            ServiceError: 查询错误
        """
        try:
            total = self.db.query(SearchSuggestionLog).count()
            return total
            
        except Exception as e:
            raise ServiceError(f"统计search_suggestion_log记录数时发生错误: {str(e)}")
    
    async def update_search_suggestion_log(
        self, 
        log_id: str, 
        search_suggestion_log_data: SearchSuggestionLogUpdate
    ) -> Optional[SearchSuggestionLogInDB]:
        """
        更新search_suggestion_log记录
        
        Args:
            log_id: search_suggestion_log的主键ID
            search_suggestion_log_data: 更新数据
            
        Returns:
            更新后的search_suggestion_log记录或None
            
        Raises:
            NotFoundError: 当记录不存在时
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_search_suggestion_log = self.db.query(SearchSuggestionLog).filter(SearchSuggestionLog.log_id == log_id).first()
            
            if not db_search_suggestion_log:
                raise NotFoundError(f"SearchSuggestionLog记录不存在: {log_id}")
            
            # 更新字段
            update_data = search_suggestion_log_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_search_suggestion_log, field, value)
            
            self.db.commit()
            self.db.refresh(db_search_suggestion_log)
            
            return SearchSuggestionLogInDB.model_validate(db_search_suggestion_log)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"更新search_suggestion_log失败: {str(e)}")
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"更新search_suggestion_log时发生错误: {str(e)}")
    
    async def delete_search_suggestion_log(self, log_id: str) -> bool:
        """
        删除search_suggestion_log记录
        
        Args:
            log_id: search_suggestion_log的主键ID
            
        Returns:
            是否删除成功
            
        Raises:
            NotFoundError: 当记录不存在时
            ServiceError: 其他服务错误
        """
        try:
            db_search_suggestion_log = self.db.query(SearchSuggestionLog).filter(SearchSuggestionLog.log_id == log_id).first()
            
            if not db_search_suggestion_log:
                raise NotFoundError(f"SearchSuggestionLog记录不存在: {log_id}")
            
            self.db.delete(db_search_suggestion_log)
            self.db.commit()
            
            return True
            
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"删除search_suggestion_log时发生错误: {str(e)}")
    


# 创建控制器实例的工厂函数
def get_search_suggestion_log_controller(db: Session = Depends(get_db)) -> SearchSuggestionLogController:
    """获取SearchSuggestionLog控制器实例"""
    return SearchSuggestionLogController(db)

# 添加命名兼容性别名（用于下划线表名）
Search_suggestion_logController = SearchSuggestionLogController
