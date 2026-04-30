# agents/publisher.py
import time
from logger import log

class PublisherAgent:
    def __init__(self):
        self.name = "PublisherAgent"

    def publish(self, platform, text, image_path):
        log.info(f"[{self.name}] 🚀 正在向 {platform} 提交内容...")
        log.info(f"       └── 文案: {text[:30]}...")
        log.info(f"       └── 附件: {image_path}")
        time.sleep(1)
        return True