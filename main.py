# main.py
import time
from logger import log
from config import PLATFORMS
from agents.planner import PlannerAgent
from agents.visual import VisualAgent
from agents.publisher import PublisherAgent

def main():
    log.info("="*40)
    log.info("🌈 欢迎使用 PrismAI 多模态内容分发系统")
    log.info("="*40)

    # 1. 初始化 Agents
    planner = PlannerAgent()
    visual = VisualAgent()
    publisher = PublisherAgent()

    # 2. 用户输入
    topic = input("请输入内容主题 (例如: 小米汽车技术发布): ")
    
    # 3. 核心逻辑流 (Agent 协作)
    
    # Step A: 策划 Agent 进行全局分析
    analysis = planner.analyze_topic(topic)
    
    # Step B: 视觉 Agent 生成基础素材
    base_image = visual.generate_image(analysis['core_message'])
    
    # Step C: 循环处理每个平台 (多 Agent 并行协作的模拟)
    for platform in PLATFORMS:
        log.info("-" * 30)
        
        # 策划 Agent 生成特定平台文案
        copy_text = planner.generate_copy(analysis, platform)
        
        # 视觉 Agent 适配特定平台图片
        final_image = visual.resize_image(base_image, platform)
        
        # 发布 Agent 执行发布
        publisher.publish(platform, copy_text, final_image)
        
        log.info(f"✅ {platform} 发布成功！")
        time.sleep(0.5)

    log.info("="*40)
    log.info("🎉 所有任务已完成！")

if __name__ == "__main__":
    main()