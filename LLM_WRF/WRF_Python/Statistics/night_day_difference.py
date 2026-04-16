from Caculate import caculate_WBGT
from datetime import datetime, timedelta
import numpy as np
from netCDF4 import Dataset
import geopandas as gpd
from shapely.geometry import Point
import statistics
from CommanFunction import cac_difference
from config.config import Config

# 加载配置
config = Config()
from CommanFunction import clear_up_dict
from CommanFunction import cac_difference
'''
 计算一个情景下 每个LCZ 日间平均值 夜间平均值
 并计算 日间夜间的差值
 得到夜间降温能力
'''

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
    mean_only_dict = {}
    for key, temps in dictionary.items():
        if len(temps) == 0:
            print(f"LCZ Class {key}: 数据为空")
            continue

        max_val = max(temps)
        min_val = min(temps)
        mean_val = statistics.mean(temps)
        median_val = statistics.median(temps)

        mean_only_dict[int(key - 30)] = mean_val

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
    #需要创建一个新的字典，键继承上面的，但是每个键中只存放所计算的平均值
# 排序并打印：按平均值从小到大排序（也可以改成 reverse=True 表示从大到小）
    sorted_means = sorted(mean_only_dict.items(), key=lambda x: x[1])

    print("\n按平均值从小到大排序的结果：")
    for lcz_class, mean_val in sorted_means:
        print(f"LCZ Class {lcz_class} -> 平均值: {mean_val:.2f} ℃")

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
day_night="Diurnal"#Diurnal日间，Nocturnal夜间

# 需要用到time_scenario的地方都需要循环
# time_scenario= "2024_History",'C60LCZ24','C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast'
time_scenario= "2024_History",'C60LCZ24','C60LCZ60_ecology','C60LCZ60_nature','C60LCZ60_fast'

# 这个函数将每个情景的数据提取到字典中
def dictionaries_Scenario(time_scenario,day_night):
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
        if (day_night == "Nocturnal" and (hour >= config.sunset_time or hour < config.sunrise_time)) or \
                (day_night == "Diurnal" and config.sunrise_time <= hour < config.sunset_time):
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

# 提取对应情景中的数据提取到字典中
scenario_day = dictionaries_Scenario(time_scenario[0], 'Diurnal')
scenario_night = dictionaries_Scenario(time_scenario[0],'Nocturnal')
# scenario_2 = dictionaries_Scenario(time_scenario[1],day_night)
# scenario_3 = dictionaries_Scenario(time_scenario[2])
# scenario_4 = dictionaries_Scenario(time_scenario[3])
# scenario_5 = dictionaries_Scenario(time_scenario[4])
# print(scenario_1)

avg_day=cac_avg.avg_dict(scenario_day)
avg_day=clear_up_dict.process_dict(avg_day)
print(avg_day)

avg_night=cac_avg.avg_dict(scenario_night)
avg_night=clear_up_dict.process_dict(avg_night)
print(avg_night)
#
#
differ_dn=cac_difference.difference_dict_avg(avg_day,avg_night)

# 按值从高到低排序，输出对应的键：
# key=lambda k: difference[k] 这是一个匿名函数，作为排序的依据，排序时 用字典中该键对应的值   作为依据
sorted_keys_desc = sorted(differ_dn, key=lambda k: differ_dn[k], reverse=True)
print(f'夜间降温强度   从高到低排序：')
print(sorted_keys_desc)

# 排序
differ_dn=clear_up_dict.sort_dict_by_value_desc(differ_dn)
print(differ_dn)









