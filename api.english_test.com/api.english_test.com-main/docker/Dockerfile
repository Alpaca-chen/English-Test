# =============================================================================
# FastAPI企业级安全教学演示系统 - 优化版Dockerfile
# 支持多阶段构建、安全加固、性能优化
# =============================================================================

# 阶段1: 基础镜像准备
FROM python:3.13-slim as base

# 设置环境变量
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# 设置工作目录
WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    --no-install-recommends \
    gcc \
    g++ \
    libc6-dev \
    libffi-dev \
    libssl-dev \
    pkg-config \
    curl \
    && rm -rf /var/lib/apt/lists/*

# =============================================================================
# 阶段2: 依赖构建阶段
FROM base as builder

# 复制依赖文件
COPY requirements.txt .

# 创建虚拟环境并安装依赖
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# 升级pip并安装依赖
RUN pip install --upgrade pip setuptools wheel && \
    pip install -r requirements.txt

# =============================================================================
# 阶段3: 生产镜像
FROM python:3.13-slim as production

# 设置环境变量
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PATH="/opt/venv/bin:$PATH" \
    FASTAPI_ENV=production

# 创建非root用户（安全最佳实践）
RUN groupadd -r fastapi && useradd -r -g fastapi fastapi

# 安装运行时依赖
RUN apt-get update && apt-get install -y \
    --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# 从builder阶段复制虚拟环境
COPY --from=builder /opt/venv /opt/venv

# 设置工作目录
WORKDIR /app

# 复制应用代码
COPY --chown=fastapi:fastapi . .

# 创建必要的目录
RUN mkdir -p logs && \
    chown -R fastapi:fastapi logs

# 健康检查脚本
COPY --chown=fastapi:fastapi <<EOF /app/healthcheck.py
#!/usr/bin/env python3
import sys
import requests
import os

def health_check():
    try:
        port = os.getenv('PORT', '8000')
        response = requests.get(f'http://localhost:{port}/health', timeout=5)
        if response.status_code == 200:
            print("Health check passed")
            sys.exit(0)
        else:
            print(f"Health check failed with status: {response.status_code}")
            sys.exit(1)
    except Exception as e:
        print(f"Health check failed with error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    health_check()
EOF

# 设置权限
RUN chmod +x /app/healthcheck.py

# 切换到非root用户
USER fastapi

# 暴露端口
EXPOSE 8000

# 健康检查
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python /app/healthcheck.py

# 启动命令
CMD ["uvicorn", "start:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]

# =============================================================================
# 阶段4: 开发镜像（可选）
FROM production as development

# 切换回root用户安装开发工具
USER root

# 安装开发依赖
RUN apt-get update && apt-get install -y \
    --no-install-recommends \
    vim \
    git \
    && rm -rf /var/lib/apt/lists/*

# 安装开发版Python包
RUN /opt/venv/bin/pip install \
    pytest \
    pytest-cov \
    pytest-asyncio \
    black \
    flake8 \
    mypy

# 重新切换到非root用户
USER fastapi

# 开发模式启动命令（支持热重载）
CMD ["uvicorn", "start:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

# =============================================================================
# 构建说明：
# 生产环境构建: docker build --target production -t fastapi-security:prod .
# 开发环境构建: docker build --target development -t fastapi-security:dev .
# =============================================================================
