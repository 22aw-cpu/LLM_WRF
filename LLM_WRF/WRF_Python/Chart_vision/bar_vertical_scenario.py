import os
import sys
import numpy as np
import matplotlib.pyplot as plt
# 将项目根目录添加到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from WRF_Python.CommanFunction import bar_chart
from config.config import Config

'''
绘制竖形柱状图：x轴是不同的情景，与LCZ类型无关
功能1：每个情景显示夜间、日间、全天平均值
功能2：每个情景显示与另一个情景的差值
'''

def draw_scenario_bar_chart(data_dicts, labels, title, ylabel, ymin, ymax, output_path):
    """
    绘制情景对比柱状图
    参数:
        data_dicts (list): 包含多个数据字典的列表，每个字典键为情景名称，值为对应值
        labels (list): 对应每个数据字典的标签
        title (str): 图表标题
        ylabel (str): y轴标签
        ymin (float): y轴最小值
        ymax (float): y轴最大值
        output_path (str): 输出路径
    """
    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 12
    plt.rcParams['font.weight'] = 'bold'

    # 提取情景名称作为x轴类别
    categories = list(data_dicts[0].keys())
    sorted_categories = sorted(categories)
    x_indexes = np.arange(len(sorted_categories))

    # 准备数据
    data_lists = []
    for data_dict in data_dicts:
        data_list = [data_dict[cat] for cat in sorted_categories]
        data_lists.append(data_list)

    # 创建柱状图
    num_groups = len(data_dicts)
    bar_width = 0.8 / num_groups  # 根据组数动态调整柱宽
    plt.figure(figsize=(10, 7))  # 可以调整图形大小

    # 颜色列表
    colors = ['#77933c', '#31859c', '#c0504d', '#a58ab3', '#f79646']

    # 绘制每组数据
    for i, (data_list, label) in enumerate(zip(data_lists, labels)):
        # 计算每个柱子的位置
        x_positions = x_indexes + (i - (num_groups - 1) / 2) * bar_width
        plt.bar(x_positions, data_list, width=bar_width, label=label, color=colors[i % len(colors)])

    # 设置x轴标签
    plt.xticks(x_indexes, sorted_categories, rotation=45, ha='right')

    # 设置y轴范围
    plt.ylim(ymin, ymax)

    # 添加标题和标签
    plt.title(title, fontweight='bold')
    plt.ylabel(ylabel, fontweight='bold')
    plt.xlabel('Scenario', fontweight='bold')

    # 添加图例
    plt.legend()

    # 调整布局
    plt.tight_layout()

    # 保存图表
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()

def draw_scenario_daynight_bars(scenario_indices, choose_var, unit, ymin=None, ymax=None, output_dir=None):
    """
    绘制多个情景的夜间、日间、全天平均值对比柱状图
    参数:
        scenario_indices (list): 情景索引列表
        choose_var (str): 变量名
        unit (str): 单位
        ymin (float): y轴最小值，为None时自动计算
        ymax (float): y轴最大值，为None时自动计算
        output_dir (str): 输出目录，默认为config中设置的路径
    """
    # 加载配置
    config = Config()
    time_scenario = config.wrf_scenarios
    name_scenario = config.name_scenario
    
    # 验证情景索引
    valid_scenarios = []
    valid_scenario_names = []
    for idx in scenario_indices:
        if 0 <= idx < len(time_scenario):
            valid_scenarios.append(time_scenario[idx])
            valid_scenario_names.append(name_scenario[idx])
        else:
            print(f"Invalid scenario index: {idx}")
    
    if len(valid_scenarios) == 0:
        print("No valid scenarios provided")
        return
    
    # 时间段
    periods = ['Diurnal', 'Nocturnal', 'Daily']
    
    # 计算各情景各时间段的数据
    data_dicts = []
    labels = []
    all_values = []  # 用于存储所有值，以便计算y轴范围
    
    # 初始化每个时间段的数据字典
    period_data = {period: {} for period in periods}
    
    for scenario, scenario_name in zip(valid_scenarios, valid_scenario_names):
        for period in periods:
            # 获取情景数据
            temp_lczs = bar_chart.dictionaries_Scenario(scenario, period, choose_var)
            # 计算所有LCZ的平均值
            if temp_lczs:
                all_temps = []
                for vals in temp_lczs.values():
                    all_temps.extend(vals)
                avg_temp = sum(all_temps) / len(all_temps) if all_temps else 0
            else:
                avg_temp = 0
            
            # 存储数据
            period_data[period][scenario_name] = avg_temp
            all_values.append(avg_temp)
    
    # 转换为绘制函数所需的格式
    for period in periods:
        data_dicts.append(period_data[period])
        labels.append(period)
    
    # 自动计算y轴范围
    if ymin is None or ymax is None:
        if all_values:
            min_val = min(all_values)
            max_val = max(all_values)
            # 添加5%的边距
            ymin = min_val - min_val*0.02
            ymax = max_val + max_val*0.02
        else:
            # 如果没有数据，使用默认值
            ymin = 0
            ymax = 40
    
    # 生成标题和输出路径
    title_line = f'{choose_var} Day Night Daily Comparison'
    ylabel = fr'{choose_var}  [{unit}]'
    
    # 构建输出路径
    if output_dir is None:
        output_dir = os.path.join(config.pic_put_path, 'bar_chart', 'scenario_daynight')
    
    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, f'{title_line}.png')
    
    # 绘制图表
    draw_scenario_bar_chart(data_dicts, labels, title_line, ylabel, ymin, ymax, output_path)

def draw_scenario_difference_bars(scenario_pairs, choose_var, unit, ymin=None, ymax=None, output_dir=None):
    """
    绘制多个情景与基准情景的差值对比柱状图
    参数:
        scenario_pairs (list): 情景对列表，每个元素是一个元组 (scenario_index, base_scenario_index)，表示 scenario - base_scenario
        choose_var (str): 变量名
        unit (str): 单位
        ymin (float): y轴最小值，为None时自动计算
        ymax (float): y轴最大值，为None时自动计算
        output_dir (str): 输出目录，默认为config中设置的路径
    """
    # 加载配置
    config = Config()
    time_scenario = config.wrf_scenarios
    name_scenario = config.name_scenario
    
    # 时间段
    periods = ['Diurnal', 'Nocturnal', 'Daily']
    
    # 计算各情景对各时间段的差值
    data_dicts = []
    labels = []
    all_values = []  # 用于存储所有差值，以便计算y轴范围
    
    # 初始化每个时间段的数据字典
    period_data = {period: {} for period in periods}
    
    for scenario_pair in scenario_pairs:
        if len(scenario_pair) != 2:
            continue
        
        idx, base_idx = scenario_pair
        if 0 <= idx < len(time_scenario) and 0 <= base_idx < len(time_scenario):
            scenario = time_scenario[idx]
            base_scenario = time_scenario[base_idx]
            scenario_name = name_scenario[idx]
            base_scenario_name = name_scenario[base_idx]
            pair_name = f"{scenario_name}-{base_scenario_name}"
            
            for period in periods:
                # 获取情景数据
                temp_lczs = bar_chart.dictionaries_Scenario(scenario, period, choose_var)
                base_temp_lczs = bar_chart.dictionaries_Scenario(base_scenario, period, choose_var)
                
                # 计算所有LCZ的平均值
                def calculate_avg(temps):
                    if temps:
                        all_temps = []
                        for vals in temps.values():
                            all_temps.extend(vals)
                        return sum(all_temps) / len(all_temps) if all_temps else 0
                    else:
                        return 0
                
                avg_temp = calculate_avg(temp_lczs)
                base_avg_temp = calculate_avg(base_temp_lczs)
                difference = avg_temp - base_avg_temp
                
                # 存储数据
                period_data[period][pair_name] = difference
                all_values.append(difference)
    
    # 转换为绘制函数所需的格式
    for period in periods:
        data_dicts.append(period_data[period])
        labels.append(period)
    
    # 自动计算y轴范围
    if ymin is None or ymax is None:
        if all_values:
            min_val = min(all_values)
            max_val = max(all_values)
            
            ymin = min_val - min_val*0.02
            ymax = max_val + max_val*0.02
        else:
            # 如果没有数据，使用默认值
            ymin = -2
            ymax = 2
    
    # 生成标题和输出路径
    title_line = f'{choose_var} Difference Comparison'
    ylabel = fr'Δ{choose_var}  [{unit}]'
    
    # 构建输出路径
    if output_dir is None:
        output_dir = os.path.join(config.pic_put_path, 'bar_chart', 'scenario_difference')
    
    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, f'{title_line}.png')
    
    # 绘制图表
    draw_scenario_bar_chart(data_dicts, labels, title_line, ylabel, ymin, ymax, output_path)

if __name__ == "__main__":
    # 示例1：绘制多个情景的夜间、日间、全天平均值对比
    scenario_indices = [0, 1, 2,3,4]  # 情景索引列表
    choose_var = 'T2'  # 选择变量
    unit = '°C'  # 单位
    ymin = None  # y轴最小值，设置为None时自动计算
    ymax = None  # y轴最大值，设置为None时自动计算
    
    # 调用函数绘制图表
    # draw_scenario_daynight_bars(scenario_indices, choose_var, unit, ymin, ymax)
    
    # 示例2：绘制多个情景与基准情景的差值对比
    scenario_pairs = [(1, 0), (2, 0), (3, 0)]  # 情景对列表，(scenario, base_scenario)
    draw_scenario_difference_bars(scenario_pairs, choose_var, unit, ymin, ymax)
