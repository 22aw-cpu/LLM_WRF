#!/usr/bin/env python
"""
Space Distribution Vision A2A Server
专业版：基于 python_a2a 框架原生类构建，自动管理 Agent Card 和任务流转。
"""
import os
import sys
# 将项目根目录添加到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import uvicorn
import json # 确保顶部导入了 json
import logging
import traceback
from fastapi import FastAPI, Request
# 强制 Matplotlib 在后台静默绘图，解决无 GUI 报错问题 (必须在其他绘图库前引入)
import matplotlib
matplotlib.use('Agg')

from a2a_server.strategies.factory import ChartDrawingStrategyFactory
# 导入 A2A 框架核心组件
from python_a2a import A2AServer, run_server, AgentCard, AgentSkill, TaskStatus, TaskState

# 设置日志格式
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# ==========================================
# 1. 定义 Agent 卡片 (Agent Card)
# 框架会自动将其暴露给 Router，实现自我介绍
# ==========================================
# 修改后的 Agent Card
linechart_card = AgentCard(
    name="WRF Statistics Visualizer",
    description="专门负责 WRF 气象模拟结果的统计分析与可视化。能够绘制时间序列趋势、多工况对比柱状图、空间均值统计等图表。",
    url="http://localhost:6003/stats", # 建议同步修改路径
    version="2.1.0",
    capabilities={"streaming": False, "memory": False},
    skills=[
        AgentSkill(
            name="plot_trend_chart",
            description="绘制气象要素（如温湿度、风速）随时间变化的趋势折线图，支持多工况对比。",
            examples=["对比武汉 2024 年与 2060 年夏季典型日的温度变化折线图", "绘制未来 24 小时的降水趋势"]
        ),
        AgentSkill(
            name="plot_comparison_bar",
            description="绘制不同工况或区域之间气象指标差异的柱状图。",
            examples=["对比不同屋顶改造策略下的降温幅度柱状图", "分析各 LCZ 区域的平均热岛强度"]
        )
    ]
)

app = FastAPI(title="WRF Multi-Agent Server")
@app.get("/stats/agent.json")
async def vision_info():
    """框架自动拉取名片的接口"""
    # 将 AgentCard 转换为字典返回
    return linechart_card.__dict__

@app.post("/stats/tasks/send")
async def vision_task(request: Request):
    """处理绘图任务的接口"""
    payload = await request.json()
    logger.info(f"[Vision Agent] 收到原始任务: {payload}")

    # 【修复 2】: 剥洋葱，提取深层嵌套的文本内容
    # A2A 框架有时会包在 params.message 里，有时直接包在 content 里，我们做一个兼容
    if "params" in payload and "message" in payload["params"]:
        text_data = payload["params"]["message"].get("content", {}).get("text", "{}")
    elif "content" in payload:
        text_data = payload.get("content", {}).get("text", "{}")
    else:
        text_data = "{}"
    # 将提取出来的字符串反序列化为真正的字典
    try:
        task_params = json.loads(text_data)
    except json.JSONDecodeError:
        task_params = {}

    logger.info(f"解包后的实际参数: {task_params}")

    # 现在的 chart_type 正确拿到
    chart_type = task_params.get("chart_type", "").lower()
    variable = task_params.get("variable")
    unit = task_params.get("unit")

    try:
        # 获取策略，判断是用折线图还是柱状图，返回的是 LineChartStrategy()，或 BarChartStrategy()，一个对象
        strategy = ChartDrawingStrategyFactory.get_strategy(chart_type)
        if not strategy:
            raise ValueError(f"当前 Agent 暂不支持绘制该类型的图表: '{chart_type}'")
        
        # 执行绘制
        logger.info(f"⚙️ 触发技能: {chart_type} (变量: {variable})")
        print(f"正在绘制{chart_type}...")
        # 调用策略绘制具体的图表
        action_msg = strategy.draw(task_params)

        # 4. 统一返回成功结果
        return {
            "status": "success",
            "message": f"✅ 【{variable}】的{action_msg}已成功生成并在后台渲染完毕。",
            "data": {"action": "plot_generated", "chart_type": chart_type}
        }
    except Exception as e:
        return {"status": "error", "message": f"绘图失败: {str(e)}"}

def main():
    print("\n" + "=" * 50)
    print("=== 🏢 气象多代理复合服务器 (Multi-Agent) 已就绪 ===")
    print(f"🚪 房间: {linechart_card.name}")
    print("=" * 50 + "\n")

    # 使用 uvicorn 直接启动 FastAPI 实例，取代原有的 run_server
    uvicorn.run(app, host="0.0.0.0", port=6003)

if __name__ == "__main__":
    main()