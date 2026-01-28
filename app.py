"""
橘猫漫画故事生成器 - Gradio 版本
基于 Qwen3-235B 和 Qwen-Image

作者: Want595
版本: 2.0.0
"""

import gradio as gr
import os
import json
import time
import requests
from io import BytesIO
from PIL import Image
from openai import OpenAI
from pathlib import Path
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()

# ============= 配置 =============
BASE_URL = os.getenv('BASE_URL', 'https://api-inference.modelscope.cn/')
API_KEY = os.getenv('MODELSCOPE_API_KEY')

# 检查 API Key 是否已设置
if not API_KEY:
    print("\n" + "="*60)
    print("❌ 错误: MODELSCOPE_API_KEY 环境变量未设置")
    print("="*60)
    print("\n请先设置 API Key，然后再运行程序：\n")
    print("方式1: 设置环境变量")
    print("  export MODELSCOPE_API_KEY='your_api_key_here'  # Linux/Mac")
    print("  $env:MODELSCOPE_API_KEY='your_api_key_here'    # Windows PowerShell\n")
    print("方式2: 创建 .env 文件")
    print("  cp .env.example .env")
    print("  然后编辑 .env 文件，填入你的 API Key\n")
    print("获取 API Key:")
    print("  1. 访问 https://modelscope.cn/")
    print("  2. 登录后进入「个人中心」→「访问令牌」")
    print("  3. 创建新的 API Key")
    print("="*60 + "\n")
    import sys
    sys.exit(1)

# 创建 OpenAI 客户端
client = OpenAI(
    base_url=f'{BASE_URL}v1',
    api_key=API_KEY
)

# 创建临时目录
TEMP_DIR = Path("/tmp/orange_cat_story")
TEMP_DIR.mkdir(exist_ok=True)

# ============= 核心函数 =============

def generate_story(theme: str) -> list:
    """
    生成故事脚本

    Args:
        theme: 故事主题

    Returns:
        包含 4 个段落的列表
    """
    prompt = f"""请基于主题"{theme}"创建一个关于橘猫的四格漫画故事。

要求：
1. 生成恰好4个段落，每个段落对应一幅漫画画面
2. 主角必须是同一只橘猫，保持外观一致（橘色条纹、胖胖的、圆圆的脸）
3. 每个段落必须严格按照以下JSON格式输出（不要有任何额外的文字说明）：

{{
  "paragraphs": [
    {{
      "title": "段落1标题",
      "main_subject": "一只胖胖的橘色条纹猫",
      "key_details": "具体的动作、表情、周围环境、光照效果等详细描述",
      "composition": "画面构图要求，如特写、全景、视角等"
    }},
    {{
      "title": "段落2标题",
      "main_subject": "同一只胖胖的橘色条纹猫",
      "key_details": "具体的动作、表情、周围环境、光照效果等详细描述",
      "composition": "画面构图要求"
    }},
    {{
      "title": "段落3标题",
      "main_subject": "同一只胖胖的橘色条纹猫",
      "key_details": "具体的动作、表情、周围环境、光照效果等详细描述",
      "composition": "画面构图要求"
    }},
    {{
      "title": "段落4标题",
      "main_subject": "同一只胖胖的橘色条纹猫",
      "key_details": "具体的动作、表情、周围环境、光照效果等详细描述",
      "composition": "画面构图要求"
    }}
  ]
}}

请确保：
- 只输出JSON，不要有其他任何文字
- 故事要连贯有趣
- 每个画面描述要足够详细，包含颜色、姿势、背景、光照
- 所有段落中的橘猫外观要一致"""

    response = client.chat.completions.create(
        model='Qwen/Qwen3-235B-A22B-Instruct-2507',
        messages=[
            {
                'role': 'system',
                'content': '你是一个专业的漫画故事创作助手，擅长创作有趣的四格漫画故事。你只输出JSON格式的内容，不输出其他任何文字。'
            },
            {
                'role': 'user',
                'content': prompt
            }
        ],
        stream=False
    )

    story_content = response.choices[0].message.content

    # 解析JSON响应
    try:
        story_data = json.loads(story_content)
        paragraphs = story_data.get('paragraphs', [])
    except json.JSONDecodeError:
        # 如果不是纯JSON，尝试提取JSON部分
        start_idx = story_content.find('{')
        end_idx = story_content.rfind('}') + 1
        if start_idx != -1 and end_idx > start_idx:
            story_data = json.loads(story_content[start_idx:end_idx])
            paragraphs = story_data.get('paragraphs', [])
        else:
            raise ValueError("无法解析生成的故事内容")

    if len(paragraphs) != 4:
        raise ValueError(f"生成的故事段落数量不正确，期望4个，实际{len(paragraphs)}个")

    return paragraphs


def generate_single_image(paragraph: dict, index: int) -> str:
    """
    生成单张图片

    Args:
        paragraph: 段落信息
        index: 图片索引

    Returns:
        图片文件路径
    """
    # 构建图片生成的提示词
    main_subject = paragraph.get('main_subject', '')
    key_details = paragraph.get('key_details', '')
    composition = paragraph.get('composition', '')

    # 组合成完整的提示词，强调漫画风格
    image_prompt = f"Manga style comic art, {main_subject}, {key_details}, {composition}, cartoon illustration, clean lines, vibrant colors, comic book style"

    # 调用Qwen-Image生成图片（异步模式）
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "X-ModelScope-Async-Mode": "true"
    }

    response = requests.post(
        f"{BASE_URL}v1/images/generations",
        headers=headers,
        data=json.dumps({
            "model": "Qwen/Qwen-Image",
            "prompt": image_prompt
        }, ensure_ascii=False).encode('utf-8')
    )

    response.raise_for_status()
    task_id = response.json()["task_id"]

    # 轮询等待图片生成完成
    max_attempts = 60  # 最多等待5分钟
    attempt = 0

    while attempt < max_attempts:
        result = requests.get(
            f"{BASE_URL}v1/tasks/{task_id}",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                "X-ModelScope-Task-Type": "image_generation"
            }
        )
        result.raise_for_status()
        task_data = result.json()

        if task_data["task_status"] == "SUCCEED":
            image_url = task_data["output_images"][0]

            # 下载并保存图片
            image_response = requests.get(image_url)
            image = Image.open(BytesIO(image_response.content))

            # 保存图片到临时目录
            filename = f"story_image_{int(time.time())}_{index}.jpg"
            filepath = TEMP_DIR / filename
            image.save(filepath)

            return str(filepath)

        elif task_data["task_status"] == "FAILED":
            raise Exception(f'图片生成失败: {task_data.get("error", "未知错误")}')

        time.sleep(5)
        attempt += 1

    raise Exception("图片生成超时（超过5分钟）")


def format_story_text(paragraphs: list) -> str:
    """
    格式化故事文本为 Markdown

    Args:
        paragraphs: 段落列表

    Returns:
        Markdown 格式的文本
    """
    markdown = "# 📖 故事详情\n\n"
    for i, p in enumerate(paragraphs, 1):
        markdown += f"## {i}. {p['title']}\n\n"
        markdown += f"**🎭 主体:** {p['main_subject']}\n\n"
        markdown += f"**✨ 细节:** {p['key_details']}\n\n"
        markdown += f"**🎨 构图:** {p['composition']}\n\n"
        markdown += "---\n\n"
    return markdown


def generate_comic_story(theme: str, progress=gr.Progress()):
    """
    主函数：生成四格漫画故事

    Args:
        theme: 故事主题
        progress: Gradio 进度追踪器

    Returns:
        四个元组，每个包含 (图片路径, 文本信息)
    """
    # 输入验证
    if not theme or not theme.strip():
        gr.Warning("⚠️ 请输入故事主题")
        error_msg = "## ⚠️ 请输入故事主题\n\n请在左侧输入框中输入一个故事主题"
        return None, error_msg, None, error_msg, None, error_msg, None, error_msg

    try:
        # 步骤1: 生成故事脚本
        progress(0.1, desc="🎬 正在生成故事脚本...")
        paragraphs = generate_story(theme)

        progress(0.3, desc="✅ 故事脚本生成完成，开始生成图片...")

        # 步骤2: 批量生成图片和文本
        results = []
        for i, paragraph in enumerate(paragraphs):
            progress(0.3 + (i+1)*0.15, desc=f"🖼️ 正在生成第 {i+1}/4 张图片...")
            image_path = generate_single_image(paragraph, i)

            # 格式化单个段落的文本
            text = f"""## {i+1}. {paragraph['title']}

**🎭 主体:** {paragraph['main_subject']}

**✨ 细节:** {paragraph['key_details']}

**🎨 构图:** {paragraph['composition']}
"""
            results.append((image_path, text))

        # 步骤3: 返回4个图片和文本对
        progress(1.0, desc="✅ 生成完成！")
        gr.Info("🎉 故事生成成功！")

        # 返回4对结果
        return (results[0][0], results[0][1],
                results[1][0], results[1][1],
                results[2][0], results[2][1],
                results[3][0], results[3][1])

    except Exception as e:
        error_msg = f"## ❌ 生成失败\n\n**错误信息：** {str(e)}\n\n请检查：\n1. API Key 是否配置正确\n2. 网络连接是否正常\n3. API 服务是否可用"
        gr.Error(f"❌ 生成失败: {str(e)}")
        return None, error_msg, None, error_msg, None, error_msg, None, error_msg


# ============= Gradio 界面 =============

# 自定义主题
custom_theme = gr.themes.Soft(
    primary_hue="orange",
    secondary_hue="blue",
    font=[gr.themes.GoogleFont("Noto Sans SC"), "sans-serif"]
)

# 构建界面
with gr.Blocks(
    theme=custom_theme,
    title="🐱 橘猫漫画故事生成器",
    css="""
        .gradio-container {
            max-width: 1200px !important;
        }
        .story-title {
            text-align: center;
            margin-bottom: 1rem;
        }
    """
) as demo:

    # 标题和说明
    gr.Markdown(
        """
        # 🐱 橘猫漫画故事生成器

        ✨ 输入故事主题，AI 将为您创作精彩的四格漫画故事

        基于 **Qwen3-235B** 故事生成 + **Qwen-Image** 图像生成
        """,
        elem_classes="story-title"
    )

    # 主要内容区域
    with gr.Row():
        # 左侧：输入区域
        with gr.Column(scale=1):
            theme_input = gr.Textbox(
                label="📝 故事主题",
                placeholder="例如：橘猫的冒险、橘猫偷吃小鱼干、橘猫的懒散一天...",
                lines=3,
                max_lines=5
            )

            generate_btn = gr.Button(
                "🎨 生成故事",
                variant="primary",
                size="lg"
            )

            gr.Markdown("### 💡 示例主题")
            gr.Examples(
                examples=[
                    ["橘猫的冒险"],
                    ["橘猫偷吃小鱼干"],
                    ["橘猫的懒散一天"],
                    ["橘猫和主人的故事"],
                    ["橘猫的减肥计划"],
                    ["橘猫当侦探"]
                ],
                inputs=theme_input,
                label=None
            )

            gr.Markdown(
                """
                ### 📌 使用提示

                1. 输入一个有趣的故事主题
                2. 点击「生成故事」按钮
                3. 等待 3-5 分钟（生成需要时间）
                4. 欣赏您的专属四格漫画
                """
            )

        # 右侧：输出区域 - 四格漫画
        with gr.Column(scale=2):
            gr.Markdown("## 🖼️ 四格漫画")

            # 第一行：格子1和格子2
            with gr.Row():
                with gr.Column():
                    image1 = gr.Image(
                        label="第 1 格",
                        type="filepath",
                        show_label=True,
                        height=300
                    )
                    text1 = gr.Markdown(
                        value="",
                        show_label=False
                    )

                with gr.Column():
                    image2 = gr.Image(
                        label="第 2 格",
                        type="filepath",
                        show_label=True,
                        height=300
                    )
                    text2 = gr.Markdown(
                        value="",
                        show_label=False
                    )

            # 第二行：格子3和格子4
            with gr.Row():
                with gr.Column():
                    image3 = gr.Image(
                        label="第 3 格",
                        type="filepath",
                        show_label=True,
                        height=300
                    )
                    text3 = gr.Markdown(
                        value="",
                        show_label=False
                    )

                with gr.Column():
                    image4 = gr.Image(
                        label="第 4 格",
                        type="filepath",
                        show_label=True,
                        height=300
                    )
                    text4 = gr.Markdown(
                        value="",
                        show_label=False
                    )

    # 绑定事件
    generate_btn.click(
        fn=generate_comic_story,
        inputs=theme_input,
        outputs=[image1, text1, image2, text2, image3, text3, image4, text4]
    )

    # 也支持回车键提交
    theme_input.submit(
        fn=generate_comic_story,
        inputs=theme_input,
        outputs=[image1, text1, image2, text2, image3, text3, image4, text4]
    )

    # 页脚
    gr.Markdown(
        """
        ---

        🚀 **技术栈:** Gradio + Qwen3-235B + Qwen-Image

        ⚡ **Powered by** [Gradio](https://gradio.app) | 🤖 **AI Models by** [ModelScope](https://modelscope.cn)

        📝 **Version:** 2.0.0 | 👨‍💻 **Author:** O3sky
        """
    )


# ============= 启动应用 =============

if __name__ == "__main__":
    # 检查 API Key
    if not API_KEY:
        print("⚠️  警告: MODELSCOPE_API_KEY 未设置")
        print("请设置环境变量或创建 .env 文件")
        print("示例: export MODELSCOPE_API_KEY='your_api_key_here'")

    # 启动应用
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,  # 设为 True 可生成公共分享链接
        show_error=True,
        show_api=False
    )
