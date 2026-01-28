"""
快速启动脚本
"""

import os
import sys

# 检查 Python 版本
if sys.version_info < (3, 10):
    print("❌ 错误: 需要 Python 3.10 或更高版本")
    print(f"   当前版本: Python {sys.version}")
    sys.exit(1)

# 检查环境变量
api_key = os.getenv('MODELSCOPE_API_KEY')
if not api_key:
    print("⚠️  警告: MODELSCOPE_API_KEY 未设置")
    print()
    print("请先设置环境变量：")
    print()
    print("方式1: 设置环境变量")
    print("  export MODELSCOPE_API_KEY='your_api_key_here'  # Linux/Mac")
    print("  $env:MODELSCOPE_API_KEY='your_api_key_here'    # Windows PowerShell")
    print()
    print("方式2: 创建 .env 文件")
    print("  cp .env.example .env")
    print("  然后编辑 .env 文件，填入你的 API Key")
    print()
    response = input("是否继续启动？(y/N): ")
    if response.lower() != 'y':
        sys.exit(0)

# 启动应用
print("🚀 正在启动橘猫漫画故事生成器...")
print()

from app import demo

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True
    )
