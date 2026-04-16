from datetime import datetime, timedelta
import numpy as np
import pandas as pd
from netCDF4 import Dataset
import geopandas as gpd
from Color import LCZ_Color
from CommanFunction import extract_var
from CommanFunction import Wuhan_Points
from shapely.geometry import Point
import matplotlib.pyplot as plt
import statistics

#绘制柱状图
choose='T2' # WBGT,wind_speed,solar_rad,T2,RH

# 需要用到time_scenario的地方都需要循环
# time_scenario= "2024_History",'C60LCZ24','C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast','C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV'
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_fast','C60LCZ60_nature',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']

# 这个函数将每个情景的数据提取到字典中
def dictionaries_Scenario(time_scenario):
    '''
    目的：计算不同LCZ的每天气温的平均的值，将所有数据分类到LCZ就行
    :param time_scenario:
    :return:
    '''
    # 运行前需要输入： 处理起止时间,日出时间6点，日落19点
    starttime = "2024-07-28_00"
    starttime = datetime.strptime(starttime, "%Y-%m-%d_%H")
    endtime = "2024-08-07_00"
    endtime = datetime.strptime(endtime, "%Y-%m-%d_%H")
    current_time = starttime

    # 定义时间步长（例如每小时）
    time_step = timedelta(hours=1)

    filepath = f"E:\\WRF\\WRFOUT\\{time_scenario}"
    value_to_coords = Wuhan_Points.points_LCZ_landuse(time_scenario, 31, 40)
    # 现在需要多几个字典，分别存放不同情景下的 变量数据
    lcz_temperatures = {}
    while current_time <= endtime:
        # 提取当前小时
        Processing = current_time.strftime("%Y-%m-%d_%H_00_00")
        wrfpath = f"{filepath}\wrfout_d03_{Processing}"
        nc_file = Dataset(wrfpath, 'r')
        # 提取每个NC文件的数据
        temp_results = extract_var.extract_T2_byLCZs(nc_file, value_to_coords,choose)

        for key, temps in temp_results.items():
            if key not in lcz_temperatures:
                lcz_temperatures[key] = []
            lcz_temperatures[key].extend(temps)

        current_time = current_time + time_step
    return lcz_temperatures

# 计算两个数组的差值
def difference_dict(diction_1,diction_2):
    # 创建一个空字典来存储差值结果
    difference_dict = {}
    # 遍历每个 LCZ 类别
    for key in diction_1:
        # 计算 scenario_4 和 scenario_2 中对应键的平均值差值
        avg_1 = sum(diction_1[key]) / len(diction_1[key])
        avg_2 = sum(diction_2[key]) / len(diction_2[key])
        difference = avg_1 - avg_2

        # 将差值存入新的字典
        difference_dict[key] = round(difference,2)

    # 输出结果字典
    print('=====')
    print(difference_dict)
    return difference_dict

# 将每个情景的数据存入一个数组中，time_scenario= "2024_History",'C60LCZ24','C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast'
scenario_1 = dictionaries_Scenario(time_scenario[0])#2024_History
scenario_2 = dictionaries_Scenario(time_scenario[1])#C60LCZ24
scenario_3 = dictionaries_Scenario(time_scenario[6])#C24LCZ60_ecology
scenario_4 = dictionaries_Scenario(time_scenario[7])#C24LCZ60_nature
# scenario_5 = dictionaries_Scenario(time_scenario[4])#C24LCZ60_fast


# 计算差值，计算每个情景升温、降温效果
print(time_scenario[1])
diff_effect_0=difference_dict(scenario_2, scenario_1)#
print(time_scenario[6])
diff_effect_1=difference_dict(scenario_3, scenario_1)#
print(time_scenario[7])
diff_effect_2=difference_dict(scenario_4, scenario_1)#
# fast_effect=difference_dict(scenario_5,scenario_1)
sorted_keys_desc = sorted(diff_effect_0, key=lambda k: diff_effect_0[k], reverse=False)
print('排序：')
print(sorted_keys_desc)
# 准备数据用于绘图
data = []
labels = []

# 获取并排序键值
sorted_keys = sorted(diff_effect_0.keys())

diff_values_0 = [diff_effect_0[key] for key in sorted_keys]
diff_values_1 = [diff_effect_1[key] for key in sorted_keys]
diff_values_2 = [diff_effect_2[key] for key in sorted_keys]

# 设置柱形位置
x_indexes = np.arange(len(sorted_keys))
bar_width = 0.2

# 绘图
plt.figure(figsize=(6, 6))

colors = ['#DDA0DD', '#e59866', '#80afbf','#b2babb','#608595']
# plt.bar(x_indexes, warming_values, width=bar_width, color='#DDA0DD')#绘制柱形：2060年对比2024升温，label='Warming Effect'是设置图例，由于只有一个柱子就不设置了
plt.bar(x_indexes - bar_width, diff_values_0, width=bar_width, label=time_scenario[5], color='#608595')#绘制柱形
plt.bar(x_indexes, diff_values_1, width=bar_width, label=time_scenario[6], color='#80afbf')#绘制柱形
plt.bar(x_indexes + bar_width, diff_values_2, width=bar_width, label=time_scenario[7], color='#a9d6e5')#绘制柱形
# plt.bar(x_indexes + bar_width, fast_values, width=bar_width, label='Rapid Development', color='#808b96')#绘制柱形


# 设置Y轴最小值
# plt.ylim(bottom=0)
# 设置标签和标题
plt.xlabel('LCZ Class')

plt.ylabel(' ΔT2 (℃)')
plt.title(f'Comparison of ΔT2',pad=10)
# plt.title(f'{day_night} {choose} Between 2024 and 2060:under Global Warming and Urban Development')
plt.xticks(x_indexes, [int(k-30) for k in sorted_keys])  # 显示为整数
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)

# 设置背景色
ax = plt.gca()
ax.set_facecolor('#dddcea')  # 设置背景色为浅灰色
# 显示图形
plt.tight_layout()
# output_path = fr'E:\study_idea\小论文\pic\{choose}_{day_night}_CoolEffect'
output_path = fr'E:\study_idea\小论文\pic\daily_{choose}_UD'
# plt.savefig(dpi=200, bbox_inches='tight')
plt.show()

