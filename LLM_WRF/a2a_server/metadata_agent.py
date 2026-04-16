#!/usr/bin/env python
"""
专业版：基于 python_a2a 框架原生类构建，自动管理 Agent Card 和任务流转。
"""
import uvicorn
import json # 确保顶部导入了 json
import logging
import traceback
from fastapi import FastAPI, Request
# 强制 Matplotlib 在后台静默绘图，解决无 GUI 报错问题 (必须在其他绘图库前引入)
import matplotlib
matplotlib.use('Agg')
# 导入 A2A 框架核心组件
from python_a2a import A2AServer, run_server, AgentCard, AgentSkill, TaskStatus, TaskState
from WRF_Python.WRFOUT_metadata import get_wrf_metadata
# 设置日志格式
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# 1. 定义 Agent 卡片 (Agent Card)
# 框架会自动将其暴露给 Router，实现自我介绍
metadata_card = AgentCard(
    name="Metadata Assistant",
    description="元数据专家，负责查询 WRF 文件的变量和时间范围。",
    url="http://localhost:6004/metadata",
    version="1.0.0",
    skills=[
        AgentSkill(name="get_info", description="获取 WRF 数据基础信息。")
    ]
)

app = FastAPI(title="WRF Multi-Agent Server")
# 房间 B: 元数据代理 (/metadata)
@app.get("/metadata/agent.json")
async def metadata_info():
    """框架自动拉取名片的接口"""
    return metadata_card.__dict__

@app.post("/metadata/tasks/send")
@app.post("/metadata/a2a/tasks/send") # 兼容冗余路径
async def metadata_task(request: Request):
    """处理元数据查询的接口"""
    payload = await request.json()
    # 1. 提取 JSON-RPC ID (非常重要！)
    request_id = payload.get("id")
    logger.info(f"[Metadata Agent] 收到任务: {payload}")

    try:
        # 提取任务参数
        task_params = {}
        if "params" in payload and "message" in payload["params"]:
            text_data = payload["params"]["message"].get("content", {}).get("text", "{}")
            try:
                task_params = json.loads(text_data)
            except json.JSONDecodeError:
                task_params = {}
        elif "content" in payload:
            text_data = payload.get("content", {}).get("text", "{}")
            try:
                task_params = json.loads(text_data)
            except json.JSONDecodeError:
                task_params = {}

        logger.info(f"[Metadata Agent] 解析后的参数: {task_params}")

        # 调用元数据查询函数
        info_text = get_wrf_metadata()

        # 4. 构造符合 JSON-RPC 2.0 的返回格式
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {
                "status": "success",
                "message": "元数据查询成功",
                "data": info_text
            }
        }
    except Exception as e:
        logger.error(f"[Metadata Agent] 处理任务时出错: {str(e)}")
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {"code": -32603, "message": str(e)}
        }


# 3. 启动服务
def main():
    print("\n" + "=" * 50)
    print("=== 🏢 气象多代理复合服务器 (Multi-Agent) 已就绪 ===")
    print(f"🚪 房间 2: {metadata_card.name} (路径: /metadata)")
    print("=" * 50 + "\n")
    # 使用 uvicorn 直接启动 FastAPI 实例，取代原有的 run_server
    uvicorn.run(app, host="0.0.0.0", port=6004)

if __name__ == "__main__":
    main()