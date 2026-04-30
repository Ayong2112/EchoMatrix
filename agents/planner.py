# agents/planner.py
import time
from logger import log

class PlannerAgent:
    def __init__(self):
        self.name = "PlannerAgent"

    def analyze_topic(self, topic):
        log.info(f"[{self.name}] 接收到主题: {topic}。正在调用大模型进行长链推理...")
        time.sleep(1.5) # 模拟推理耗时
        # 模拟推理结果
        return {
            "core_message": f"深度解析{topic}背后的技术趋势",
            "tone": "专业且充满极客精神"
        }

    def generate_copy(self, analysis, platform):
        log.info(f"[{self.name}] 正在根据 {platform} 的平台调性重写文案...")
        time.sleep(1)
        return f"【{platform} 独家】{analysis['core_message']}。风格：{analysis['tone']}。#小米 #科技"# agents/planner.py
import time
from logger import log

class PlannerAgent:
    def __init__(self):
        self.name = "PlannerAgent"

    def analyze_topic(self, topic):
        log.info(f"[{self.name}] 接收到主题: {topic}。正在调用大模型进行长链推理...")
        time.sleep(1.5) # 模拟推理耗时
        # 模拟推理结果
        return {
            "core_message": f"深度解析{topic}背后的技术趋势",
            "tone": "专业且充满极客精神"
        }

    def generate_copy(self, analysis, platform):
        log.info(f"[{self.name}] 正在根据 {platform} 的平台调性重写文案...")
        time.sleep(1)
        return f"【{platform} 独家】{analysis['core_message']}。风格：{analysis['tone']}。#小米 #科技"