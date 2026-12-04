"""
VocabularyWord控制器层
提供vocabulary_word表的基础CRUD操作
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import Depends

from core.database import get_db
from models.vocabulary_word import VocabularyWord
from schemas.vocabulary_word import VocabularyWordCreate, VocabularyWordUpdate, VocabularyWordInDB
from utils.custom_exceptions import ServiceError, NotFoundError, ConflictError


class VocabularyWordController:
    """
    VocabularyWord控制器类
    处理vocabulary_word相关的基础CRUD操作
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_vocabulary_word(self, vocabulary_word_data: VocabularyWordCreate) -> VocabularyWordInDB:
        """
        创建新的vocabulary_word记录
        
        Args:
            vocabulary_word_data: 创建数据
            
        Returns:
            创建的vocabulary_word记录
            
        Raises:
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_vocabulary_word = VocabularyWord(**vocabulary_word_data.model_dump())
            
            self.db.add(db_vocabulary_word)
            self.db.commit()
            self.db.refresh(db_vocabulary_word)
            
            return VocabularyWordInDB.model_validate(db_vocabulary_word)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"创建vocabulary_word失败: {str(e)}")
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"创建vocabulary_word时发生错误: {str(e)}")
    
    async def get_vocabulary_word_by_id(self, word_id: str) -> Optional[VocabularyWordInDB]:
        """
        根据ID获取vocabulary_word记录
        
        Args:
            word_id: vocabulary_word的主键ID
            
        Returns:
            vocabulary_word记录或None
        """
        try:
            db_vocabulary_word = self.db.query(VocabularyWord).filter(VocabularyWord.word_id == word_id).first()
            
            if db_vocabulary_word:
                return VocabularyWordInDB.model_validate(db_vocabulary_word)
            return None
            
        except Exception as e:
            raise ServiceError(f"查询vocabulary_word时发生错误: {str(e)}")
    
    async def get_all_vocabulary_word(
        self, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[VocabularyWordInDB]:
        """
        获取所有vocabulary_word记录（分页）
        
        Args:
            skip: 跳过记录数
            limit: 限制记录数
            
        Returns:
            vocabulary_word记录列表
        """
        try:
            db_vocabulary_word_list = (
                self.db.query(VocabularyWord)
                .offset(skip)
                .limit(limit)
                .all()
            )
            
            return [VocabularyWordInDB.model_validate(item) for item in db_vocabulary_word_list]
            
        except Exception as e:
            raise ServiceError(f"查询vocabulary_word列表时发生错误: {str(e)}")
    
    async def count_vocabulary_word(self) -> int:
        """
        获取vocabulary_word记录总数
        
        Returns:
            vocabulary_word记录总数
            
        Raises:
            ServiceError: 查询错误
        """
        try:
            total = self.db.query(VocabularyWord).count()
            return total
            
        except Exception as e:
            raise ServiceError(f"统计vocabulary_word记录数时发生错误: {str(e)}")
    
    async def update_vocabulary_word(
        self, 
        word_id: str, 
        vocabulary_word_data: VocabularyWordUpdate
    ) -> Optional[VocabularyWordInDB]:
        """
        更新vocabulary_word记录
        
        Args:
            word_id: vocabulary_word的主键ID
            vocabulary_word_data: 更新数据
            
        Returns:
            更新后的vocabulary_word记录或None
            
        Raises:
            NotFoundError: 当记录不存在时
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_vocabulary_word = self.db.query(VocabularyWord).filter(VocabularyWord.word_id == word_id).first()
            
            if not db_vocabulary_word:
                raise NotFoundError(f"VocabularyWord记录不存在: {word_id}")
            
            # 更新字段
            update_data = vocabulary_word_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_vocabulary_word, field, value)
            
            self.db.commit()
            self.db.refresh(db_vocabulary_word)
            
            return VocabularyWordInDB.model_validate(db_vocabulary_word)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"更新vocabulary_word失败: {str(e)}")
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"更新vocabulary_word时发生错误: {str(e)}")
    
    async def delete_vocabulary_word(self, word_id: str) -> bool:
        """
        删除vocabulary_word记录
        
        Args:
            word_id: vocabulary_word的主键ID
            
        Returns:
            是否删除成功
            
        Raises:
            NotFoundError: 当记录不存在时
            ServiceError: 其他服务错误
        """
        try:
            db_vocabulary_word = self.db.query(VocabularyWord).filter(VocabularyWord.word_id == word_id).first()
            
            if not db_vocabulary_word:
                raise NotFoundError(f"VocabularyWord记录不存在: {word_id}")
            
            self.db.delete(db_vocabulary_word)
            self.db.commit()
            
            return True
            
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"删除vocabulary_word时发生错误: {str(e)}")
    


# 创建控制器实例的工厂函数
def get_vocabulary_word_controller(db: Session = Depends(get_db)) -> VocabularyWordController:
    """获取VocabularyWord控制器实例"""
    return VocabularyWordController(db)

# 添加命名兼容性别名（用于下划线表名）
Vocabulary_wordController = VocabularyWordController
