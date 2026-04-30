# agents/visual.py
import time
from logger import log

class VisualAgent:
    def __init__(self):
        self.name = "VisualAgent"

    def generate_image(self, keywords):
        log.info(f"[{self.name}] 提取关键词: {keywords}。正在调用绘图模型...")
        time.sleep(2) # 模拟绘图耗时
        return f"generated_image_{int(time.time())}.png"

    def resize_image(self, image_path, platform):
        log.info(f"[{self.name}] 正在将图片 {image_path} 裁剪适配 {platform} 尺寸...")
        time.sleep(0.5)
        return f"resized_{platform}_{image_path}"