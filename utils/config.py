"""
配置管理模块
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()


class Config:
    """应用配置类"""

    # API 配置
    BASE_URL = os.getenv('BASE_URL', 'https://api-inference.modelscope.cn/')
    API_KEY = os.getenv('MODELSCOPE_API_KEY')

    # 模型配置
    STORY_MODEL = 'Qwen/Qwen3-235B-A22B-Instruct-2507'
    IMAGE_MODEL = 'Qwen/Qwen-Image'

    # 图像生成配置
    MAX_GENERATION_ATTEMPTS = 60  # 最多尝试次数
    POLL_INTERVAL = 5  # 轮询间隔（秒）
    MAX_GENERATION_TIME = 300  # 最大生成时间（秒）

    # 临时文件配置
    TEMP_DIR = Path("/tmp/orange_cat_story")

    # Gradio 配置
    SERVER_NAME = "0.0.0.0"
    SERVER_PORT = 7860
    SHARE = False  # 是否生成公共分享链接

    @classmethod
    def validate(cls):
        """验证配置"""
        if not cls.API_KEY:
            raise ValueError("MODELSCOPE_API_KEY 未设置，请设置环境变量")

        # 创建临时目录
        cls.TEMP_DIR.mkdir(exist_ok=True)

        return True


# 验证配置
try:
    Config.validate()
except ValueError as e:
    print(f"⚠️  配置错误: {e}")
