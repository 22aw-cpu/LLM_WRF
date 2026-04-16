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

'''
先计算三个差值数组：
全球变暖的升温
城市发展的影响
共同的影响
'''
choose='T2' # WBGT,wind_speed,solar_rad,T2,RH

# 运行前需要输入：  文件路径
day_night="Nocturnal"#Diurnal日间，Nocturnal夜间

# 需要用到time_scenario的地方都需要循环

time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_nature','C60LCZ60_fast',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']

# 这个函数将每个情景的数据提取到字典中
def dictionaries_Scenario(time_scenario):
    # 运行前需要输入： 处理起止时间,日出时间6点，日落19点
    starttime = "2024-07-28_00"
    starttime = datetime.strptime(starttime, "%Y-%m-%d_%H")
    endtime = "2024-08-07_00"
    endtime = datetime.strptime(endtime, "%Y-%m-%d_%H")
    current_time = starttime

    # 定义时间步长（例如每小时）
    time_step = timedelta(hours=1)

    filepath = f"E:\\WRF\\WRFOUT\\{time_scenario}"
    value_to_coords =Wuhan_Points.points_LCZ_landuse(time_scenario, 31, 40)
    # 现在需要多几个字典，分别存放不同情景下的 变量数据
    lcz_temperatures = {}
    while current_time <= endtime:
        # 提取当前小时
        hour = current_time.hour
        # 时间记得加8,日出时间当地时间6点，那么对应WRFOUT中的时间-8，那就是22点
        if (day_night == "Nocturnal" and (hour >= config.sunset_time or hour < config.sunrise_time)) or \
                (day_night == "Diurnal" and config.sunrise_time <= hour < config.sunset_time):
            # 格式化时间，先循环
            Processing = current_time.strftime("%Y-%m-%d_%H_00_00")
            wrfpath = f"{filepath}\wrfout_d03_{Processing}"
            nc_file = Dataset(wrfpath, 'r')
            print(Processing)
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
        difference_dict[key] = difference

    # 输出结果字典
    print('=====')
    print(difference_dict)
    return difference_dict

# time_scenario= ["2024_History",'C60LCZ24',
# 'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
#  'C60LCZ60_ecology','C60LCZ60_fast','C60LCZ60_nature',
# 'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']
# 将每个情景的数据存入一个数组中，time_scenario= "2024_History",'C60LCZ24','C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast'
scenario_0 = dictionaries_Scenario(time_scenario[0])#2024_History
scenario_1 = dictionaries_Scenario(time_scenario[1])#C60LCZ24
scenario_2 = dictionaries_Scenario(time_scenario[2])#C24LCZ60_ecology
scenario_3 = dictionaries_Scenario(time_scenario[3])#C24LCZ60_nature
scenario_4 = dictionaries_Scenario(time_scenario[4])#C24LCZ60_fast
scenario_5 = dictionaries_Scenario(time_scenario[5])#C60LCZ60_ecology *
scenario_6 = dictionaries_Scenario(time_scenario[6])#C60LCZ60_nature  *
scenario_7 = dictionaries_Scenario(time_scenario[7])#C60LCZ60_fast    *

scenario_8 = dictionaries_Scenario(time_scenario[8])#C60LCZ60fast_CR
scenario_9 = dictionaries_Scenario(time_scenario[9])#C60LCZ60fast_GR
scenario_10= dictionaries_Scenario(time_scenario[10])#C60LCZ60fast_PV



# 计算差值，计算每个情景升温、降温效果
diff_effect_1=difference_dict(scenario_1, scenario_0)#
diff_effect_2=difference_dict(scenario_2, scenario_0)#
diff_effect_3=difference_dict(scenario_3, scenario_0)#
diff_effect_4=difference_dict(scenario_4, scenario_0)#
diff_effect_5=difference_dict(scenario_5, scenario_0)#
diff_effect_6=difference_dict(scenario_6, scenario_0)#diff_effect_3=difference_dict(scenario_3, scenario_0)#
diff_effect_7=difference_dict(scenario_7, scenario_0)

diff_effect_8=difference_dict(scenario_8, scenario_7)
diff_effect_9=difference_dict(scenario_9, scenario_7)
diff_effect_10=difference_dict(scenario_10, scenario_7)


# fast_effect=difference_dict(scenario_5,scenario_1)
sorted_keys_desc = sorted(diff_effect_1, key=lambda k: diff_effect_1[k], reverse=False)
print('排序：')
print(sorted_keys_desc)
# 准备数据用于绘图
data = []
labels = []

# 获取并排序键值
sorted_keys = sorted(diff_effect_1.keys())


diff_values_1 = [diff_effect_1[key] for key in sorted_keys]
diff_values_2 = [diff_effect_2[key] for key in sorted_keys]
diff_values_3 = [diff_effect_3[key] for key in sorted_keys]
diff_values_4 = [diff_effect_4[key] for key in sorted_keys]
diff_values_5 = [diff_effect_5[key] for key in sorted_keys]
diff_values_6 = [diff_effect_6[key] for key in sorted_keys]
diff_values_7 = [diff_effect_7[key] for key in sorted_keys]

diff_values_8= [diff_effect_8[key] for key in sorted_keys]
diff_values_9= [diff_effect_9[key] for key in sorted_keys]
diff_values_10= [diff_effect_10[key] for key in sorted_keys]



# 设置柱形位置
x_indexes = np.arange(len(sorted_keys))
bar_width = 0.2

# 绘图
plt.figure(figsize=(8, 8))

colors = ['#DDA0DD', '#e59866', '#80afbf','#b2babb','#608595']
#一个情景一个位置，一个位置有三个柱子，值小的在前，大的在后
# plt.bar(x_indexes, warming_values, width=bar_width, color='#DDA0DD')#绘制柱形：2060年对比2024升温，label='Warming Effect'是设置图例，由于只有一个柱子就不设置了

plt.bar(x_indexes - 2*bar_width, diff_values_1, width=bar_width, label=time_scenario[1], color='#dc8b4f')#仅仅变暖

plt.bar(x_indexes - bar_width, diff_values_5, width=bar_width, label=time_scenario[5], color='#d99797')#绘制柱形，C60LCZ60_ecology
plt.bar(x_indexes - bar_width, diff_values_2, width=bar_width, label=time_scenario[2], color='#d29ee1')#绘制柱形，C24LCZ60_ecology

plt.bar(x_indexes, diff_values_6, width=bar_width, label=time_scenario[6], color='#c47878')#绘制柱形，C60LCZ60_nature
plt.bar(x_indexes, diff_values_3, width=bar_width, label=time_scenario[3], color='#b275c4')#绘制柱形，C24LCZ60_nature

plt.bar(x_indexes + bar_width, diff_values_7, width=bar_width, label=time_scenario[7], color='#ae5c5c')#绘制柱形，#C60LCZ60_fast
plt.bar(x_indexes + bar_width, diff_values_4, width=bar_width, label=time_scenario[4], color='#9c5cae')#绘制柱形。C24LCZ60_fast




# 设置Y轴最小值
# plt.ylim(bottom=0)
# 设置标签和标题
plt.xlabel('LCZ Class')

plt.ylabel(' ΔT2 (℃)')
plt.title(f'{day_night}Comparison of ΔT2',pad=10)
# plt.title(f'{day_night} {choose} Between 2024 and 2060:under Global Warming and Urban Development')
plt.xticks(x_indexes-0.5*bar_width, [int(k-30) for k in sorted_keys])  # 显示为整数
# plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)

# 设置背景色
ax = plt.gca()
ax.set_facecolor('#dddcea')  # 设置背景色为浅灰色
# 显示图形
plt.tight_layout()
# output_path = fr'E:\study_idea\小论文\pic\{choose}_{day_night}_CoolEffect'
output_path = fr'E:\study_idea\小论文\pic\{day_night}_{choose}_double'
plt.savefig( dpi=200, bbox_inches='tight')
plt.show()

