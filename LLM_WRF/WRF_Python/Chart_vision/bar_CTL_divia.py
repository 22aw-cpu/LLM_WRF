import os
import sys
# 将项目根目录添加到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from WRF_Python.CommanFunction import bar_chart
from config import config
config = config.Config()

'''
绘制CTL情景的日夜差值横向柱状图
'''

def plot_ctl_bar_chart(scenario_index, variable, unit):
    """
    绘制CTL情景的日夜差值横向柱状图
    
    Args:
        scenario_index: 情景索引
        variable: 变量名（如'T2'）
        unit: 单位（如'℃'）
    """
    # 从config中获取情景信息
    scenario_dir = config.wrf_scenarios[scenario_index]
    scenario_name = config.name_scenario[scenario_index]
    
    # 定义日夜
    daynight = ['Diurnal', 'Nocturnal']
    
    # 获取日间和夜间的LCZ数据
    temp_lczs_day = bar_chart.dictionaries_Scenario(scenario_dir, daynight[0], variable)
    temp_lczs_night = bar_chart.dictionaries_Scenario(scenario_dir, daynight[1], variable)
    
    # 计算每个LCZ的平均值
    for key, tem in temp_lczs_day.items():
        avg = sum(temp_lczs_day[key]) / len(temp_lczs_day[key])
        temp_lczs_day[key] = round(avg, 2)
    
    for key, tem in temp_lczs_night.items():
        avg = sum(temp_lczs_night[key]) / len(temp_lczs_night[key])
        temp_lczs_night[key] = round(avg, 2)
    
    # 计算整体平均值
    avg_day = round(sum(temp_lczs_day.values()) / len(temp_lczs_day.values()), 2)
    avg_night = round(sum(temp_lczs_night.values()) / len(temp_lczs_night.values()), 2)
    
    print(f"{scenario_name} 情景 {variable} 数据:")
    print("日间LCZ平均值:", temp_lczs_day)
    print('-' * 21)
    print(f'日间整体平均值: {avg_day}')
    print('-' * 21)
    print(f'夜间整体平均值: {avg_night}')
    
    # 计算每个LCZ相对于整体平均值的偏差
    for key, tem in temp_lczs_day.items():
        temp_lczs_day[key] = round((temp_lczs_day[key] - avg_day), 2)
    
    for key, tem in temp_lczs_night.items():
        temp_lczs_night[key] = round((temp_lczs_night[key] - avg_night), 2)
    
    print("日间偏差:", temp_lczs_day)
    print("夜间偏差:", temp_lczs_night)
    
    # 创建输出目录
    dir_output = os.path.join(config.pic_put_path, f'bar_chart/{variable}')
    os.makedirs(dir_output, exist_ok=True)
    
    # 构建标题和输出路径
    title_line = f'Average {variable} in {scenario_name}'
    output_path = fr'{dir_output}\{title_line.replace(' ', '_')}.png'
    ylabel = fr'{variable}  [{unit}]'
    
    # 计算 X 轴范围
    # 收集所有偏离值
    all_deviations = list(temp_lczs_day.values()) + list(temp_lczs_night.values())
    # 计算最大绝对值
    max_abs_deviation = max(abs(val) for val in all_deviations)
    # 加上5%的边距
    buffer = max_abs_deviation * 0.05
    # 设置对称的范围
    min_val = - (max_abs_deviation + buffer)
    max_val = max_abs_deviation + buffer
    # 动态保留小数位数
    # 绝对值 < 1，保留两位小数
    # 大于 1 小于 100，保留一位小数
    # 大于 100，保留整数
    abs_max = max(abs(min_val), abs(max_val))
    if abs_max < 1:
        min_val = round(min_val, 2)
        max_val = round(max_val, 2)
    elif abs_max < 100:
        min_val = round(min_val, 1)
        max_val = round(max_val, 1)
    else:
        min_val = round(min_val)
        max_val = round(max_val)
    
    # 绘制横向柱状图
    bar_chart.draw_HorizontalBar_chart(temp_lczs_day, temp_lczs_night, title_line, ylabel, 
                                      min_val=min_val, max_val=max_val, outpath=output_path)
    print(f"已经保存到 {output_path}")



if __name__ == '__main__':
    # 示例：绘制CTL情景的T2变量柱状图
    print("绘制CTL情景的柱状图...")
    variables = ['T2', 'HFX', 'LH', 'SHG', 'ACHFX', 'GRDFLX', 'EP_PV_URB3D']
    
    # 绘制CTL情景（索引0）的T2变量
    variable = variables[1]
    plot_ctl_bar_chart(0, variable, '℃')
    