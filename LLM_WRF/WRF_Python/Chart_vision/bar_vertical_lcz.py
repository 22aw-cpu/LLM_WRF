import os
import sys
# 将项目根目录添加到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from WRF_Python.CommanFunction import bar_chart
from config.config import Config

'''
城市和气候同时变化
绘制柱状图：区分日夜，一个图中多个柱状
'''

def draw_multi_difference_bar(scenario_pairs, choose_var, unit, dn='Diurnal', ymin=None, ymax=None, output_dir=None):
    """
    绘制多个情景间差值的柱状图
    参数:
        scenario_pairs (list): 情景对列表，每个元素是一个元组 (scenario_index1, scenario_index0)，表示 scenario1 - scenario0
        choose_var (str): 变量名
        dn (str): 时间段，'Diurnal'（日间）、'Nocturnal'（夜间）或 'Daily'（全天）
        ymin (float): y轴最小值，为None时自动计算
        ymax (float): y轴最大值，为None时自动计算
        output_dir (str): 输出目录，默认为config中设置的路径
    """
    # 加载配置
    config = Config()
    time_scenario = config.wrf_scenarios
    name_scenario = config.name_scenario
    
    # 确定单位
    if choose_var == 'T2':
        unit = '℃'
    
    # 计算差值
    data_dicts = []
    labels = []
    all_values = []  # 用于存储所有差值，以便计算y轴范围
    
    for scenario_pair in scenario_pairs:
        if len(scenario_pair) != 2:
            continue
        
        idx1, idx0 = scenario_pair
        if 0 <= idx1 < len(time_scenario) and 0 <= idx0 < len(time_scenario):
            scenario_1 = time_scenario[idx1]
            scenario_0 = time_scenario[idx0]
            label_1 = name_scenario[idx1]
            label_0 = name_scenario[idx0]
            
            # 获取情景数据
            temp_lczs_1 = bar_chart.dictionaries_Scenario(scenario_1, dn, choose_var)
            temp_lczs_0 = bar_chart.dictionaries_Scenario(scenario_0, dn, choose_var)
            
            # 计算差值
            difference = bar_chart.difference_dict(temp_lczs_1, temp_lczs_0)
            data_dicts.append(difference)
            labels.append(f'{label_1} - {label_0}')
            
            # 收集所有差值，用于计算y轴范围
            for value in difference.values():
                all_values.append(value)
    
    # 限制最多5组数据
    data_dicts = data_dicts[:5]
    labels = labels[:5]
    
    if not data_dicts:
        print("No valid scenario pairs provided")
        return
    
    # 自动计算y轴范围
    if ymin is None or ymax is None:
        if all_values:
            min_val = min(all_values)
            max_val = max(all_values)
            
            ymin = min_val - min_val*0.02
            ymax = max_val + max_val*0.02
        else:
            # 如果没有数据，使用默认值
            ymin = 0
            ymax = 1.8
    
    # 生成标题和输出路径
    title_line = f'{dn} Δ{choose_var} '
    ylabel = fr'Δ{choose_var}  [{unit}]'
    
    # 构建输出路径
    if output_dir is None:
        output_dir = os.path.join(config.pic_put_path, 'bar_chart', 'multi_difference')
    
    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, f'{title_line}under global warming and urban development.svg')
    
    # 绘制图表
    bar_chart.draw_mut_bar_chart(data_dicts, labels, title_line, ylabel, ymin, ymax, output_path)

def draw_scenario_daynight_bar_lcz(scenario_index, choose_var,unit, periods=['Diurnal', 'Nocturnal', 'Daily'], ymin=None, ymax=None, output_dir=None):
    """
    绘制一个情景下日间、夜间和全天平均值的对比柱状图
    参数:
        scenario_index (int): 情景索引
        choose_var (str): 变量名
        periods (list): 要显示的时间段，可选值：'Diurnal'（日间）、'Nocturnal'（夜间）、'Daily'（全天）
        ymin (float): y轴最小值，为None时自动计算
        ymax (float): y轴最大值，为None时自动计算
        output_dir (str): 输出目录，默认为config中设置的路径
    """
    # 加载配置
    config = Config()
    time_scenario = config.wrf_scenarios
    name_scenario = config.name_scenario
    
    if 0 <= scenario_index < len(time_scenario):
        scenario = time_scenario[scenario_index]
        scenario_name = name_scenario[scenario_index]
    else:
        print("Invalid scenario index")
        return
    
    # 计算各时间段的数据
    data_dicts = []
    labels = []
    all_values = []  # 用于存储所有值，以便计算y轴范围
    
    # 验证并处理时间段参数
    valid_periods = []
    for period in periods:
        if period in ['Diurnal', 'Nocturnal', 'Daily']:
            valid_periods.append(period)
    
    if not valid_periods:
        print("No valid periods provided")
        return
    
    # 限制最多3个时间段
    valid_periods = valid_periods[:3]
    
    # 首先获取所有LCZ类别
    all_lcz_categories = set()
    temp_data = []
    
    for period in valid_periods:
        # 获取情景数据
        temp_lczs = bar_chart.dictionaries_Scenario(scenario, period, choose_var)
        print(temp_lczs.keys())
        # 计算每个LCZ类别的平均值
        avg_lczs = {}
        for key, vals in temp_lczs.items():
            if vals:
                avg_lczs[key] = sum(vals) / len(vals)
            else:
                avg_lczs[key] = 0
        temp_data.append((avg_lczs, period))
        # 收集所有LCZ类别
        all_lcz_categories.update(avg_lczs.keys())
    
    # 确保所有时间段使用相同的LCZ类别
    sorted_lcz_categories = sorted(all_lcz_categories)
    
    for avg_lczs, period in temp_data:
        # 填充缺失的LCZ类别
        complete_lczs = {}
        for lcz in sorted_lcz_categories:
            complete_lczs[lcz] = avg_lczs.get(lcz, 0)
        data_dicts.append(complete_lczs)
        labels.append(period)
        
        # 收集所有值，用于计算y轴范围
        for value in complete_lczs.values():
            all_values.append(value)
    
    # 自动计算y轴范围
    if ymin is None or ymax is None:
        if all_values:
            min_val = min(all_values)
            max_val = max(all_values)
            
            ymin = min_val - min_val*0.02
            ymax = max_val + max_val*0.02
            print(f'自动计算y轴范围为{ymin}到{ymax}')
        else:
            # 如果没有数据，使用默认值
            ymin = 0
            ymax = 40
    
    # 生成标题和输出路径
    title_line = f'{scenario_name} {choose_var} ' 
    ylabel = fr'{choose_var}  [{unit}]'
    
    # 构建输出路径
    if output_dir is None:
        output_dir = os.path.join(config.pic_put_path, 'bar_chart', 'scenario_daynight')
    
    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, f'{title_line}comparison.png')
    
    # 绘制图表
    bar_chart.draw_mut_bar_chart(data_dicts, labels, title_line, ylabel, ymax,ymin, output_path)

def draw_multi_scenario_bar(scenario_indices, choose_var, unit, period='Daily', ymin=None, ymax=None, output_dir=None):
    """
    绘制多个情景在同一时间段下的LCZ平均值对比柱状图
    参数:
        scenario_indices (list): 情景索引列表，最多5个
        choose_var (str): 变量名
        period (str): 时间段，可选值：'Diurnal'（日间）、'Nocturnal'（夜间）、'Daily'（全天）
        ymin (float): y轴最小值，为None时自动计算
        ymax (float): y轴最大值，为None时自动计算
        output_dir (str): 输出目录，默认为config中设置的路径
    """
    # 加载配置
    config = Config()
    time_scenario = config.wrf_scenarios
    name_scenario = config.name_scenario
    
    # 验证时间段参数
    if period not in ['Diurnal', 'Nocturnal', 'Daily']:
        print("Invalid period. Must be one of: Diurnal, Nocturnal, Daily")
        return
    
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
    
    # 限制最多5个情景
    valid_scenarios = valid_scenarios[:5]
    valid_scenario_names = valid_scenario_names[:5]
    
    # 计算各情景的数据
    data_dicts = []
    labels = []
    all_values = []  # 用于存储所有值，以便计算y轴范围
    
    # 首先获取所有LCZ类别
    all_lcz_categories = set()
    temp_data = []
    
    for scenario, scenario_name in zip(valid_scenarios, valid_scenario_names):
        # 获取情景数据
        temp_lczs = bar_chart.dictionaries_Scenario(scenario, period, choose_var)
        print(f'{scenario_name} LCZ keys:', temp_lczs.keys())
        # 计算每个LCZ类别的平均值
        avg_lczs = {}
        for key, vals in temp_lczs.items():
            if vals:
                avg_lczs[key] = sum(vals) / len(vals)
            else:
                avg_lczs[key] = 0
        temp_data.append((avg_lczs, scenario_name))
        # 收集所有LCZ类别
        all_lcz_categories.update(avg_lczs.keys())
    
    # 确保所有情景使用相同的LCZ类别
    sorted_lcz_categories = sorted(all_lcz_categories)
    
    for avg_lczs, scenario_name in temp_data:
        # 填充缺失的LCZ类别
        complete_lczs = {}
        for lcz in sorted_lcz_categories:
            complete_lczs[lcz] = avg_lczs.get(lcz, 0)
        data_dicts.append(complete_lczs)
        labels.append(scenario_name)
        
        # 收集所有值，用于计算y轴范围
        for value in complete_lczs.values():
            all_values.append(value)
    
    # 自动计算y轴范围
    if ymin is None or ymax is None:
        if all_values:
            min_val = min(all_values)
            max_val = max(all_values)
            
            ymin = min_val - min_val*0.02
            ymax = max_val + max_val*0.02
        else:
            # 如果没有数据，使用默认值
            ymin = 0
            ymax = 40
    
    # 生成标题和输出路径
    title_line = f'{period} {choose_var} Comparison'
    ylabel = fr'{choose_var}  [{unit}]'
    
    # 构建输出路径
    if output_dir is None:
        output_dir = os.path.join(config.pic_put_path, 'bar_chart', 'multi_scenario')
    
    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, f'{title_line}.png')
    
    # 绘制图表
    bar_chart.draw_mut_bar_chart(data_dicts, labels, title_line, ylabel,  ymax, ymin,output_path)

if __name__ == "__main__":
    
    # 示例2：绘制一个情景下的日间、夜间和全天平均值对比
    scenario_index = 0  # 情景索引,Diurnal,Diurnal
    periods = ['Diurnal', 'Nocturnal']  # 要显示的时间段
    choose_var = 'T2'  # 选择变量
    unit = '°C'  # 单位
    ymin = None  # y轴最小值，设置为None时自动计算
    ymax = None  # y轴最大值，设置为None时自动计算
    
    # 调用函数绘制图表
    # draw_scenario_daynight_bar(scenario_index, choose_var, unit, periods, ymax, ymin)
    
    # 示例3：绘制多个情景在同一时间段下的对比
    scenario_indices = [0, 1, 2,3,4]  # 情景索引列表
    period = 'Daily'  # 时间段
    draw_multi_scenario_bar(scenario_indices, choose_var, unit, period, ymin, ymax)
    # 绘制多情景对比柱状图

    # draw_multi_difference_bar([(1,0)], choose_var, unit, 'Nocturnal', ymax, ymin)