#!/usr/bin/env python3
"""
word_learning_app 项目启动文件
FastAPI应用启动入口
"""

import uvicorn
import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from app.factory import create_app
from app.config import settings

# 创建FastAPI应用实例
app = create_app()

def main():
    """启动应用"""
    print(f"🚀 启动 {settings.PROJECT_NAME} 应用...")
    
    # 检查是否存在SSL证书文件
    cert_file = os.path.join(project_root, "certificate.pem")
    key_file = os.path.join(project_root, "private.key")
    
    # 如果证书文件存在，使用HTTPS
    if os.path.exists(cert_file) and os.path.exists(key_file):
        print(f"🔒 使用HTTPS协议")
        print(f"📡 访问地址: https://{settings.HOST}:443")
        print(f"📚 API文档: https://{settings.HOST}:443/docs")
        print(f"🔧 环境: {settings.ENVIRONMENT}")
        uvicorn.run(
            "start:app",
            host=settings.HOST,
            port=443,
            reload=settings.DEBUG,
            workers=1 if settings.DEBUG else settings.WORKERS,
            log_level="info",
            access_log=True,
            ssl_certfile=cert_file,
            ssl_keyfile=key_file
        )
    else:
        print(f"⚠️  未找到SSL证书文件，使用HTTP协议")
        print(f"📡 访问地址: http://{settings.HOST}:{settings.PORT}")
        print(f"📚 API文档: http://{settings.HOST}:{settings.PORT}/docs")
        print(f"🔧 环境: {settings.ENVIRONMENT}")
        uvicorn.run(
            "start:app",
            host=settings.HOST,
            port=settings.PORT,
            reload=settings.DEBUG,
            workers=1 if settings.DEBUG else settings.WORKERS,
            log_level="info",
            access_log=True
        )

if __name__ == "__main__":
    main()