# ========================================
# 橘猫漫画故事生成器 - Docker 镜像
# 基于 Python 3.10 Slim 镜像
# ========================================

FROM python:3.10-slim

# 设置工作目录
WORKDIR /app

# 设置环境变量
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    GRADIO_SERVER_NAME="0.0.0.0"

# 安装系统依赖（如果需要图像处理相关库）
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装 Python 依赖
# 提示：如果在国内环境，可以取消注释下面的镜像源配置
# RUN pip install --no-cache-dir -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用文件
COPY app.py .

# 可选：复制 .env.example 作为参考
COPY .env.example .env.example 2>/dev/null || true

# 创建非 root 用户（安全最佳实践）
RUN useradd -m -u 1000 appuser && \
    mkdir -p /tmp/orange_cat_story && \
    chown -R appuser:appuser /app /tmp/orange_cat_story

# 切换到非 root 用户
USER appuser

# 暴露端口
EXPOSE 7860

# 健康检查
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:7860/ || exit 1

# 启动命令
CMD ["python", "app.py"]
