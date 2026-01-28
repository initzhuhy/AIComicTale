# 漫画故事生成器

基于 AI 的四格漫画故事自动生成系统，使用 Qwen3 大模型生成故事脚本，Qwen-Image 模型生成漫画图像。

[![Gradio](https://img.shields.io/badge/Gradio-5.34.1-orange)](https://gradio.app)
[![Python](https://img.shields.io/badge/Python-3.10+-blue)](https://python.org)
[![License](https://img.shields.io/badge/License-Apache%202.0-green)](LICENSE)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue)](https://www.docker.com/)

## ✨ 特性

- 🎨 **全自动化创作**: 从文字到图像的完整自动化生成流程
- 🐱 **角色一致性保证**: 确保四格漫画中橘猫形象保持一致
- 🖼️ **漫画风格专业**: 采用专业的漫画绘图提示词，生成高质量插图
- 🌐 **即时交互体验**: Gradio 内置进度条，实时展示创作进度
- ☁️ **一键云端部署**: 支持 Hugging Face Spaces、ModelScope 创空间
- 🐍 **纯 Python 开发**: 无需前端知识，代码量仅 300+ 行

## 🖼️ 界面预览

```
┌─────────────────────────────────────────────────────┐
│         🐱 橘猫漫画故事生成器                          │
├─────────────────┬───────────────────────────────────┤
│  📝 故事主题     │      🖼️ 四格漫画                   │
│  [输入框]       │   ┌──────┐  ┌──────┐              │
│                │   │ 图1  │  │ 图2  │              │
│  [🎨 生成故事]  │   └──────┘  └──────┘              │
│                │   ┌──────┐  ┌──────┐              │
│  💡 示例主题    │   │ 图3  │  │ 图4  │              │
│  - 橘猫的冒险   │   └──────┘  └──────┘              │
│  - 橘猫偷吃     │                                   │
└─────────────────┴───────────────────────────────────┘
```

## 🚀 快速开始

### 方式一：本地运行

#### 1. 克隆项目

```bash
git clone <repository>
cd orange_cat_story_gradio
```

#### 2. 创建虚拟环境

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

#### 3. 安装依赖

```bash
pip install -r requirements.txt
```

#### 4. 配置环境变量

创建 `.env` 文件：

```bash
cat > .env << EOF
MODELSCOPE_API_KEY=your_api_key_here
BASE_URL=https://api-inference.modelscope.cn/
EOF
```

或者直接设置环境变量：

```bash
# Linux/Mac
export MODELSCOPE_API_KEY="your_api_key_here"
export BASE_URL="https://api-inference.modelscope.cn/"

# Windows PowerShell
$env:MODELSCOPE_API_KEY="your_api_key_here"
$env:BASE_URL="https://api-inference.modelscope.cn/"
```

#### 5. 启动应用

```bash
python app.py
```

访问 `http://localhost:7860`

---

### 方式二：Docker 部署

#### 选项 A：直接使用 Docker

**1. 构建镜像**

```bash
docker build -t orange-cat-story:latest .
```

**2. 运行容器**

```bash
docker run -d \
  -p 7860:7860 \
  -e MODELSCOPE_API_KEY="your_api_key_here" \
  -e BASE_URL="https://api-inference.modelscope.cn/" \
  --name orange-cat-story \
  --restart unless-stopped \
  orange-cat-story:latest
```

**3. 查看日志**

```bash
docker logs -f orange-cat-story
```

**4. 停止和删除容器**

```bash
docker stop orange-cat-story
docker rm orange-cat-story
```

#### 选项 B：使用 Docker Compose（推荐）

**1. 创建 `docker-compose.yml`**

```yaml
version: '3.8'

services:
  orange-cat-story:
    build: .
    container_name: orange-cat-story
    restart: unless-stopped
    ports:
      - "7860:7860"
    environment:
      - MODELSCOPE_API_KEY=${MODELSCOPE_API_KEY}
      - BASE_URL=${BASE_URL:-https://api-inference.modelscope.cn/}
    volumes:
      - ./tmp:/tmp/orange_cat_story
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:7860/"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
```

**2. 创建 `.env` 文件**

```bash
cat > .env << EOF
MODELSCOPE_API_KEY=your_api_key_here
BASE_URL=https://api-inference.modelscope.cn/
EOF
```

**3. 启动服务**

```bash
docker-compose up -d
```

**4. 查看日志**

```bash
docker-compose logs -f
```

**5. 停止服务**

```bash
docker-compose down
```

#### 选项 C：使用预构建镜像（如果已推送到 Docker Hub）

```bash
docker run -d \
  -p 7860:7860 \
  -e MODELSCOPE_API_KEY="your_api_key" \
  --name orange-cat-story \
  yourusername/orange-cat-story:latest
```

---

### 方式四：Gradio Share（临时分享）

修改 `app.py` 启动参数：

```python
demo.launch(
    share=True,  # 生成公共分享链接（72小时有效）
    server_port=7860
)
```

运行后会生成类似 `https://xxxxx.gradio.live` 的临时分享链接。

## 📋 使用说明

### 基本使用

1. 在「故事主题」输入框中输入主题，例如：
   - "橘猫的冒险"
   - "橘猫偷吃小鱼干"
   - "橘猫的懒散一天"

2. 点击「🎨 生成故事」按钮

3. 等待 3-5 分钟，系统将自动：
   - 生成四个故事段落（进度：30%）
   - 为第 1 个段落生成图片（进度：45%）
   - 为第 2 个段落生成图片（进度：60%）
   - 为第 3 个段落生成图片（进度：75%）
   - 为第 4 个段落生成图片（进度：90%）
   - 完成并展示四格漫画（进度：100%）

4. 查看生成的四格漫画和故事详情

### 下载图片

- 点击图片可以放大查看
- Gallery 组件支持下载单张或所有图片

## 🛠️ 技术栈

| 组件 | 技术 | 版本 |
|------|------|------|
| UI 框架 | Gradio | 5.34.1 |
| Python | Python | 3.10+ |
| AI SDK | OpenAI SDK | 1.86.0+ |
| 图像处理 | Pillow | 11.3.0+ |
| HTTP 客户端 | requests | 2.31.0+ |
| 环境变量管理 | python-dotenv | 1.2.1+ |

### AI 模型

| 模型 | 提供商 | 用途 |
|------|--------|------|
| Qwen3-235B-A22B-Instruct-2507 | ModelScope | 故事脚本生成 |
| Qwen-Image | ModelScope | 漫画插图生成 |

## 📁 项目结构

```
orange_cat_story_gradio/
├── app.py                    # 主应用文件（约 480 行）
├── requirements.txt          # Python 依赖
├── README.md                # 项目文档
├── .env.example             # 环境变量示例
├── .gitignore               # Git 忽略文件
├── Dockerfile               # Docker 镜像配置
├── docker-compose.yml       # Docker Compose 配置（可选）
└── tmp/                     # 临时文件目录（运行时自动创建）
```

## 🔧 配置说明

### 环境变量

| 变量名 | 说明 | 默认值 | 必填 |
|-------|------|--------|------|
| MODELSCOPE_API_KEY | ModelScope API 密钥 | - | ✅ |
| BASE_URL | API 基础 URL | https://api-inference.modelscope.cn/ | ❌ |
| GRADIO_SERVER_NAME | Gradio 服务器地址 | 0.0.0.0 | ❌ |
| GRADIO_SERVER_PORT | Gradio 服务器端口 | 7860 | ❌ |

**获取 API Key 的步骤：**

1. 访问 [ModelScope](https://modelscope.cn/)
2. 注册/登录账号
3. 进入「个人中心」→「访问令牌」
4. 点击「创建新令牌」
5. 复制生成的 API Key

**配置方式：**

```bash
# 方式 1: 环境变量（Linux/Mac）
export MODELSCOPE_API_KEY="your_api_key_here"

# 方式 2: 环境变量（Windows PowerShell）
$env:MODELSCOPE_API_KEY="your_api_key_here"

# 方式 3: .env 文件（推荐）
cat > .env << EOF
MODELSCOPE_API_KEY=your_api_key_here
BASE_URL=https://api-inference.modelscope.cn/
EOF
```

### Gradio 配置

在 `app.py` 中可以修改：

```python
demo.launch(
    server_name="0.0.0.0",     # 服务器地址
    server_port=7860,          # 端口号
    share=False,               # 是否生成公共链接
    show_error=True,           # 是否显示错误详情
    show_api=False             # 是否显示 API 文档
)
```

## 🐛 故障排查

### 常见问题

#### 1. API Key 未配置

**错误信息**: `⚠️  警告: MODELSCOPE_API_KEY 未设置`

**解决方案**:
```bash
# 方式1: 设置环境变量
export MODELSCOPE_API_KEY="your_api_key"

# 方式2: 创建 .env 文件
echo 'MODELSCOPE_API_KEY=your_api_key' > .env
```

#### 2. 图片生成超时

**错误信息**: `图片生成超时（超过5分钟）`

**可能原因**:
- 网络连接不稳定
- ModelScope API 服务繁忙

**解决方案**:
- 重试生成
- 检查网络连接
- 稍后再试

#### 3. 模块导入错误

**错误信息**: `ModuleNotFoundError: No module named 'gradio'`

**解决方案**:
```bash
pip install -r requirements.txt
```

#### 4. 端口被占用

**错误信息**: `OSError: [Errno 48] Address already in use`

**解决方案**:
```bash
# 方式1: 查找并杀死占用进程
lsof -ti:7860 | xargs kill -9

# 方式2: 修改端口号
# 在 app.py 中修改 server_port=7861
```

#### 5. Docker 容器无法访问

**症状**: 容器运行正常，但无法访问 http://localhost:7860

**解决方案**:
```bash
# 检查容器状态
docker ps -a

# 查看容器日志
docker logs orange-cat-story

# 检查端口映射
docker port orange-cat-story

# 检查防火墙设置（如果使用云服务器）
sudo ufw allow 7860/tcp
```

#### 6. 图片生成质量不佳

**解决方案**:
- 优化故事主题描述，提供更多细节
- 在 `generate_single_image` 函数中调整 prompt
- 考虑使用更高级的图像模型（如果 API 支持）

#### 7. 内存不足

**错误信息**: `MemoryError` 或容器被 OOM Killer 终止

**解决方案**:
```bash
# Docker 增加内存限制
docker run -d \
  -p 7860:7860 \
  -e MODELSCOPE_API_KEY="your_api_key" \
  --memory="2g" \
  --name orange-cat-story \
  orange-cat-story:latest
```

## 📊 性能指标

| 指标 | 目标值 |
|-----|-------|
| 应用启动时间 | < 5秒 |
| 故事生成时间 | 10-30秒 |
| 单张图片生成时间 | 30-120秒 |
| 完整流程时间 | 3-5分钟 |
| 内存占用 | < 500MB |

## 📝 开发指南

### 修改主题样式

```python
custom_theme = gr.themes.Soft(
    primary_hue="orange",      # 主色调
    secondary_hue="blue",      # 次色调
    font=[gr.themes.GoogleFont("Noto Sans SC"), "sans-serif"]
)
```

### 添加新功能

1. 在 `app.py` 中添加新函数
2. 在界面中添加新组件
3. 使用 `.click()` 或 `.change()` 绑定事件

### 调试模式

```bash
# 启用详细日志
GRADIO_DEBUG=1 python app.py
```

## 📄 许可证

Apache License 2.0
