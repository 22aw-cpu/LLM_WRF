import os
import sys
# 将项目根目录添加到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from WRF_Python.CommanFunction import bar_chart
from config.config import Config

# 初始化配置
config = Config()

def plot_scenario_difference_bar_chart(baseline_index, scenario_index, variable, unit):
    """
    绘制两个情景之间的日夜差值横向柱状图
    
    参数:
        baseline_index: 基准情景的索引（在config.wrf_scenarios中的位置）
        scenario_index: 比较情景的索引（在config.wrf_scenarios中的位置）
        variable: 要分析的变量名
    """
    # 从config中获取情景信息
    baseline_dir = config.wrf_scenarios[baseline_index]
    scenario_dir = config.wrf_scenarios[scenario_index]
    baseline_name = config.name_scenario[baseline_index]
    scenario_name = config.name_scenario[scenario_index] 
    
    # 定义日夜
    daynight = ['Diurnal', 'Nocturnal']
    
    # 计算日间差值
    # baseline是基准情景
    temp_lczs_day0 = bar_chart.dictionaries_Scenario(baseline_dir, daynight[0], variable)
    # 比较情景的日间
    temp_lczs_day1 = bar_chart.dictionaries_Scenario(scenario_dir, daynight[0], variable)
    # 计算情景日间的差值（情景1 - 基准）
    difference_1 = bar_chart.difference_dict(temp_lczs_day1, temp_lczs_day0)
    avg_day = round(sum(difference_1.values()) / len(difference_1.values()), 2)
    print('*' * 21)
    print(f'日间平均值：{avg_day}')
    # 计算每个LCZ相对于平均值的偏差
    for key, tem in difference_1.items():
        difference_1[key] = round((difference_1[key] - avg_day), 2)
    
    # 计算夜间差值
    temp_lczs_night0 = bar_chart.dictionaries_Scenario(baseline_dir, daynight[1], variable)
    temp_lczs_night1 = bar_chart.dictionaries_Scenario(scenario_dir, daynight[1], variable)
    difference_2 = bar_chart.difference_dict(temp_lczs_night1, temp_lczs_night0)
    avg_night = round(sum(difference_2.values()) / len(difference_2.values()), 2)
    print('*' * 21)
    print(f'夜间平均值：{avg_night}')
    # 计算每个LCZ相对于平均值的偏差
    for key, tem in difference_2.items():
        difference_2[key] = round((difference_2[key] - avg_night), 2)
    
    # 创建输出目录
    dir_output = os.path.join(config.pic_put_path, f'bar_chart/difference/{variable}')
    os.makedirs(dir_output, exist_ok=True)
    
    # 构建标题和输出路径
    title_line = f'Δ{variable} between {baseline_name} and {scenario_name}'
    output_path = fr'{dir_output}\{title_line.replace(" ", "_")}.png'
    ylabel = fr'Δ{variable}  [{unit}]'
    
    # 计算 X 轴范围
    # 收集所有偏离值
    all_deviations = list(difference_1.values()) + list(difference_2.values())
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
    bar_chart.draw_HorizontalBar_chart(difference_1, difference_2, title_line, ylabel, 
                                      min_val=min_val, max_val=max_val, outpath=output_path)
    print(f"已经保存到 {output_path}")


if __name__ == "__main__":
    # 示例：绘制CTL与GW情景的T2变量差值
    plot_scenario_difference_bar_chart(0, 1, 'T2', '℃')
    # 示例：绘制CTL与U_EP情景的HFX变量差值
    # plot_scenario_difference_bar_chart(0, 2, 'HFX')