# word_learning_app

> 基于 FastAPI 的高性能 RESTful API 项目

## 📖 项目简介

word_learning_app 是一个使用现代 Python 技术栈构建的高性能 Web API 项目。本项目采用 FastAPI 框架，提供快速、类型安全的 API 开发体验。

### 🎯 项目特点

- **⚡ 高性能**: 基于 Starlette 和 Pydantic，提供接近 NodeJS 和 Go 的性能
- **📝 类型安全**: 全面的类型注解和自动验证
- **📚 自动文档**: 自动生成交互式 API 文档 (Swagger UI)
- **🛡️ 数据验证**: 基于 Pydantic 的请求/响应数据验证
- **🔧 现代异步**: 全面支持 async/await 异步编程- **🔐 用户认证**: JWT Token 认证和权限管理系统
- **👥 用户管理**: 完整的用户注册、登录、权限控制- **⚡ Redis 缓存**: 高性能数据缓存和会话管理- **🔄 异步任务**: Celery 异步任务队列处理
## 🏗️ 技术架构

### 核心技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| **FastAPI** | 0.104+ | Web 框架 |
| **SQLAlchemy** | 2.0+ | ORM 数据库操作 |
| **Pydantic** | 2.5+ | 数据验证和序列化 |
| **Uvicorn** | 0.24+ | ASGI 服务器 |
| **MySQL** | 8.0+ | 主数据库 || **Redis** | 6.0+ | 缓存和会话存储 || **Celery** | 5.3+ | 异步任务队列 |
### 项目结构

```
word_learning_app/
├── .env.example           # 环境变量模板
├── .gitignore             # Git 忽略文件
├── README.md              # 项目文档
├── api/                   # API 路由
│   ├── __init__.py
│   ├── basic/             # 基础 API 端点
│   ├── business/          # 业务 API 端点
│   └── v1.py              # API 版本控制
├── app/                   # 应用核心配置
│   ├── __init__.py
│   ├── config.py          # 配置管理
│   ├── factory.py         # 应用工厂
│   └── swagger_config.py  # Swagger 配置
├── controllers/           # 控制器层
│   └── __init__.py
├── core/                  # 核心功能模块
│   ├── business_config.py # 业务配置
│   ├── cache.py           # 缓存管理
│   ├── database.py        # 数据库连接
│   ├── database_config.py # 数据库配置
│   ├── dependencies.py    # 依赖注入
│   ├── permissions.py     # 权限管理
│   └── security.py        # 安全相关
├── deploy/                # 部署脚本
│   ├── docker-deploy.ps1  # Windows Docker 部署脚本
│   ├── docker-deploy.sh   # Linux Docker 部署脚本
│   └── nginx.conf         # Nginx 配置
├── docker/                # Docker 配置
│   ├── Dockerfile         # Docker 镜像构建文件
│   └── docker-compose.yml # Docker Compose 配置
├── middleware/            # 中间件
│   ├── __init__.py
│   ├── exception_middleware.py    # 异常处理中间件
│   ├── logging_middleware.py      # 日志中间件
│   └── security_headers.py        # 安全头中间件
├── models/                # SQLAlchemy 模型
│   └── __init__.py
├── requirements.txt       # 项目依赖
├── schemas/               # Pydantic 数据模型
│   └── __init__.py
├── services/              # 业务逻辑层
│   └── __init__.py
├── start.py               # 启动脚本
└── utils/                 # 工具函数
    ├── custom_exceptions.py # 自定义异常
    └── response_code.py      # 响应码定义
```

## 🚀 快速开始

### 环境要求

- **Python**: 3.13+ 
- **MySQL**: 8.0+- **Redis**: 6.0+ (可选，用于缓存)- **操作系统**: Windows / macOS / Linux

### 1. 克隆项目

```bash
git clone <your-repository-url>
cd word_learning_app
```

### 2. 创建虚拟环境

```bash
# 使用 venv
python -m venv venv

# Windows 激活
venv\Scripts\activate

# Linux/macOS 激活
source venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置环境变量

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件，配置以下关键参数:
```

**重要配置项:**

```env
# 项目基本配置
PROJECT_NAME="word_learning_app"
ENVIRONMENT=development
HOST=0.0.0.0
PORT=8000
DEBUG=true

# 数据库配置 (必须配置)
DATABASE_URL=mysql://username:password@localhost:3306/database
DATABASE_ECHO=false

# 安全配置 (生产环境必须修改)
SECRET_KEY=your-secret-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30# Redis 配置
USE_REDIS_CACHE=true
REDIS_URL=redis://localhost:6379/0# Celery 配置
CELERY_BROKER_URL=redis://localhost:6379/1
CELERY_RESULT_BACKEND=redis://localhost:6379/2```

### 5. 准备数据库

```bash
# 1. 创建数据库
mysql -u root -p
CREATE DATABASE word_learning_app;

# 2. 导入数据库结构 (如果有 SQL 文件)
# mysql -u root -p word_learning_app < database.sql
```
### 6. 启动 Redis (可选)

```bash
# Windows (如果安装了 Redis)
redis-server

# Linux/macOS
redis-server /etc/redis/redis.conf

# 或使用 Docker
docker run -d -p 6379:6379 redis:alpine
```
### 7. 启动 Celery Worker (可选)

```bash
# 在新的终端窗口中启动
celery -A app.celery worker --loglevel=info
```
### 8. 启动应用

```bash
# 开发模式启动
python start.py

# 或者直接使用 uvicorn
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 9. 访问应用

启动成功后，可以通过以下地址访问:

- **应用首页**: http://localhost:8000
- **API 文档 (Swagger)**: http://localhost:8000/docs
- **备选文档 (ReDoc)**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## 🔧 开发指南

### API 文档

项目自动生成交互式 API 文档，访问 `/docs` 可以:

- 📖 查看所有 API 接口
- 🧪 在线测试 API 功能  
- 📝 查看请求/响应数据模型
- 🔐 进行身份认证测试

### 数据库操作

```python
# 示例: 添加新的数据模型
from app.models.base import Base
from sqlalchemy import Column, Integer, String

class YourModel(Base):
    __tablename__ = "your_table"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
```

### 添加新的 API 端点

```python
# app/api/v1/your_endpoint.py
from fastapi import APIRouter, Depends
from app.schemas.your_schema import YourSchema

router = APIRouter()

@router.get("/your-endpoint")
async def get_data() -> YourSchema:
    return {"message": "Hello World"}
```

## 🧪 测试

```bash
# 运行所有测试
python -m pytest

# 运行特定测试文件
python -m pytest tests/test_api.py

# 生成覆盖率报告
python -m pytest --cov=app tests/
```

## 📝 日志

项目使用结构化日志记录:

- **开发环境**: 控制台输出 + 文件记录
- **生产环境**: 文件记录 + 日志轮转
- **日志文件**: `logs/app.log`

## 🚀 部署

### Docker 部署 (推荐)

```dockerfile
# Dockerfile 示例
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["python", "start.py"]
```

### 传统部署

```bash
# 使用 Gunicorn
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## 🛡️ 安全建议- ✅ 修改默认的 JWT 密钥
- ✅ 配置强密码策略
- ✅ 启用 HTTPS (生产环境)
- ✅ 定期更新依赖包
- ✅ 实施权限最小化原则
## 🔍 常见问题

### Q: 启动时提示数据库连接失败?
**A**: 请检查 `.env` 文件中的 `DATABASE_URL` 配置是否正确，确保 MySQL 服务正在运行。

### Q: API 文档页面无法访问?
**A**: 确保应用已正常启动，检查端口号是否正确，默认访问 http://localhost:8000/docs### Q: Redis 连接失败?
**A**: 确保 Redis 服务正在运行，检查 `REDIS_URL` 配置。如不需要 Redis，可设置 `USE_REDIS_CACHE=false`。### Q: Celery 任务不执行?
**A**: 确保 Celery Worker 正在运行，检查 Redis/RabbitMQ 消息代理连接是否正常。
### Q: 如何添加新的数据表?
**A**: 在 `app/models/` 中添加新模型，然后使用数据库迁移工具更新数据库结构。

## 📞 技术支持

- **项目地址**: <your-repository-url>
- **问题反馈**: <your-issues-url>
- **技术文档**: 访问 `/docs` 查看详细 API 文档

## 📄 开源协议

本项目采用 MIT 协议 - 详见 [LICENSE](LICENSE) 文件

---

**开发团队** | 基于 FastAPI ⚡ 构建

> 💡 **提示**: 首次使用建议先阅读 FastAPI 官方文档: https://fastapi.tiangolo.com/zh/