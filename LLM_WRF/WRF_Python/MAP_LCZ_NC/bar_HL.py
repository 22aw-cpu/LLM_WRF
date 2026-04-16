from datetime import datetime, timedelta
import numpy as np
import pandas as pd
from netCDF4 import Dataset
import geopandas as gpd
from Color import LCZ_Color
from CommanFunction import extract_var
from shapely.geometry import Point
import matplotlib.pyplot as plt
import statistics

#绘制柱状图
# 这个方法选择出在武汉市内的点
def Wuhan_point_LCZ(time_scenario):
    shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
    gdf = gpd.read_file(shapefile_path)
    gdf_filtered = gdf[gdf['ct_name'] == '武汉市']

    fullpath = fr'E:\WRF\WRFOUT\{time_scenario}\wrfout_d03_2024-07-28_00_00_00'
    ncfile = Dataset(fullpath, 'r')
    var_urban = ncfile.variables['LU_INDEX'][:]
    var_urban = var_urban[0, :, :]

    # 获取经纬度信息，方便坐标点转换成经纬度
    lat = ncfile.variables['XLAT'][0, :, :]
    lon = ncfile.variables['XLONG'][0, :, :]
    # 查找值在 30 到 40 之间的位置
    rows, cols = np.where(np.logical_and(var_urban > 30, var_urban <= 40))
    # 创建字典：键是 LU_INDEX 值，值是对应的 (row, col) 坐标列表
    value_to_coords = {}
    # 筛选出LCZ1-10的点
    for row, col in zip(rows, cols):
        value = var_urban[row, col]  # 提取在row,col的值
        if value not in value_to_coords:
            value_to_coords[value] = []
        value_to_coords[value].append((row, col))
    # 删除不在武汉市内的点.
    filtered_value_to_coords = {}
    for value, coords in value_to_coords.items():
        filtered_coords = []
        for coord in coords:
            row, col = coord
            point = Point(lon[row, col], lat[row, col])
            # 检查该点是否在武汉市范围内
            if gdf_filtered.contains(point).any():
                filtered_coords.append(coord)
        if filtered_coords:  # 如果有符合条件的坐标，则保留该条目
            filtered_value_to_coords[value] = filtered_coords
    # 更新 value_to_coords 以供后续使用
    value_to_coords = filtered_value_to_coords

    return value_to_coords


choose='HFX' # WBGT,wind_speed,solar_rad,T2,RH

# 运行前需要输入：  文件路径
day_night="Diurnal"#Diurnal日间，Nocturnal夜间

# 需要用到time_scenario的地方都需要循环
# time_scenario= "2024_History",'C60LCZ24','C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast','C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV'
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_fast','C60LCZ60_nature',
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
    value_to_coords = Wuhan_point_LCZ(time_scenario)
    # 现在需要多几个字典，分别存放不同情景下的 变量数据
    lcz_temperatures = {}
    while current_time <= endtime:
        # 提取当前小时
        hour = current_time.hour
        # 时间记得加8,日出时间当地时间6点，那么对应WRFOUT中的时间-8，那就是22点
        if (day_night == "Nocturnal" and 11 <= hour < 22) or \
                (day_night == "Diurnal" and (hour >= 22 or hour < 11)):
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

# 将每个情景的数据存入一个数组中，time_scenario= "2024_History",'C60LCZ24','C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast'
scenario_1 = dictionaries_Scenario(time_scenario[0])#2024_History
scenario_2 = dictionaries_Scenario(time_scenario[2])#C60LCZ24
scenario_3 = dictionaries_Scenario(time_scenario[3])#C24LCZ60_ecology
scenario_4 = dictionaries_Scenario(time_scenario[4])#C24LCZ60_nature
# scenario_5 = dictionaries_Scenario(time_scenario[4])#C24LCZ60_fast

# 计算差值，计算每个情景升温、降温效果
warming_effect=difference_dict(scenario_2,scenario_1)#  CR
ecology_effect=difference_dict(scenario_3, scenario_1)# GR
nature_effect=difference_dict(scenario_4, scenario_1)# PV
# fast_effect=difference_dict(scenario_5,scenario_1)
sorted_keys_desc = sorted(warming_effect, key=lambda k: warming_effect[k], reverse=False)
print('排序：')
print(sorted_keys_desc)
# 准备数据用于绘图
data = []
labels = []

# 获取并排序键值
sorted_keys = sorted(warming_effect.keys())

warming_values = [warming_effect[key] for key in sorted_keys]
ecology_values = [ecology_effect[key] for key in sorted_keys]
nature_values = [nature_effect[key] for key in sorted_keys]
# fast_values = [fast_effect[key] for key in sorted_keys]

print(ecology_values)



# 设置柱形位置
x_indexes = np.arange(len(sorted_keys))
bar_width = 0.2

# 绘图
plt.figure(figsize=(10, 6))

colors = ['#DDA0DD', '#e59866', '#80afbf','#b2babb','#608595']
# plt.bar(x_indexes, warming_values, width=bar_width, color='#DDA0DD')#绘制柱形：2060年对比2024升温，label='Warming Effect'是设置图例，由于只有一个柱子就不设置了
plt.bar(x_indexes+bar_width, warming_values, width=bar_width, label='CR', color='#608595')#绘制柱形
plt.bar(x_indexes-bar_width, ecology_values, width=bar_width, label='GR', color='#80afbf')#绘制柱形
plt.bar(x_indexes, nature_values, width=bar_width, label='PV', color='#a9d6e5')#绘制柱形
# plt.bar(x_indexes + bar_width, fast_values, width=bar_width, label='Rapid Development', color='#808b96')#绘制柱形


# 设置Y轴最小值
# plt.ylim(bottom=0)
# 设置标签和标题
plt.xlabel('LCZ Class')
# plt.ylabel('Cooling Effect (Δ℃)')
plt.ylabel('cooling Effect (Δ℃)')
plt.title(f'Comparison of {day_night} Cooling Effects',pad=10)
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
output_path = fr'E:\study_idea\小论文\pic\{day_night}_{choose}_roofcooling'
plt.savefig(output_path, dpi=200, bbox_inches='tight')
plt.show()

