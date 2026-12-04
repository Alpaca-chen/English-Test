"""
优化的数据库配置
根据数据库Schema自动生成

数据库分析结果:
- 规模: medium (11 张表)
- 复杂度: high (平均 10.7 字段/表)
- 业务类型: user_management
- 外键比例: 0.0
"""

from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import QueuePool
from typing import Generator
from loguru import logger
import time

from .database import Base
from app.config import settings

logger = logger

# 根据数据库特征优化的连接配置
DATABASE_CONFIG = {
    "pool_size": 2,
    "max_overflow": 8,
    "pool_timeout": 10,
    "pool_recycle": 3600,  # 1小时回收连接
    "pool_pre_ping": True,  # 连接前检查
    "connect_args": {
        "connect_timeout": 10,
        "charset": "utf8mb4",
        "autocommit": False,
    }
}

# 针对user_management业务优化的查询配置
QUERY_CONFIG = {
    "query_timeout": 30,
    "bulk_insert_batch_size": 1000,
    "enable_query_cache": True,
    "slow_query_threshold": 2.0,  # 慢查询阈值(秒)
}


class OptimizedDatabaseManager:
    """优化的数据库管理器"""
    
    def __init__(self):
        self.engine = None
        self.SessionLocal = None
        self._setup_engine()
    
    def _setup_engine(self):
        """设置数据库引擎"""
        self.engine = create_engine(
            settings.DATABASE_URL,
            poolclass=QueuePool,
            echo=settings.DATABASE_ECHO,
            **DATABASE_CONFIG
        )
        
        # 设置查询监听器
        self._setup_query_listeners()
        
        self.SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self.engine
        )
        
        logger.info(f"数据库引擎配置完成 - 规模: medium, 复杂度: high")
    
    def _setup_query_listeners(self):
        """设置查询性能监听器"""
        
        @event.listens_for(self.engine, "before_cursor_execute")
        def receive_before_cursor_execute(conn, cursor, statement, parameters, context, executemany):
            context._query_start_time = time.time()
        
        @event.listens_for(self.engine, "after_cursor_execute")
        def receive_after_cursor_execute(conn, cursor, statement, parameters, context, executemany):
            total = time.time() - context._query_start_time
            
            # 记录慢查询
            if total > QUERY_CONFIG["slow_query_threshold"]:
                logger.warning(f"慢查询检测: {total:.2f}s - {statement[:100]}...")
            
            # 记录查询统计
            logger.debug(f"查询耗时: {total:.3f}s")
    
    def get_session(self) -> Generator[Session, None, None]:
        """获取数据库会话"""
        session = self.SessionLocal()
        try:
            yield session
        except Exception as e:
            session.rollback()
            logger.error(f"数据库会话错误: {e}")
            raise
        finally:
            session.close()
    
    def create_tables(self):
        """创建所有表"""
        try:
            Base.metadata.create_all(bind=self.engine)
            logger.info(f"成功创建 11 张表")
        except Exception as e:
            logger.error(f"创建表失败: {e}")
            raise
    
    def drop_tables(self):
        """删除所有表"""
        try:
            Base.metadata.drop_all(bind=self.engine)
            logger.info("成功删除所有表")
        except Exception as e:
            logger.error(f"删除表失败: {e}")
            raise
    
    def get_connection_info(self):
        """获取连接信息"""
        pool = self.engine.pool
        return {
            "pool_size": pool.size(),
            "checked_in": pool.checkedin(),
            "checked_out": pool.checkedout(),
            "overflow": pool.overflow(),
            "invalid": pool.invalid()
        }


# 创建全局数据库管理器实例
db_manager = OptimizedDatabaseManager()

# 依赖注入函数
def get_db() -> Generator[Session, None, None]:
    """获取数据库会话依赖"""
    yield from db_manager.get_session()

# 导出主要组件
__all__ = [
    "db_manager",
    "get_db",
    "DATABASE_CONFIG",
    "QUERY_CONFIG"
]
