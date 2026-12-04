"""
DailySentence控制器层
提供daily_sentence表的基础CRUD操作
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import Depends

from core.database import get_db
from models.daily_sentence import DailySentence
from schemas.daily_sentence import DailySentenceCreate, DailySentenceUpdate, DailySentenceInDB
from utils.custom_exceptions import ServiceError, NotFoundError, ConflictError


class DailySentenceController:
    """
    DailySentence控制器类
    处理daily_sentence相关的基础CRUD操作
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_daily_sentence(self, daily_sentence_data: DailySentenceCreate) -> DailySentenceInDB:
        """
        创建新的daily_sentence记录
        
        Args:
            daily_sentence_data: 创建数据
            
        Returns:
            创建的daily_sentence记录
            
        Raises:
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_daily_sentence = DailySentence(**daily_sentence_data.model_dump())
            
            self.db.add(db_daily_sentence)
            self.db.commit()
            self.db.refresh(db_daily_sentence)
            
            return DailySentenceInDB.model_validate(db_daily_sentence)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"创建daily_sentence失败: {str(e)}")
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"创建daily_sentence时发生错误: {str(e)}")
    
    async def get_daily_sentence_by_id(self, sentence_id: str) -> Optional[DailySentenceInDB]:
        """
        根据ID获取daily_sentence记录
        
        Args:
            sentence_id: daily_sentence的主键ID
            
        Returns:
            daily_sentence记录或None
        """
        try:
            db_daily_sentence = self.db.query(DailySentence).filter(DailySentence.sentence_id == sentence_id).first()
            
            if db_daily_sentence:
                return DailySentenceInDB.model_validate(db_daily_sentence)
            return None
            
        except Exception as e:
            raise ServiceError(f"查询daily_sentence时发生错误: {str(e)}")
    
    async def get_all_daily_sentence(
        self, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[DailySentenceInDB]:
        """
        获取所有daily_sentence记录（分页）
        
        Args:
            skip: 跳过记录数
            limit: 限制记录数
            
        Returns:
            daily_sentence记录列表
        """
        try:
            db_daily_sentence_list = (
                self.db.query(DailySentence)
                .offset(skip)
                .limit(limit)
                .all()
            )
            
            return [DailySentenceInDB.model_validate(item) for item in db_daily_sentence_list]
            
        except Exception as e:
            raise ServiceError(f"查询daily_sentence列表时发生错误: {str(e)}")
    
    async def count_daily_sentence(self) -> int:
        """
        获取daily_sentence记录总数
        
        Returns:
            daily_sentence记录总数
            
        Raises:
            ServiceError: 查询错误
        """
        try:
            total = self.db.query(DailySentence).count()
            return total
            
        except Exception as e:
            raise ServiceError(f"统计daily_sentence记录数时发生错误: {str(e)}")
    
    async def update_daily_sentence(
        self, 
        sentence_id: str, 
        daily_sentence_data: DailySentenceUpdate
    ) -> Optional[DailySentenceInDB]:
        """
        更新daily_sentence记录
        
        Args:
            sentence_id: daily_sentence的主键ID
            daily_sentence_data: 更新数据
            
        Returns:
            更新后的daily_sentence记录或None
            
        Raises:
            NotFoundError: 当记录不存在时
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_daily_sentence = self.db.query(DailySentence).filter(DailySentence.sentence_id == sentence_id).first()
            
            if not db_daily_sentence:
                raise NotFoundError(f"DailySentence记录不存在: {sentence_id}")
            
            # 更新字段
            update_data = daily_sentence_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_daily_sentence, field, value)
            
            self.db.commit()
            self.db.refresh(db_daily_sentence)
            
            return DailySentenceInDB.model_validate(db_daily_sentence)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"更新daily_sentence失败: {str(e)}")
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"更新daily_sentence时发生错误: {str(e)}")
    
    async def delete_daily_sentence(self, sentence_id: str) -> bool:
        """
        删除daily_sentence记录
        
        Args:
            sentence_id: daily_sentence的主键ID
            
        Returns:
            是否删除成功
            
        Raises:
            NotFoundError: 当记录不存在时
            ServiceError: 其他服务错误
        """
        try:
            db_daily_sentence = self.db.query(DailySentence).filter(DailySentence.sentence_id == sentence_id).first()
            
            if not db_daily_sentence:
                raise NotFoundError(f"DailySentence记录不存在: {sentence_id}")
            
            self.db.delete(db_daily_sentence)
            self.db.commit()
            
            return True
            
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"删除daily_sentence时发生错误: {str(e)}")
    


# 创建控制器实例的工厂函数
def get_daily_sentence_controller(db: Session = Depends(get_db)) -> DailySentenceController:
    """获取DailySentence控制器实例"""
    return DailySentenceController(db)

# 添加命名兼容性别名（用于下划线表名）
Daily_sentenceController = DailySentenceController
