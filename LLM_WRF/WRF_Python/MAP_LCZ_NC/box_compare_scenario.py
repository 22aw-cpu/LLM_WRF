from Caculate import caculate_WBGT
import os
from datetime import datetime, timedelta
import cartopy.crs as ccrs
import numpy as np
import pandas as pd
from netCDF4 import Dataset
from matplotlib.colors import ListedColormap, BoundaryNorm
import geopandas as gpd
from Color import LCZ_Color
from shapely.geometry import Point
import matplotlib.pyplot as plt
import statistics
#绘制某一个变量的箱型图
#绘制先计算WBGT,在绘制箱型图

def extract_T2_temperatures(ncfile,value_to_coords,choose_var):
    """
    根据给定的坐标字典和T2温度数组，提取对应坐标的温度值。

    参数:
    - value_to_coords: dict, 键为特定值，值为包含(row, col)元组的列表。
    - T2: 2D numpy array, 包含不同位置的温度值。

    返回:
    - 一个新的字典，键为原始值，值为对应的T2温度组成的列表。
    """
    if choose_var=='WBGT':
        var_caculate = caculate_WBGT.WBGT(ncfile)
    elif choose_var=='wind_speed':
        var_caculate = caculate_WBGT.wind_speed(ncfile)
    elif choose_var=='solar_rad':
        solar_rad = ncfile.variables['SWDOWN'][:]
        var_caculate= solar_rad[0, :, :]
    elif choose_var == 'T2':
        T_Air = ncfile.variables['T2'][:]
        var_caculate = T_Air[0, :, :]-273.15
    elif choose_var == 'RH':
        _, var_caculate = caculate_WBGT.wet_globe(ncfile)

    result = {}

    for key, coords in value_to_coords.items():
        temperatures = [var_caculate[row, col] for coord in coords for row, col in [coord]]
        result[key] = temperatures
    return result

def statis_group(dictionary):
    # 假设 lcz_temperatures 是你的原始数据字典
    results = []
    for key, temps in dictionary.items():
        if len(temps) == 0:
            print(f"LCZ Class {key}: 数据为空")
            continue

        max_val = max(temps)
        min_val = min(temps)
        mean_val = statistics.mean(temps)
        median_val = statistics.median(temps)

        # 添加到结果列表
        results.append({
            "LCZ Class": key - 30,
            f"{choose}_{day_night}_Mean": float(f"{mean_val:.2f}"),
            f"{choose}_{day_night}_Median": float(f"{median_val:.2f}"),
        })

        print(f"LCZ Class {key-30}:")
        print(f"  {choose}_{day_night}_Max: {max_val:.2f} ℃")
        print(f"  {choose}_{day_night}_Min: {min_val:.2f} ℃")
        print(f"  {choose}_{day_night}_Mean: {mean_val:.2f} ℃")
        print(f"  {choose}_{day_night}_Median: {median_val:.2f} ℃")
        print("-" * 40)

    # # 将结果写入 Excel 的 'history' sheet
    # excel_path='E:\study_idea\小论文\LCZ_变量统计.xlsx'
    #
    # df_new = pd.DataFrame(results)
    #
    # # 如果文件存在，读取并合并
    # if os.path.exists(excel_path):
    #     df_existing = pd.read_excel(excel_path, sheet_name=time_scenario)
    #     # df.merge是合并两个df,on表示对齐，how='left' 表示保留 df_existing 中所有的行
    #     df_combined = df_existing.merge(df_new, on="LCZ Class", how='left')
    # # 写回 Excel
    # with pd.ExcelWriter(excel_path, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
    #     df_combined.to_excel(writer, sheet_name=time_scenario, index=False)
    #
    # print(f"✅ 已将 {choose}_{day_night} 列添加至 {time_scenario} 表中")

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

choose='T2' # WBGT,wind_speed,solar_rad,T2,RH
units='℃'  # ℃,m/s,W*m-2,%
# 运行前需要输入：  文件路径
day_night="Nocturnal"#Diurnal日间，Nocturnal夜间

# 需要用到time_scenario的地方都需要循环
# time_scenario= "2024_History",'C60LCZ24','C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast'
time_scenario= "2024_History",'C60LCZ24','C60LCZ60_ecology','C60LCZ60_nature','C60LCZ60_fast'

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
            temp_results = extract_T2_temperatures(nc_file, value_to_coords,choose)

            for key, temps in temp_results.items():
                if key not in lcz_temperatures:
                    lcz_temperatures[key] = []
                lcz_temperatures[key].extend(temps)

        current_time = current_time + time_step
    return lcz_temperatures

scenario_1 = dictionaries_Scenario(time_scenario[0])
# scenario_2 = dictionaries_Scenario(time_scenario[1])
# scenario_3 = dictionaries_Scenario(time_scenario[2])
# scenario_4 = dictionaries_Scenario(time_scenario[3])
# scenario_5 = dictionaries_Scenario(time_scenario[4])
statis_group(scenario_1)

# 准备数据用于绘图
data = []
labels = []

# 获取并排序键值
sorted_keys = sorted(scenario_1.keys())

# 打印每个键有多少值
for key in sorted_keys:
    print(f"{key} 有 {len(scenario_1[key])} 个值")

for key in sorted_keys:
    temps_list = [
        scenario_1[key],
        # scenario_2[key],
        # scenario_3[key],
        # scenario_4[key],
        # scenario_5[key],
    ]
    data.append(temps_list)
    labels.append(f'LCZ {int(key) - 30}')

colors = ['#DDA0DD', '#e59866', '#d7dbdd','#b2babb','#808b96'] #"2024_History",'C60LCZ24','C24LCZ60_ecology','C24LCZ60_fast','C24LCZ60_nature'

# 创建箱型图
fig, ax = plt.subplots(figsize=(10, 8))
positions = np.arange(len(data)) * 2.5 + 1  # 调整位置以避免重叠

# 计算每组箱子的中心位置
center_positions = []
for i in range(len(data)):
    group_positions = [positions[i] + j*0.3 for j in range(len(data[i]))]
    center_positions.append(np.mean(group_positions))

for i, temps_list in enumerate(data):
    bp = ax.boxplot(temps_list, positions=[positions[i] + j* 0.3 for j in range(len(temps_list))], patch_artist=True, widths=0.3)

    # 设置每个箱子的颜色
    for patch, color in zip(bp['boxes'], colors[:len(temps_list)]):
        patch.set_facecolor(color)

    # 设置中位数线的颜色
    for median in bp['medians']:
        median.set_color('white')  # 或者任何你想要的颜色

    means = [np.mean(d) for d in temps_list]
    ax.scatter([positions[i] + j* 0.3 for j in range(len(temps_list))], means, color='black', marker='^', zorder=3)

# 设置标题和标签
plt.title(f'{day_night} {choose} Distribution by LCZ Class')
plt.xlabel('LCZ Class')
plt.ylabel(f'{choose} ({units})')
plt.xticks(center_positions, labels, rotation=0)  # 旋转x轴标签以防止重叠

y_min = min([min(d) for sublist in data for d in sublist])
y_max = max([max(d) for sublist in data for d in sublist])
y_ticks = np.arange(np.floor(y_min), np.ceil(y_max) + 0.5, 2)
plt.yticks(y_ticks)

# 显示图形
plt.tight_layout()
output_path = fr'E:\study_idea\小论文\pic\{choose}_{day_night}_Com_C60L60'
# plt.savefig(output_path, dpi=200, bbox_inches='tight')
plt.show()