from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from datetime import datetime

from api.business.auth import router as auth_router
from api.basic.admin_user import router as admin_user_router
from api.basic.app_user import router as app_user_router
from api.basic.vocabulary_book import router as vocabulary_book_router
from api.basic.vocabulary_word import router as vocabulary_word_router
from api.basic.study_plan import router as study_plan_router
from api.basic.user_study_record import router as user_study_record_router
from api.basic.user_daily_statistics import router as user_daily_statistics_router
from api.basic.user_vocabulary_bank import router as user_vocabulary_bank_router

# 创建API v1路由器
api_router = APIRouter(prefix="/api/v1", tags=["API v1"])

# 注册认证路由
api_router.include_router(auth_router)

# 注册管理员用户路由
api_router.include_router(admin_user_router)

# 注册应用用户路由
api_router.include_router(app_user_router)

# 注册词书路由
api_router.include_router(vocabulary_book_router)

# 注册单词路由
api_router.include_router(vocabulary_word_router)

# 注册学习计划路由
api_router.include_router(study_plan_router)

# 注册学习记录路由
api_router.include_router(user_study_record_router)

# 注册每日统计路由
api_router.include_router(user_daily_statistics_router)

# 注册生词库路由
api_router.include_router(user_vocabulary_bank_router)

# 健康检查路由
@api_router.get('/health')
async def health_check():
    return {
        "status": "healthy",
        "database": "word_learning_app",
        "tables": 11,
        "timestamp": datetime.now().isoformat()
    }