"""
VocabularyBook控制器层
提供vocabulary_book表的基础CRUD操作
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import Depends

from core.database import get_db
from models.vocabulary_book import VocabularyBook
from schemas.vocabulary_book import VocabularyBookCreate, VocabularyBookUpdate, VocabularyBookInDB
from utils.custom_exceptions import ServiceError, NotFoundError, ConflictError


class VocabularyBookController:
    """
    VocabularyBook控制器类
    处理vocabulary_book相关的基础CRUD操作
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_vocabulary_book(self, vocabulary_book_data: VocabularyBookCreate) -> VocabularyBookInDB:
        """
        创建新的vocabulary_book记录
        
        Args:
            vocabulary_book_data: 创建数据
            
        Returns:
            创建的vocabulary_book记录
            
        Raises:
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_vocabulary_book = VocabularyBook(**vocabulary_book_data.model_dump())
            
            self.db.add(db_vocabulary_book)
            self.db.commit()
            self.db.refresh(db_vocabulary_book)
            
            return VocabularyBookInDB.model_validate(db_vocabulary_book)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"创建vocabulary_book失败: {str(e)}")
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"创建vocabulary_book时发生错误: {str(e)}")
    
    async def get_vocabulary_book_by_id(self, book_id: str) -> Optional[VocabularyBookInDB]:
        """
        根据ID获取vocabulary_book记录
        
        Args:
            book_id: vocabulary_book的主键ID
            
        Returns:
            vocabulary_book记录或None
        """
        try:
            db_vocabulary_book = self.db.query(VocabularyBook).filter(VocabularyBook.book_id == book_id).first()
            
            if db_vocabulary_book:
                return VocabularyBookInDB.model_validate(db_vocabulary_book)
            return None
            
        except Exception as e:
            raise ServiceError(f"查询vocabulary_book时发生错误: {str(e)}")
    
    async def get_all_vocabulary_book(
        self, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[VocabularyBookInDB]:
        """
        获取所有vocabulary_book记录（分页）
        
        Args:
            skip: 跳过记录数
            limit: 限制记录数
            
        Returns:
            vocabulary_book记录列表
        """
        try:
            db_vocabulary_book_list = (
                self.db.query(VocabularyBook)
                .offset(skip)
                .limit(limit)
                .all()
            )
            
            return [VocabularyBookInDB.model_validate(item) for item in db_vocabulary_book_list]
            
        except Exception as e:
            raise ServiceError(f"查询vocabulary_book列表时发生错误: {str(e)}")
    
    async def count_vocabulary_book(self) -> int:
        """
        获取vocabulary_book记录总数
        
        Returns:
            vocabulary_book记录总数
            
        Raises:
            ServiceError: 查询错误
        """
        try:
            total = self.db.query(VocabularyBook).count()
            return total
            
        except Exception as e:
            raise ServiceError(f"统计vocabulary_book记录数时发生错误: {str(e)}")
    
    async def update_vocabulary_book(
        self, 
        book_id: str, 
        vocabulary_book_data: VocabularyBookUpdate
    ) -> Optional[VocabularyBookInDB]:
        """
        更新vocabulary_book记录
        
        Args:
            book_id: vocabulary_book的主键ID
            vocabulary_book_data: 更新数据
            
        Returns:
            更新后的vocabulary_book记录或None
            
        Raises:
            NotFoundError: 当记录不存在时
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_vocabulary_book = self.db.query(VocabularyBook).filter(VocabularyBook.book_id == book_id).first()
            
            if not db_vocabulary_book:
                raise NotFoundError(f"VocabularyBook记录不存在: {book_id}")
            
            # 更新字段
            update_data = vocabulary_book_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_vocabulary_book, field, value)
            
            self.db.commit()
            self.db.refresh(db_vocabulary_book)
            
            return VocabularyBookInDB.model_validate(db_vocabulary_book)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"更新vocabulary_book失败: {str(e)}")
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"更新vocabulary_book时发生错误: {str(e)}")
    
    async def delete_vocabulary_book(self, book_id: str) -> bool:
        """
        删除vocabulary_book记录
        
        Args:
            book_id: vocabulary_book的主键ID
            
        Returns:
            是否删除成功
            
        Raises:
            NotFoundError: 当记录不存在时
            ServiceError: 其他服务错误
        """
        try:
            db_vocabulary_book = self.db.query(VocabularyBook).filter(VocabularyBook.book_id == book_id).first()
            
            if not db_vocabulary_book:
                raise NotFoundError(f"VocabularyBook记录不存在: {book_id}")
            
            self.db.delete(db_vocabulary_book)
            self.db.commit()
            
            return True
            
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"删除vocabulary_book时发生错误: {str(e)}")
    


# 创建控制器实例的工厂函数
def get_vocabulary_book_controller(db: Session = Depends(get_db)) -> VocabularyBookController:
    """获取VocabularyBook控制器实例"""
    return VocabularyBookController(db)

# 添加命名兼容性别名（用于下划线表名）
Vocabulary_bookController = VocabularyBookController
