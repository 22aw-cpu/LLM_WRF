# 导入必要的模块
# 注意：本文件原本基于Streamlit构建，现在去除Streamlit部分，转换为一个可独立运行的Python脚本
# 用于验证核心逻辑：意图识别、代理路由、响应生成等
# 运行时需确保相关依赖服务（如代理服务器）已启动
# 核心逻辑保持不变，仅将UI交互替换为命令行输入输出
import json  # 用于JSON解析和序列化
import re  # 用于清理和处理响应字符串
import logging  # 用于记录日志信息，便于调试
import os  # 用于文件路径操作
import pandas as pd  # 用于创建表格文件

# 导入自定义模块（假设这些模块已存在于环境中）
from python_a2a import AgentNetwork, A2AClient, AIAgentRouter  # A2A代理网络、客户端和路由器
from langchain_openai import ChatOpenAI  # LangChain的OpenAI聊天模型
from langchain_core.prompts import ChatPromptTemplate  # LangChain的聊天提示模板
from config.config import Config  # 配置文件类，用于加载API配置

# 设置日志模块
# 日志用于记录关键步骤，便于问题排查
logger = logging.getLogger(__name__)  # 获取当前模块的日志记录器
logger.setLevel(logging.INFO)  # 设置日志级别为INFO
handler = logging.StreamHandler()  # 创建流处理器，将日志输出到控制台
handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))  # 设置日志格式，包括时间、级别和消息
logger.addHandler(handler)  # 将处理器添加到日志记录器

# 初始化全局变量，用于模拟会话状态
# 这些变量替换了Streamlit的session_state
messages = []  # 存储对话历史消息列表，每个元素为字典{"role": "user/assistant", "content": "消息内容"}
agent_network = None  # 代理网络实例
router = None  # AI代理路由器实例
llm = None  # 大语言模型实例
agent_urls = {}  # 存储代理的URL信息字典
conversation_history = ""  # 存储整个对话历史字符串，用于意图识别

# 元数据信息存储
wrf_metadata = {
    "scenarios": [],  # 存储可用的情景列表
    "variables": [],  # 存储可用的变量列表
    "variables_details": [],  # 存储变量的详细信息（包括单位、描述等）
    "metadata_loaded": False,  # 标记元数据是否已加载
    "metadata_table_path": None  # 元数据表格文件路径
}

def create_metadata_table(variables_info, scenarios_list):
    """
    创建元数据表格文件，包含变量信息和情景信息
    
    Args:
        variables_info: 变量详细信息列表，每个元素包含name, units, description等
        scenarios_list: 情景列表
    
    Returns:
        str: 表格文件的保存路径
    """
    try:
        # 创建变量信息表格
        variables_df = pd.DataFrame(variables_info)
        
        # 创建情景信息表格
        scenarios_df = pd.DataFrame({
            'scenario_name': scenarios_list,
            'scenario_index': range(len(scenarios_list))
        })
        
        # 创建输出目录
        output_dir = os.path.join(os.path.dirname(__file__), 'metadata_tables')
        os.makedirs(output_dir, exist_ok=True)
        
        # 保存变量表格
        variables_table_path = os.path.join(output_dir, 'wrf_variables.csv')
        variables_df.to_csv(variables_table_path, index=False, encoding='utf-8-sig')
        
        # 保存情景表格
        scenarios_table_path = os.path.join(output_dir, 'wrf_scenarios.csv')
        scenarios_df.to_csv(scenarios_table_path, index=False, encoding='utf-8-sig')
        
        # 创建综合参考表格（变量+单位+描述）
        reference_df = variables_df[['name', 'units', 'description']].copy()
        reference_table_path = os.path.join(output_dir, 'wrf_reference.csv')
        reference_df.to_csv(reference_table_path, index=False, encoding='utf-8-sig')
        
        logger.info(f"元数据表格已生成:")
        logger.info(f"  - 变量表: {variables_table_path}")
        logger.info(f"  - 情景表: {scenarios_table_path}")
        logger.info(f"  - 参考表: {reference_table_path}")
        
        return reference_table_path
        
    except Exception as e:
        logger.error(f"创建元数据表格失败: {str(e)}")
        return None

# 初始化代理网络和相关组件
# 此部分在脚本启动时执行一次，模拟Streamlit的初始化
def initialize_system():
    """
    初始化系统组件，包括代理网络、路由器、LLM和会话状态
    核心逻辑：构建AgentNetwork，添加代理，创建路由器和LLM，并加载WRF元数据
    """
    global agent_network, router, llm, agent_urls, conversation_history, wrf_metadata
    
    # 创建代理网络实例
    network = AgentNetwork(name="WRF Assistant Network")
    # 添加空间分布视觉代理
    network.add("Space Distribution Vision Assistant", "http://localhost:6002/vision")
    # 添加统计图表代理
    network.add("WRF Statistics Visualizer", "http://localhost:6003/stats")
    # 添加元数据代理
    network.add("Metadata Assistant", "http://localhost:6004/metadata")
    agent_network = network

    # 创建AI代理路由器
    router = AIAgentRouter(
        llm_client=A2AClient("http://localhost:6666"),
        agent_network=network
    )

    # 加载配置并创建LLM
    conf = Config()
    llm = ChatOpenAI(
        model=conf.model_name,
        api_key=conf.api_key,
        base_url=conf.api_url,
        temperature=0
    )

    # 初始化对话历史为空字符串
    conversation_history = ""
    
    # 加载配置中的情景信息
    wrf_metadata["scenarios"] = conf.wrf_scenarios
    
    # 使用 WRFOUT_metadata.py 获取元数据
    print("正在加载WRF数据元数据...")
    try:
        from WRF_Python.WRFOUT_metadata import get_wrf_metadata
        
        # 获取情景0的元数据
        metadata_result, variables_info_detail = get_wrf_metadata(scenario_index=0)
        
        if isinstance(metadata_result, dict) and metadata_result.get("status") == "success":
            # 提取轻量模式的变量信息（用于传递给LLM，节省token）
            variables_info = metadata_result.get("variables", [])
            # 提取变量名列表
            wrf_metadata["variables"] = [var["变量"] for var in variables_info]
            # 保存完整的变量信息
            wrf_metadata["variables_details"] = variables_info_detail
            wrf_metadata["metadata_loaded"] = True
            print(f"✅ 元数据加载成功！共加载 {len(wrf_metadata['variables'])} 个变量，{len(wrf_metadata['scenarios'])} 个情景")

                
        else:
            error_message = metadata_result.get("message", "未知错误") if isinstance(metadata_result, dict) else "返回格式异常"
            print(f"⚠️ 元数据加载失败: {error_message}")
            # 设置一些常用的默认变量
            wrf_metadata["variables"] = ["T2", "RAINC", "U10", "V10", "WSPD10", "RH2", "PSFC"]
            wrf_metadata["metadata_loaded"] = False
            print("⚠️ 元数据加载失败，使用默认配置")
            print(f"   - 默认变量: {', '.join(wrf_metadata['variables'])}")
            
    except Exception as e:
        print(f"⚠️ 元数据加载异常: {str(e)}，使用默认变量列表")
        wrf_metadata["variables"] = ["T2", "RAINC", "U10", "V10", "WSPD10", "RH2", "PSFC"]
        wrf_metadata["metadata_loaded"] = False
        print("⚠️ 元数据加载失败，使用默认配置")
        print(f"   - 默认变量: {', '.join(wrf_metadata['variables'])}")

# 定义意图识别提示模板
# 此Prompt用于LLM识别用户意图 和 提取槽位信息,气象变量，图的类型，每日平均还是整个实验的平均，
def get_intent_prompt():
    """
    动态生成意图识别提示模板，包含当前的元数据信息
    """
    # 转义情景和变量名中的 { 和 }，避免被 f-string 解析为变量
    scenarios_str = ", ".join([s.replace("{", "{{").replace("}", "}}") for s in wrf_metadata["scenarios"]]) if wrf_metadata["scenarios"] else "无可用情景"
    variables_str = ", ".join([v.replace("{", "{{").replace("}", "}}") for v in wrf_metadata["variables"]]) if wrf_metadata["variables"] else "无可用变量"
    
    # 生成变量-单位映射表
    variable_unit_mapping = ""
    if wrf_metadata["variables_details"]:
        variable_unit_mapping = "\n## 变量-单位映射表\n"
        for var in wrf_metadata["variables_details"]:
            var_name = var.get("name", "N/A")
            var_unit = var.get("units", "N/A")
            var_desc = var.get("description", "")
            # 转义所有部分中的 { 和 }，避免被 f-string 解析为变量
            var_name = var_name.replace("{", "{{").replace("}", "}}")
            var_unit = var_unit.replace("{", "{{").replace("}", "}}")
            var_desc = var_desc.replace("{", "{{").replace("}", "}}")
            variable_unit_mapping += f"- {var_name}: {var_unit} ({var_desc})\n"
    
    # ... existing code ...
    return ChatPromptTemplate.from_template(
        f"""
# Role
你是一个气象大数据系统的智能调度员 (WRF-Insight Meta Router)。你的任务是理解用户关于 WRF 数据的指令，提取绘图参数，并**将任务精准分配给最合适的下游专家代理 (Agent)**。

# Available Agents (可用代理列表)
你只能从以下代理中选择一个来执行任务：
1. "Space Distribution Vision Assistant": 空间分布视觉专家。专门处理带地理底图的二维空间分布图（如：色斑图 contourf、热力图、等值线图）。
2. "WRF Statistics Visualizer": 统计图表专家。专门处理不带地理底图的统计分析图（如：随时间变化的折线图 line、对比区域的柱状图 bar、散点图 scatter）。
3. "Metadata Assistant": 元数据查询专家。专门查询文件信息（如模拟范围、时间步长、可用变量列表）。
*(如果用户的请求超出以上范围，或者意图极度模糊，代理请选择 null)*

# WRF 数据信息
## 可用情景列表
{scenarios_str}

## 可用变量列表
{variables_str}

{variable_unit_mapping}

# Slots (槽位及推断规则)
- variable: 【必须自动推断】将自然语言转换为WRF标准变量名（例如：温度->T2, 降水->RAINC, 风速->WSPD10）。**重要：必须从可用变量列表中选择，如果用户请求的变量不在列表中，请在missing_info中说明。**
- scenario: 【可选】指定使用的情景名称，如果用户未指定则为null。**重要：如果用户指定了情景，必须从可用情景列表中选择，如果情景不存在，请在missing_info中说明。**
- unit: 【严格匹配】**必须从上面的变量-单位映射表中查找对应变量的标准单位，不要随意推断！**
- chart_type: 明确具体的图表类型。如果不需要画图则填 null。
  支持的图表类型分为三大类：
  1. 空间分布图（由 Space Distribution Vision Assistant 处理）：
     - contourf: 色斑图
  2. 折线图（由 WRF Statistics Visualizer 处理）：
     2.1 时间序列折线图（LCZ类型）：
        - line_hours: 时间序列折线图
        - line_hours_diff: 时间序列差值折线图
     2.2 经纬度点折线图：
        - plot_point_hourly_line: 经纬度点时间序列折线图
        - plot_point_hourly_line_diff: 经纬度点时间序列差值折线图
  3. 柱状图（由 WRF Statistics Visualizer 处理）：
     3.1 竖向柱状图（x轴是LCZ类型）：
        - draw_scenario_daynight_bar_lcz: LCZ类型的柱状图
        - draw_multi_scenario_bar: 多个情景的柱状图
        - draw_multi_difference_bar: 多个情景间差值的柱状图
     3.2 竖向柱状图（x轴是情景）：
        - draw_scenario_daynight_bars: 情景的日夜对比柱状图
        - draw_scenario_difference_bars: 情景差值柱状图
     3.3 横向柱状图：
        - plot_ctl_bar_chart: CTL情景的日夜差值横向柱状图
        - plot_scenario_difference_bar_chart: 两个情景之间的日夜差值横向柱状图

## 绘图参数槽位
- scenario_index: 【可选】情景索引，默认值为0，用于指定单个情景
- scenario_index1: 【可选】第一个情景索引，默认值为0，用于差值比较
- scenario_index2: 【可选】第二个情景索引，默认值为1，用于差值比较
- scenario_indices: 【可选】多个情景索引列表，默认值为[0, 1, 2]，用于多情景对比
- scenario_pairs: 【可选】情景对比对列表，默认值为[(1, 0)]，每个元素为(情景索引, 基准情景索引)
- baseline_index: 【可选】基准情景索引，默认值为0，用于横向柱状图的差值比较
- lcz_list: 【可选】LCZ类型列表，默认值为None，表示使用所有LCZ类型
- points: 【可选】经纬度点列表，默认值为[]，每个元素为[经度, 纬度,点位名称]，点位名称可自动生成，如点1、点2等
- periods: 【可选】时间段列表，默认值为["Diurnal", "Nocturnal", "Daily"]，用于LCZ柱状图的日夜对比
- period: 【可选】单个时间段，默认值为"Daily"，用于多情景柱状图
- dn: 【可选】日夜类型，默认值为"Diurnal"，用于多情景差值柱状图
- ymin: 【可选】Y轴最小值，默认值为None，表示自动计算
- ymax: 【可选】Y轴最大值，默认值为None，表示自动计算

# Output Format (JSON 格式)
必须仅输出 JSON 格式，不要有任何 Markdown 代码块标记或解释说明。
{{{{
  "intent": "简短的意图概括（如 VISUALIZE_SPATIAL）",
  "target_agent": "选定的Agent名称 (必须是可用代理列表中的精确名称，或者 null)",
  "slots": {{{{
    "variable": "string or null",
    "scenario": "string or null",
    "unit": "string or null",
    "chart_type": "string or null",
    "scenario_index": "number or null",
    "scenario_index1": "number or null",
    "scenario_index2": "number or null",
    "scenario_indices": "array of numbers or null",
    "scenario_pairs": "array of arrays or null",
    "baseline_index": "number or null",
    "lcz_list": "array of strings or null",
    "points": "array of arrays or null",
    "periods": "array of strings or null",
    "period": "string or null",
    "dn": "string or null",
    "ymin": "number or null",
    "ymax": "number or null"
  }}}},
  "confidence": "0.0-1.0",
  "missing_info": "如果缺少核心信息(如不知道画什么变量)或请求的变量/情景不在可用列表中，请在此追问。如果没有缺失则为 null"
}}}}

# Few-shot Examples (示例)
User: "帮我画一张昨天武汉的地表温度色斑图"
Output:
{{{{
  "intent": "VISUALIZE_SPATIAL",
  "target_agent": "Space Distribution Vision Assistant",
  "slots": {{{{
    "variable": "T2",
    "scenario": null,
    "unit": "℃",
    "chart_type": "contourf"
  }}}},
  "confidence": 0.98,
  "missing_info": null
}}}}

User: "对比一下夏季不同 LCZ 区域的平均温差，画个柱状图"
Output:
{{{{
  "intent": "VISUALIZE_CHART",
  "target_agent": "WRF Statistics Visualizer",
  "slots": {{{{
    "variable": "T2",
    "scenario": null,
    "unit": "℃",
    "chart_type": "bar"
  }}}},
  "confidence": 0.95,
  "missing_info": null
}}}}

User: "绘制2060年情景下的温度分布图"
Output:
{{{{
  "intent": "VISUALIZE_SPATIAL",
  "target_agent": "Space Distribution Vision Assistant",
  "slots": {{{{
    "variable": "T2",
    "scenario": "C60LCZ24",
    "unit": "℃",
    "chart_type": "contourf"
  }}}},
  "confidence": 0.95,
  "missing_info": null
}}}}

# Task
现在请处理以下用户输入：
User Input: {{query}}
"""
    )

# 创建全局的意图识别提示模板变量
intent_prompt = None

# 定义响应生成提示模板
# 此Prompt用于将Agent返回的结果转换为自然语言回答
response_generation_prompt = ChatPromptTemplate.from_template(
    """
# Role
你是一个专业的气象数据分析助手。你的任务是根据 Agent 返回的执行结果,生成清晰、专业的自然语言回答。

# Context
用户原始问题: {user_query}
Agent 执行结果: {agent_result}

# Instructions
1. 如果 Agent 返回的是元数据信息(如变量列表、时间范围、空间范围等),请用清晰的格式呈现这些信息
2. 如果 Agent 返回的是绘图结果,请简要说明图表已生成,并提供关键信息
3. 保持回答简洁、专业,使用中文
4. 如果结果包含技术细节,请用通俗易懂的方式解释
5. 如果 Agent 返回错误或空结果,请礼貌地告知用户

# Response
请生成回答:
"""
)

# 处理用户输入的核心函数
# 此函数模拟Streamlit的输入处理逻辑，包括意图识别、路由和响应生成
def process_user_input(prompt):
    """
    处理用户输入：识别意图、调用代理、生成响应
    核心逻辑：使用LLM进行意图识别，根据意图路由到相应代理或直接生成内容
    """
    global messages, conversation_history, llm, intent_prompt
    # 添加用户消息到历史
    messages.append({"role": "user", "content": prompt})
    conversation_history += f"\nUser: {prompt}"

    # 意图识别过程
    print("正在分析您的意图...")

    # 动态生成意图识别提示模板（包含最新的元数据信息）
    intent_prompt = get_intent_prompt()
    
    # 创建意图识别链：提示模板 + LLM
    chain = intent_prompt | llm
    # 调用LLM进行意图识别
    intent_response = chain.invoke({
    "query": prompt,
    "conversation_history": conversation_history}).content.strip()
    # 记录原始响应日志
    logger.info(f"意图识别原始响应: {intent_response}")
    # 清理响应：移除可能的Markdown代码块标记
    intent_response = re.sub(r'^```json\s*|\s*```$', '', intent_response).strip()
    # 记录清理后响应日志
    logger.info(f"清理后响应: {intent_response}")
    # 解析JSON响应
    intent_output = json.loads(intent_response)
    # 提取意图、槽位、缺失槽位和追问消息
    intents = [intent_output.get("intent", "")] if intent_output.get("intent") else []
    slots = intent_output.get("slots", {})
    agent_name = intent_output.get("target_agent", None)
    missing_slots = intent_output.get("missing_info", {}) if intent_output.get("missing_info") else {}
    follow_up_message = intent_output.get("missing_info", "") if intent_output.get("missing_info") else ""
    # 记录解析输出日志
    logger.info(f"解析意图输出: {intent_output}")

        # 根据意图输出生成响应
    if "out_of_scope" in intents:
        # 如果意图超出范围，返回通用旅行助手介绍
        response = ("抱歉，作为您的 **WRF 数据分析专家**，我的核心能力专注于 NetCDF 数据提取、气压层分析及城市气候可视化。目前我无法处理气象数据分析之外的任务，"
                    "您可以尝试问我：'提取武汉市 T2 变量' 或 '绘制热岛强度图'。")
    elif missing_slots:
        # 如果有缺失槽位，使用追问消息
        response = follow_up_message
        conversation_history += f"\nAssistant: {response}"
    else:
        # 处理有效意图
        responses = []
        routed_agents = []
        print(f'调用agent:{agent_name}')
        # 从代理网络获取代理实例
        agent = agent_network.get_agent(agent_name)
        # 把 LLM 解析出来的槽位(slots)作为参数传给 Agent，让服务端知道具体画什么图
        task_payload = json.dumps(slots, ensure_ascii=False)
        # 如果 agent.ask 支持字典就直接传 slots，如果只支持字符串就传 task_payload
        result = agent.ask(task_payload)

        # 判断是否需要将 Agent 结果喂给 LLM 生成最终回答
        # 对于元数据查询或其他需要自然语言解释的任务,使用 LLM 生成回答
        if agent_name == "Metadata Assistant":
            # 创建响应生成链
            response_chain = response_generation_prompt | llm
            # 调用 LLM 生成自然语言回答
            final_response = response_chain.invoke({
                "user_query": prompt,
                "agent_result": result
            }).content.strip()
            response = final_response
            logger.info(f"LLM生成的最终回答: {response}")
        else:
            # 对于绘图等任务,直接使用 Agent 返回的结果
            response = result

        # 添加助手响应到历史
        messages.append({"role": "assistant", "content": response})
        conversation_history += f"\nAssistant: {response}"
    # 打印最终响应
    print(f"\n🤖 助手回答: {response}")

# 显示代理卡片信息
# 此函数模拟Streamlit的右侧Agent Card，打印代理详情
def display_agent_cards():
    """
    显示所有代理的卡片信息，包括技能、描述、地址和状态
    核心逻辑：遍历代理网络，获取并打印卡片内容
    """
    print("\n🛠️ Agent Cards:")
    for agent_name in agent_network.agents.keys():
        # 获取代理卡片
        agent_card = agent_network.get_agent_card(agent_name)
        agent_url = agent_urls.get(agent_name, "未知地址")  # 获取URL
        print(f"\n--- Agent: {agent_name} ---")
        print(f"技能: {agent_card.skills}")  # 打印技能
        print(f"描述: {agent_card.description}")  # 打印描述
        print(f"地址: {agent_url}")  # 打印地址
        print(f"状态: 在线")  # 固定状态为在线

# 主函数：脚本入口
# 初始化系统并进入交互循环
if __name__ == "__main__":
    # 初始化系统
    initialize_system()
    print("🤖 基于A2A的WRF数据处理助手")
    print("欢迎体验智能对话！输入问题，按回车提交；输入'quit'退出；输入'cards'查看代理卡片。")
    
    # 显示加载的元数据信息
    if wrf_metadata["metadata_loaded"]:
        print(f"\n📊 系统已加载元数据信息：")
        print(f"   - 可用情景数量: {len(wrf_metadata['scenarios'])}")
        print(f"   - 可用变量数量: {len(wrf_metadata['variables'])}")
        print(f"   - 主要变量: {', '.join(wrf_metadata['scenarios'][:10])}{'...' if len(wrf_metadata['scenarios']) > 10 else ''}")
    else:
        print(f"\n⚠️ 元数据加载失败，使用默认配置")
        print(f"   - 默认变量: {', '.join(wrf_metadata['variables'])}")

    # 显示初始代理卡片
    # display_agent_cards()
    # 交互循环：模拟Streamlit的连续输入
    while True:
        # 获取用户输入
        prompt = input("\n请输入您的问题: ").strip()
        if prompt.lower() == 'quit':
            print("感谢使用WRF数据处理助手！再见！")
            break
        elif prompt.lower() == 'cards':
            # display_agent_cards()
            continue
        elif not prompt:
            continue
        else:
            # 处理输入
            process_user_input(prompt)

    # 脚本结束时打印页脚信息
    print("\n---")