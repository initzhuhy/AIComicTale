"""
测试文件示例

运行测试:
  pip install pytest
  pytest test_app.py -v
"""

import pytest
from unittest.mock import Mock, patch


def test_imports():
    """测试基本导入"""
    try:
        import gradio as gr
        import requests
        from openai import OpenAI
        from PIL import Image
        assert True
    except ImportError as e:
        pytest.fail(f"导入失败: {e}")


def test_config():
    """测试配置加载"""
    from utils.config import Config

    assert hasattr(Config, 'BASE_URL')
    assert hasattr(Config, 'STORY_MODEL')
    assert hasattr(Config, 'IMAGE_MODEL')


@patch('app.client')
def test_format_story_text(mock_client):
    """测试故事文本格式化"""
    from app import format_story_text

    paragraphs = [
        {
            'title': '测试标题',
            'main_subject': '一只橘猫',
            'key_details': '详细描述',
            'composition': '近景'
        }
    ]

    result = format_story_text(paragraphs)

    assert '# 📖 故事详情' in result
    assert '## 1. 测试标题' in result
    assert '🎭 主体' in result
    assert '一只橘猫' in result


def test_env_example_exists():
    """测试环境变量示例文件存在"""
    import os
    assert os.path.exists('.env.example')


def test_readme_exists():
    """测试 README 文件存在"""
    import os
    assert os.path.exists('README.md')


def test_requirements_exists():
    """测试 requirements.txt 存在"""
    import os
    assert os.path.exists('requirements.txt')


if __name__ == "__main__":
    pytest.main([__file__, '-v'])
