# WRF 数据处理助手 (WRF Insight Assistant)

基于 A2A (Agent-to-Agent) 框架的 WRF 气象数据智能处理与可视化系统。

## 项目简介

WRF 数据处理助手是一个专为气象研究人员和相关专业人士设计的智能系统，能够处理 WRF 模型输出数据，提供空间分布可视化、统计分析图表和元数据查询等功能。

## 功能特点

- **空间分布可视化**：绘制气象要素的空间分布图，如色斑图、热力图等
- **统计图表分析**：生成时间序列折线图、多情景对比柱状图等
- **元数据查询**：获取 WRF 文件的变量信息、时间范围等
- **智能意图识别**：通过大语言模型理解用户指令，自动选择合适的代理执行任务
- **模块化设计**：采用策略模式和代理网络架构，易于扩展和维护
- **LCZ 分析**：支持局部气候区 (Local Climate Zone) 相关的分析和可视化

## 系统架构

项目采用 A2A 框架构建，包含以下核心组件：

1. **代理网络 (Agent Network)**：管理多个专业代理
2. **意图识别**：分析用户指令，提取参数，选择合适的代理
3. **代理执行**：各专业代理执行具体任务
4. **策略模式**：不同图表类型采用不同的绘制策略

### 代理列表

- **Space Distribution Vision Assistant**：空间分布视觉专家，处理带地理底图的二维空间分布图
- **WRF Statistics Visualizer**：统计图表专家，处理不带地理底图的统计分析图
- **Metadata Assistant**：元数据查询专家，查询文件信息

## 安装步骤

### 1. 克隆项目
```bash
git clone https://github.com/your-username/wrf-insight-assistant.git
cd wrf-insight-assistant
```

### 2. 安装依赖
```bash
# 使用 conda 创建环境
conda create -n wrf-assistant python=3.12
conda activate wrf-assistant

# 安装依赖
pip install -r requirements.txt
```

### 3. 配置文件

1. **环境变量配置**：
   - 在项目根目录创建 `.env` 文件
   - 填入以下内容：
   ```
   # 大模型API配置
   API_KEY=your-api-key
   API_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
   MODEL_NAME=qwen-turbo
   ```

2. **WRF 数据配置**：
   - 修改 `config/config.py` 文件中的 `domain_index` 和 `name_scenario` 等配置
   - 将 WRF 数据放入 `example_data` 目录，按情景创建子目录

## 使用方法

### 启动代理服务器
在不同的终端窗口中启动各个代理：

1. **空间分布视觉代理**：
```bash
python -m a2a_server.distribution_agent
```

2. **统计图表代理**：
```bash
python -m a2a_server.statistical_agent
```

3. **元数据代理**：
```bash
python -m a2a_server.metadata_agent
```

### 运行主程序
```bash
python main.py
```

### 示例指令

- **绘制空间分布图**：`帮我画一张武汉的地表温度空间分布图`
- **绘制折线图**：`绘制第0个情景的温度时间序列折线图`
- **绘制柱状图**：`对比不同 LCZ 区域的平均温差，画个柱状图`
- **查询元数据**：`查询可用的变量列表`

## 项目结构

```
LLM_WRF/
├── WRF_Python/           # WRF 数据处理和可视化核心代码
│   ├── Bias_Vision/       # 偏差可视化
│   ├── Caculate/          # 计算模块（如 WBGT 指数）
│   ├── Chart_vision/      # 图表绘制模块
│   ├── Check/             # 检查模块
│   ├── Color/             # 颜色配置
│   ├── CommanFunction/    # 常用功能
│   ├── CoordinateProcess/ # 坐标处理
│   ├── Distribution_var/  # 变量分布
│   ├── Domain/            # 域处理
│   ├── DrivenClimateData/ # 驱动气候数据
│   ├── EXCEL_PROCESS/     # Excel 处理
│   ├── Excel_Extract/     # Excel 提取
│   ├── Land/              # 土地利用相关
│   ├── MAP_LCZ_NC/        # LCZ 地图处理
│   ├── Map_Vision_Variable/ # 空间分布可视化
│   ├── Others/            # 其他功能
│   ├── Statistics/        # 统计分析
│   ├── Study_Area/        # 研究区域
│   ├── Vision_ExcelTable/ # Excel 表格可视化
│   ├── WRFOUT_Excel/      # WRF 输出到 Excel
│   ├── sunrise/           # 日出日落计算
│   ├── utills/            # 工具函数
│   └── WRFOUT_metadata.py # WRF 元数据处理
├── a2a_server/            # A2A 代理服务器
│   ├── strategies/        # 图表绘制策略
│   ├── distribution_agent.py # 空间分布视觉代理
│   ├── metadata_agent.py  # 元数据代理
│   └── statistical_agent.py # 统计图表代理
├── config/                # 配置文件
├── example_data/          # 示例数据
├── output/                # 输出文件
├── main.py                # 主程序
├── requirements.txt       # 依赖文件
├── README.md              # 项目说明
└── LICENSE                # 许可证
```

## 代理说明

### Space Distribution Vision Assistant
- **技能**：`plot_space_distribution`
- **描述**：绘制特定气象要素在指定情景下的空间分布图
- **示例**：`帮我画一张昨天下午两点武汉的地表温度分布图`

### WRF Statistics Visualizer
- **技能**：`plot_trend_chart`、`plot_comparison_bar`
- **描述**：绘制时间序列趋势图和多工况对比柱状图
- **示例**：`对比武汉 2024 年与 2060 年夏季典型日的温度变化折线图`

### Metadata Assistant
- **技能**：`get_info`
- **描述**：获取 WRF 数据基础信息
- **示例**：`查询可用的变量列表`

## 支持的图表类型

### 空间分布图
- `contourf`：色斑图
- <img width="1158" height="1634" alt="(a)_CR_CTL" src="https://github.com/user-attachments/assets/b1f56f32-ea16-4e69-a78e-15025c3c9146" />


### 折线图
- `line_hours`：时间序列折线图
- `line_hours_diff`：时间序列差值折线图
- `plot_point_hourly_line`：经纬度点时间序列折线图
- `plot_point_hourly_line_diff`：经纬度点时间序列差值折线图
- <img width="747" height="679" alt="image" src="https://github.com/user-attachments/assets/aed4a338-403d-4ebb-a00a-8a33aed00811" />



### 柱状图
- **竖向柱状图（x轴是LCZ类型）**：
  - `draw_scenario_daynight_bar_lcz`：LCZ类型的柱状图
  - `draw_multi_scenario_bar`：多个情景的柱状图
  - `draw_multi_difference_bar`：多个情景间差值的柱状图
- **竖向柱状图（x轴是情景）**：
  - `draw_scenario_daynight_bars`：情景的日夜对比柱状图
  - `draw_scenario_difference_bars`：情景差值柱状图
  - <img width="465" height="386" alt="image" src="https://github.com/user-attachments/assets/13f139c3-0879-47e4-b62a-79001bdaf20b" />

  - 
- **横向柱状图**：
  - `plot_ctl_bar_chart`：CTL情景的日夜差值横向柱状图
  - `plot_scenario_difference_bar_chart`：两个情景之间的日夜差值横向柱状图
  - <img width="551" height="352" alt="image" src="https://github.com/user-attachments/assets/898fb804-7545-4b2a-b41d-71187058c704" />


## 技术栈

- **核心语言**：Python 3.12
- **数据处理**：NumPy, Pandas, NetCDF4, xarray
- **可视化**：Matplotlib, Cartopy
- **Web 框架**：FastAPI, Uvicorn
- **大语言模型**：LangChain, 通义千问 API
- **其他**：python-dotenv, requests

## 贡献指南

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 许可证

本项目采用 MIT 许可证 - 详情见 [LICENSE](LICENSE) 文件

## 联系方式

- 项目维护者：SJ Peng
- 邮箱：7023aw@gmail.com
