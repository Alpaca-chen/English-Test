"""
数据库连接池管理模块
提供SQLAlchemy数据库连接和会话管理
"""

from sqlalchemy import create_engine, MetaData, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool
from typing import Generator
import logging
from contextlib import contextmanager

logger = logging.getLogger(__name__)

# 延迟初始化的全局变量
engine = None
SessionLocal = None
Base = declarative_base()
metadata = MetaData()


def _init_database_connection():
    """初始化数据库连接 - 内部函数"""
    global engine, SessionLocal
    
    # 延迟导入避免循环依赖
    from app.config import settings
    
    # SQLAlchemy引擎配置
    engine_kwargs = {
        "pool_pre_ping": True,
        "pool_recycle": 300,
        "echo": settings.DATABASE_ECHO,
    }
    
    # 开发环境使用SQLite时的特殊配置
    if settings.DATABASE_URL.startswith("sqlite"):
        engine_kwargs.update({
            "poolclass": StaticPool,
            "connect_args": {"check_same_thread": False}
        })
    # MySQL连接配置
    elif "mysql" in settings.DATABASE_URL.lower():
        engine_kwargs.update({
            "connect_args": {
                "charset": "utf8mb4"
            }
        })

    # 创建数据库引擎
    engine = create_engine(settings.database_url_with_driver, **engine_kwargs)
    
    # 创建会话工厂
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """
    获取数据库会话的依赖注入函数
    
    Yields:
        Session: SQLAlchemy数据库会话
    """
    # 确保数据库已初始化
    if SessionLocal is None:
        _init_database_connection()
    
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        logger.error(f"数据库会话异常: {e}")
        db.rollback()
        raise
    finally:
        db.close()


@contextmanager
def get_db_context():
    """
    获取数据库上下文管理器
    用于在非FastAPI环境中使用数据库
    
    Returns:
        Session: SQLAlchemy数据库会话
    """
    # 确保数据库已初始化
    if SessionLocal is None:
        _init_database_connection()
    
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        logger.error(f"数据库上下文异常: {e}")
        db.rollback()
        raise
    finally:
        db.close()


def create_tables():
    """
    创建所有数据库表
    """
    # 确保数据库已初始化
    if engine is None:
        _init_database_connection()
    
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("数据库表创建成功")
    except Exception as e:
        logger.error(f"数据库表创建失败: {e}")
        raise


def drop_tables():
    """
    删除所有数据库表
    警告: 此操作会删除所有数据!
    """
    # 确保数据库已初始化
    if engine is None:
        _init_database_connection()
    
    try:
        Base.metadata.drop_all(bind=engine)
        logger.warning("所有数据库表已删除")
    except Exception as e:
        logger.error(f"数据库表删除失败: {e}")
        raise


def check_database_connection() -> bool:
    """
    检查数据库连接是否正常
    
    Returns:
        bool: 连接是否成功
    """
    try:
        with get_db_context() as db:
            db.execute(text("SELECT 1"))
        logger.info("数据库连接正常")
        return True
    except Exception as e:
        logger.error(f"数据库连接失败: {e}")
        return False


def init_database():
    """公共初始化数据库函数 - 同步版本 (供 app.factory 使用)"""
    _init_database_connection()
    logger.info("数据库初始化完成")


def close_database():
    """关闭数据库连接 - 同步版本 (供 app.factory 使用)"""
    global engine, SessionLocal
    
    if engine:
        engine.dispose()
        engine = None
        SessionLocal = None
        logger.info("数据库连接已关闭")


async def init_database_async():
    """公共初始化数据库函数 - 异步版本"""
    _init_database_connection()
    logger.info("数据库初始化完成")


async def close_database_async():
    """关闭数据库连接 - 异步版本"""
    global engine, SessionLocal
    
    if engine:
        engine.dispose()
        engine = None
        SessionLocal = None
        logger.info("数据库连接已关闭")
