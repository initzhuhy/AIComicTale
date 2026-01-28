#!/bin/bash

# 橘猫漫画故事生成器 - 快速启动脚本

echo "🐱 橘猫漫画故事生成器"
echo "===================="
echo ""

# 检查 Python 版本
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python 版本: $python_version"

# 检查虚拟环境
if [ -d "venv" ]; then
    echo "✓ 发现虚拟环境"
    source venv/bin/activate
else
    echo "⚠️  未发现虚拟环境，建议创建："
    echo "   python -m venv venv"
    echo "   source venv/bin/activate"
    echo ""
    read -p "是否继续？(y/N): " continue
    if [ "$continue" != "y" ] && [ "$continue" != "Y" ]; then
        exit 0
    fi
fi

# 检查依赖
if ! python -c "import gradio" 2>/dev/null; then
    echo "⚠️  未安装依赖，正在安装..."
    pip install -r requirements.txt
fi

# 检查环境变量
if [ -z "$MODELSCOPE_API_KEY" ]; then
    if [ -f ".env" ]; then
        echo "✓ 发现 .env 文件"
        export $(cat .env | xargs)
    else
        echo "⚠️  未设置 MODELSCOPE_API_KEY"
        echo ""
        read -p "请输入你的 API Key: " api_key
        export MODELSCOPE_API_KEY=$api_key
    fi
fi

echo ""
echo "🚀 正在启动应用..."
echo "📝 访问地址: http://localhost:7860"
echo ""

# 启动应用
python app.py
