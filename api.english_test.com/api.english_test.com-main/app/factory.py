"""
FastAPI应用工厂
创建和配置FastAPI应用实例
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware
from contextlib import asynccontextmanager
import logging

from .config import settings
from middleware.exception_middleware import ExceptionHandlerMiddleware
from middleware.logging_middleware import LoggingMiddleware
from middleware.rate_limit_middleware import RateLimitMiddleware as BasicRateLimitMiddleware
from middleware.docs_auth_middleware import DocsAuthMiddleware
from core.database import init_database_async, close_database_async, Base
from utils.response_code import ResponseCode

logger = logging.getLogger(__name__)


async def check_table_primary_keys():
    """检查所有表是否有主键定义"""
    from sqlalchemy import inspect
    from core.database import engine
    
    if not engine:
        logger.warning("⚠️  数据库引擎未初始化，跳过主键检查")
        return
    
    try:
        inspector = inspect(engine)
        tables_without_pk = []
        
        # 检查所有已注册的模型表
        for table_name, table in Base.metadata.tables.items():
            try:
                # 获取主键列
                primary_keys = inspector.get_pk_constraint(table_name)
                if not primary_keys or not primary_keys.get('constrained_columns'):
                    tables_without_pk.append(table_name)
                    logger.warning(f"⚠️  表 '{table_name}' 没有定义主键")
            except Exception as e:
                logger.warning(f"⚠️  检查表 '{table_name}' 主键时出错: {e}")
                tables_without_pk.append(table_name)
        
        if tables_without_pk:
            logger.warning("⚠️  以下表没有主键定义，相关API接口可能无法正常工作:")
            for table_name in tables_without_pk:
                logger.warning(f"   - {table_name}")
            logger.warning("💡 建议在SQL中为这些表添加主键约束")
        else:
            logger.info("✅ 所有表都有主键定义")
            
    except Exception as e:
        logger.error(f"❌ 主键检查失败: {e}")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    try:
        # 启动时初始化
        logger.info("🚀 应用启动中...")
        
        # 初始化数据库
        await init_database_async()
        logger.info("✅ 数据库连接已建立")
        
        # 检查数据库表主键
        await check_table_primary_keys()
        
        # 其他初始化操作...
        
        yield  # 应用运行期间
        
    except Exception as e:
        logger.error(f"❌ 应用启动失败: {e}")
        raise
    finally:
        # 关闭时清理
        logger.info("🛑 应用关闭中...")
        await close_database_async()
        logger.info("✅ 数据库连接已关闭")


def create_app() -> FastAPI:
    """
    创建FastAPI应用实例
    
    Returns:
        FastAPI: 配置完成的应用实例
    """
    
    # 创建FastAPI实例
    app = FastAPI(
        title=settings.PROJECT_NAME,
        description=f"{settings.PROJECT_NAME} API文档",
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc", 
        openapi_url="/openapi.json",
        lifespan=lifespan
    )
    
    # 配置中间件
    setup_middleware(app)
    
    # 注册路由
    register_routers(app)
    
    # 设置健康检查
    setup_health_check(app)
    
    return app


def setup_middleware(app: FastAPI) -> None:
    """配置中间件"""
    
    # CORS中间件 (必须在其他中间件之前)
    if settings.CORS_ORIGINS:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=settings.CORS_ORIGINS,
            allow_credentials=True,
            allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH"],
            allow_headers=["*"],
        )
    
    # 文档认证中间件 (在CORS之后，在其他业务中间件之前)
    app.add_middleware(
        DocsAuthMiddleware,
        username=settings.DOCS_USERNAME,
        password=settings.DOCS_PASSWORD,
        enabled=settings.docs_auth_enabled
    )
    logger.info(f"✅ 文档认证中间件已配置 - 启用状态: {settings.docs_auth_enabled}")
    
    # 速率限制中间件
    if hasattr(settings, 'ENABLE_RATE_LIMIT') and settings.ENABLE_RATE_LIMIT:
        app.add_middleware(
            BasicRateLimitMiddleware,
            calls=settings.RATE_LIMIT_CALLS,
            period=settings.RATE_LIMIT_PERIOD
        )
    
    # 日志中间件
    app.add_middleware(LoggingMiddleware)
    
    # 异常处理中间件
    app.add_middleware(ExceptionHandlerMiddleware)
    
    # 安全中间件
    if settings.ENVIRONMENT == "production":
        # HTTPS重定向
        app.add_middleware(HTTPSRedirectMiddleware)
        
        # 信任主机
        if hasattr(settings, 'ALLOWED_HOSTS') and settings.ALLOWED_HOSTS:
            app.add_middleware(
                TrustedHostMiddleware, 
                allowed_hosts=settings.ALLOWED_HOSTS
            )
    
    logger.info("✅ 中间件配置完成")


def register_routers(app: FastAPI) -> None:
    """注册路由"""
    
    try:
        # 导入所有模型以确保它们被注册到Base中
        import models
        
        # 直接导入 API 路由
        from api.v1 import api_router
        
        # 注册API路由
        app.include_router(api_router)
        logger.info("✅ API路由注册完成")
        
    except ImportError as e:
        logger.error(f"❌ 导入API路由失败: {e}")
        logger.info("💡 应用将继续使用基础功能")
    except Exception as e:
        logger.error(f"❌ 路由处理异常: {e}")
        logger.info("💡 应用将继续使用基础功能")


def setup_health_check(app: FastAPI) -> None:
    """设置健康检查端点"""
    
    @app.get("/health")
    async def health_check():
        """健康检查"""
        return {
            "status": "healthy",
            "service": settings.PROJECT_NAME,
            "version": "1.0.0",
            "environment": settings.ENVIRONMENT
        }
    
    @app.get("/")
    async def root():
        """根端点"""
        return {
            "message": f"欢迎使用 {settings.PROJECT_NAME} API",
            "docs": "/docs",
            "health": "/health",
            "test": "/test",
            "version": "1.0.0"
        }
    
    @app.get("/test")
    async def test_endpoint():
        """测试接口 - 检查版本信息、数据库连接和程序状态"""
        import datetime
        # 检查数据库连接和版本
        from core.database import get_db_context
        from sqlalchemy import text
        
        db_status = "disconnected"
        db_version = None
        
        try:
            with get_db_context() as db:
                # 先测试基本连接
                db.execute(text("SELECT 1"))
                db_status = "connected"
                
                # 尝试获取数据库版本 - 兼容不同数据库类型
                try:
                    # MySQL和PostgreSQL
                    result = db.execute(text("SELECT VERSION()")).fetchone()
                    if result:
                        db_version = result[0]
                except:
                    try:
                        # SQLite
                        result = db.execute(text("SELECT sqlite_version()")).fetchone()
                        if result:
                            db_version = result[0]
                    except Exception as e:
                        db_version = f"无法获取版本信息: {str(e)}"
        except Exception as e:
            db_status = f"disconnected: {str(e)}"
        
        return {
            "status": "ok",
            "service": settings.PROJECT_NAME,
            "version": "1.0.0",
            "environment": settings.ENVIRONMENT,
            "database": {
                "status": db_status,
                "version": db_version
            },
            "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
            "message": "测试接口正常工作"
        }
    
    logger.info("✅ 健康检查端点设置完成")


# 创建全局应用实例
app = create_app()
