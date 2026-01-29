import gradio as gr
from pathlib import Path
from typing import Tuple, Optional

from PIL import Image


ASSETS_DIR = Path(__file__).parent / "images"


def _load_demo_image() -> Optional[Image.Image]:
    demo_path = ASSETS_DIR / "hf_model_page.png"
    if demo_path.exists():
        try:
            return Image.open(demo_path)
        except Exception:
            return None
    return None


def generate_image(
    prompt: str,
    negative_prompt: str,
    num_steps: int,
    guidance_scale: float,
    seed: int,
    width: int,
    height: int,
) -> Tuple[Optional[Image.Image], str]:
    img = _load_demo_image()
    status = "本仓库聚焦轻小说封面风格的文本生成图像 WebUI，模板源于 animagine-xl-3.0-WebUI。"
    return img, status


def build_demo() -> gr.Blocks:
    with gr.Blocks(title="Light Novel Cover 文本生成封面 WebUI") as demo:
        gr.Markdown("""# Light Novel Cover 文本生成封面 WebUI

面向轻小说与文艺作品封面生成的 WebUI 模板，以 animagine-xl-3.0 的动漫风建模能力为基础进行扩展。""")
    return demo


def main() -> None:
    demo = build_demo()
    demo.queue().launch()


if __name__ == "__main__":
    main()
