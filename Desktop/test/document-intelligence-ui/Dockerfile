# 使用官方 Python 运行时作为父镜像
FROM python:3.11-slim

# 设置工作目录
WORKDIR /app

# 设置环境变量
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# 复制依赖文件
COPY requirements.txt .

# 安装 Python 依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制项目文件
COPY app.py .
COPY templates/ ./templates/

# 创建必要的目录
RUN mkdir -p uploads static

# 创建默认 .env 文件模板（将被环境变量覆盖）
RUN echo "AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=" > .env && \
    echo "AZURE_DOCUMENT_INTELLIGENCE_KEY=" >> .env

# 暴露端口
EXPOSE 5000

# 设置健康检查
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000').read()" || exit 1

# 运行应用
CMD ["python", "app.py"]
