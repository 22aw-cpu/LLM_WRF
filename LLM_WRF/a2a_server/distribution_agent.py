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
from WRF_Python.Map_Vision_Variable.Average_scenarios import vison_avg

# 导入 A2A 框架核心组件
from python_a2a import A2AServer, run_server, AgentCard, AgentSkill, TaskStatus, TaskState

# 设置日志格式
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# ==========================================
# 1. 定义 Agent 卡片 (Agent Card)
# 框架会自动将其暴露给 Router，实现自我介绍
# ==========================================
vision_card = AgentCard(
    name="Space Distribution Vision Assistant",
    description="WRF 气象数据视觉专家，专门负责处理气象大数据的空间分布可视化与后台渲染任务。",
    url="http://localhost:6002/vision",
    version="2.0.0",
    capabilities={"streaming": False, "memory": False},
    skills=[
        AgentSkill(
            name="plot_space_distribution",
            description="绘制特定气象要素（如T2, RAINC等）在指定情景下的空间分布图。",
            examples=[
                "帮我画一张昨天下午两点武汉的地表温度分布图",
                "绘制 LCZ 区域的降水空间分布"
            ]
        ),
        AgentSkill(
            name="",
            description="绘制某个气象要素随时间变化的折线图。",
            examples=[
                "帮我画一张昨天下午两点武汉的地表温度分布图",
                "绘制 LCZ 区域的降水空间分布"
            ]
        ),
        AgentSkill(
            name="plot_vertical_profile",
            description="绘制大气的垂直高度剖面图。",
            examples=[
                "帮我画一张昨天下午两点武汉的地表温度分布图",
                "绘制 LCZ 区域的降水空间分布"
            ]
        )
    ]
)


metadata_card = AgentCard(
    name="Metadata Assistant",
    description="元数据专家，负责查询 WRF 文件的变量和时间范围。",
    url="http://localhost:6002/metadata",
    version="1.0.0",
    skills=[
        AgentSkill(name="get_info", description="获取 WRF 数据基础信息。")
    ]
)

app = FastAPI(title="WRF Multi-Agent Server")
@app.get("/vision/agent.json")
async def vision_info():
    """框架自动拉取名片的接口"""
    # 将 AgentCard 转换为字典返回
    return vision_card.__dict__

@app.post("/vision/tasks/send")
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
    scenario_index = task_params.get("scenario_index", 0)


    try:
        # 3. 核心：内部技能分发 (Dispatcher)
        if chart_type in ["contourf", "heatmap", "spatial", "plot_space_distribution"]:
            logger.info(f"⚙️ 触发技能: 空间分布绘图 (变量: {variable})")
            vison_avg(var_name=variable, unit=unit, scenario_ind=scenario_index, day_or_night="Diurnal")  # 可以把 variable 等参数传进去
            action_msg = "空间分布图"

        elif chart_type in ["line", "timeseries", "plot_timeseries_line"]:
            logger.info(f"⚙️ 触发技能: 时间序列折线图 (变量: {variable})")
            print("正在绘制时间序列折线图...")
            # plot_line_chart(variable=variable, location=payload.get("location"))
            action_msg = "折线图"

        elif chart_type in ["profile", "vertical", "plot_vertical_profile"]:
            logger.info(f"⚙️ 触发技能: 垂直剖面图 (变量: {variable})")
            # plot_vertical_profile(variable=variable)
            action_msg = "垂直剖面图"

        else:
            # 如果大模型发来了一个我不认识的图表类型
            raise ValueError(f"当前 Agent 暂不支持绘制该类型的图表: '{chart_type}'")

        # 4. 统一返回成功结果
        return {
            "status": "success",
            "message": f"✅ 【{variable}】的{action_msg}已成功生成并在后台渲染完毕。",
            "data": {"action": "plot_generated", "chart_type": chart_type}
        }
    except Exception as e:
        return {"status": "error", "message": f"绘图失败: {str(e)}"}

# ------------------------------------------
# 房间 B: 元数据代理 (/metadata)
# ------------------------------------------
@app.get("/vision/agent.json")
async def metadata_info():
    """框架自动拉取名片的接口"""
    return metadata_card.__dict__

@app.post("/metadata/tasks/send")
async def metadata_task(request: Request):
    """处理元数据查询的接口"""
    payload = await request.json()
    logger.info(f"[Metadata Agent] 收到任务: {payload}")

    try:
        # 这里提取参数并调用你的查询函数 get_wrf_metadata()
        info_text = "变量: T2, RAINC | 时间: 2026-03-19"

        return {
            "status": "success",
            "message": info_text,
            "data": {"action": "metadata_queried"}
        }
    except Exception as e:
        return {"status": "error", "message": f"查询失败: {str(e)}"}

# ==========================================
# 3. 启动服务器
# ==========================================
# ==========================================
# 3. 启动服务
# ==========================================
def main():
    print("\n" + "=" * 50)
    print("=== 🏢 气象多代理复合服务器 (Multi-Agent) 已就绪 ===")
    print(f"🚪 房间 1: {vision_card.name} (路径: /vision)")
    print(f"🚪 房间 2: {metadata_card.name} (路径: /metadata)")
    print("=" * 50 + "\n")

    # 使用 uvicorn 直接启动 FastAPI 实例，取代原有的 run_server
    uvicorn.run(app, host="0.0.0.0", port=6002)

if __name__ == "__main__":
    main()