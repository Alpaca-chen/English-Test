"""
UserVocabularyBank控制器层
提供user_vocabulary_bank表的基础CRUD操作
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import Depends

from core.database import get_db
from models.user_vocabulary_bank import UserVocabularyBank
from schemas.user_vocabulary_bank import UserVocabularyBankCreate, UserVocabularyBankUpdate, UserVocabularyBankInDB
from utils.custom_exceptions import ServiceError, NotFoundError, ConflictError


class UserVocabularyBankController:
    """
    UserVocabularyBank控制器类
    处理user_vocabulary_bank相关的基础CRUD操作
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_user_vocabulary_bank(self, user_vocabulary_bank_data: UserVocabularyBankCreate) -> UserVocabularyBankInDB:
        """
        创建新的user_vocabulary_bank记录
        
        Args:
            user_vocabulary_bank_data: 创建数据
            
        Returns:
            创建的user_vocabulary_bank记录
            
        Raises:
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_user_vocabulary_bank = UserVocabularyBank(**user_vocabulary_bank_data.model_dump())
            
            self.db.add(db_user_vocabulary_bank)
            self.db.commit()
            self.db.refresh(db_user_vocabulary_bank)
            
            return UserVocabularyBankInDB.model_validate(db_user_vocabulary_bank)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"创建user_vocabulary_bank失败: {str(e)}")
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"创建user_vocabulary_bank时发生错误: {str(e)}")
    
    async def get_user_vocabulary_bank_by_id(self, bank_id: str) -> Optional[UserVocabularyBankInDB]:
        """
        根据ID获取user_vocabulary_bank记录
        
        Args:
            bank_id: user_vocabulary_bank的主键ID
            
        Returns:
            user_vocabulary_bank记录或None
        """
        try:
            db_user_vocabulary_bank = self.db.query(UserVocabularyBank).filter(UserVocabularyBank.bank_id == bank_id).first()
            
            if db_user_vocabulary_bank:
                return UserVocabularyBankInDB.model_validate(db_user_vocabulary_bank)
            return None
            
        except Exception as e:
            raise ServiceError(f"查询user_vocabulary_bank时发生错误: {str(e)}")
    
    async def get_all_user_vocabulary_bank(
        self, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[UserVocabularyBankInDB]:
        """
        获取所有user_vocabulary_bank记录（分页）
        
        Args:
            skip: 跳过记录数
            limit: 限制记录数
            
        Returns:
            user_vocabulary_bank记录列表
        """
        try:
            db_user_vocabulary_bank_list = (
                self.db.query(UserVocabularyBank)
                .offset(skip)
                .limit(limit)
                .all()
            )
            
            return [UserVocabularyBankInDB.model_validate(item) for item in db_user_vocabulary_bank_list]
            
        except Exception as e:
            raise ServiceError(f"查询user_vocabulary_bank列表时发生错误: {str(e)}")
    
    async def count_user_vocabulary_bank(self) -> int:
        """
        获取user_vocabulary_bank记录总数
        
        Returns:
            user_vocabulary_bank记录总数
            
        Raises:
            ServiceError: 查询错误
        """
        try:
            total = self.db.query(UserVocabularyBank).count()
            return total
            
        except Exception as e:
            raise ServiceError(f"统计user_vocabulary_bank记录数时发生错误: {str(e)}")
    
    async def update_user_vocabulary_bank(
        self, 
        bank_id: str, 
        user_vocabulary_bank_data: UserVocabularyBankUpdate
    ) -> Optional[UserVocabularyBankInDB]:
        """
        更新user_vocabulary_bank记录
        
        Args:
            bank_id: user_vocabulary_bank的主键ID
            user_vocabulary_bank_data: 更新数据
            
        Returns:
            更新后的user_vocabulary_bank记录或None
            
        Raises:
            NotFoundError: 当记录不存在时
            ConflictError: 当违反唯一约束时
            ServiceError: 其他服务错误
        """
        try:
            db_user_vocabulary_bank = self.db.query(UserVocabularyBank).filter(UserVocabularyBank.bank_id == bank_id).first()
            
            if not db_user_vocabulary_bank:
                raise NotFoundError(f"UserVocabularyBank记录不存在: {bank_id}")
            
            # 更新字段
            update_data = user_vocabulary_bank_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_user_vocabulary_bank, field, value)
            
            self.db.commit()
            self.db.refresh(db_user_vocabulary_bank)
            
            return UserVocabularyBankInDB.model_validate(db_user_vocabulary_bank)
            
        except IntegrityError as e:
            self.db.rollback()
            raise ConflictError(f"更新user_vocabulary_bank失败: {str(e)}")
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"更新user_vocabulary_bank时发生错误: {str(e)}")
    
    async def delete_user_vocabulary_bank(self, bank_id: str) -> bool:
        """
        删除user_vocabulary_bank记录
        
        Args:
            bank_id: user_vocabulary_bank的主键ID
            
        Returns:
            是否删除成功
            
        Raises:
            NotFoundError: 当记录不存在时
            ServiceError: 其他服务错误
        """
        try:
            db_user_vocabulary_bank = self.db.query(UserVocabularyBank).filter(UserVocabularyBank.bank_id == bank_id).first()
            
            if not db_user_vocabulary_bank:
                raise NotFoundError(f"UserVocabularyBank记录不存在: {bank_id}")
            
            self.db.delete(db_user_vocabulary_bank)
            self.db.commit()
            
            return True
            
        except NotFoundError:
            raise
        except Exception as e:
            self.db.rollback()
            raise ServiceError(f"删除user_vocabulary_bank时发生错误: {str(e)}")
    


# 创建控制器实例的工厂函数
def get_user_vocabulary_bank_controller(db: Session = Depends(get_db)) -> UserVocabularyBankController:
    """获取UserVocabularyBank控制器实例"""
    return UserVocabularyBankController(db)

# 添加命名兼容性别名（用于下划线表名）
User_vocabulary_bankController = UserVocabularyBankController
