from WRF_Python.Caculate import caculate_WBGT
import os
from datetime import datetime, timedelta
import cartopy.crs as ccrs
import numpy as np
import pandas as pd
from netCDF4 import Dataset
from matplotlib.colors import ListedColormap, BoundaryNorm
import geopandas as gpd
from WRF_Python.Color import LCZ_Color
from shapely.geometry import Point
import matplotlib.pyplot as plt
import statistics
from config.config import Config
from WRF_Python.CommanFunction.Average import timerange_from_wrf_files


#绘制柱状图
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
    else:
        var = ncfile.variables[choose_var][:]
        var_caculate = var[0, :, :]

    result = {}

# 筛选出武汉市内的数据，且按LCZ类别分类
    for key, coords in value_to_coords.items():
        temperatures = [var_caculate[row, col] for coord in coords for row, col in [coord]]
        result[key] = temperatures
    return result

def statis_group(dictionary,choose,day_night):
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
# 这个方法选择出在武汉市内的点
def Wuhan_point_LCZ(time_scenario, start_ind=30, end_ind=40):
    conf = Config()
    base_path = conf.wrf_data_path  # 从配置读取
    scenario_path = fr"{base_path}\{time_scenario}"
    files = [f for f in os.listdir(scenario_path) if f.startswith(f"wrfout_d0{conf.domain_index}_")]
    filename = files[0]  # 自动选择第一个
    fullpath= os.path.join(scenario_path, filename)
    ncfile = Dataset(fullpath, 'r')


    var_urban = ncfile.variables['LU_INDEX'][:]
    var_urban = var_urban[0, :, :]

    # 查找值在 30 到 40 之间的位置
    rows, cols = np.where(np.logical_and(var_urban >= start_ind, var_urban <= end_ind))
    # 创建字典：键是 LU_INDEX 值，值是对应的 (row, col) 坐标列表
    value_to_coords = {}
    # 筛选出LCZ1-10的点
    for row, col in zip(rows, cols):
        value = var_urban[row, col]  # 提取在row,col的值
        if value not in value_to_coords:
            value_to_coords[value] = []
        value_to_coords[value].append((row, col))

    return value_to_coords

# 这个函数将每个情景的数据提取到字典中
def dictionaries_Scenario(time_scenario,day_night,choose,start_ind=30, end_ind=40):
    # 加载配置
    config = Config()
    # 构建文件路径
    filepath = os.path.join(config.wrf_data_path, time_scenario)
    
    # 使用timerange_from_wrf_files获取所有文件时间
   
    starttime, endtime, wrf_files = timerange_from_wrf_files(time_scenario)
    
    #提取武汉市的点，LCZ 类
    value_to_coords = Wuhan_point_LCZ(time_scenario,start_ind,end_ind)
    # 将键值减去30
    value_to_coords = {int(k - start_ind): v for k, v in value_to_coords.items()}
    # 按顺序排序
    value_to_coords = dict(sorted(value_to_coords.items()))
    # 现在需要多几个字典，分别存放不同情景下的 变量数据
    lcz_temperatures = {}
    
    # 遍历所有文件时间
    for current_time in wrf_files:
        # 提取当前小时
        hour = current_time.hour
        #在这里标准时间日出小时: 21  标准时间日落小时: 11
        if day_night == "Daily" or \
   (day_night == "Nocturnal" and config.sunset_time <= hour < config.sunrise_time) or \
   (day_night == "Diurnal" and (hour >= config.sunrise_time or hour < config.sunset_time)):
            # 格式化时间，使用完整的时间格式
            Processing = current_time.strftime("%Y-%m-%d_%H_%M_%S")
            wrfpath = f"{filepath}\wrfout_d0{config.domain_index}_{Processing}"
            nc_file = Dataset(wrfpath, 'r')
            
            # 提取每个NC文件的数据
            temp_results = extract_T2_temperatures(nc_file, value_to_coords,choose)

            for key, temps in temp_results.items():
                if key not in lcz_temperatures:
                    lcz_temperatures[key] = []
                lcz_temperatures[key].extend(temps)

    print(f'处理完成')
    return lcz_temperatures

# 计算两个数组的差值,形参1-形参2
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
    # print('=====')
    # print(difference_dict)
    return difference_dict


import matplotlib.pyplot as plt

# 绘制多个数组：支持1-5组数据
def draw_mut_bar_chart(data_dicts, labels, tit, y_label, ymax, ymin, outpath=None):
    """
    给定多个字典，其中键是横坐标，值是纵坐标，绘制柱状图。
    参数:
        data_dicts (list): 包含多个数据字典的列表，每个字典键为横坐标，值为纵坐标。
        labels (list): 对应每个数据字典的标签。
        tit (str): 图表标题。
        y_label (str): y轴标签。
        ymax (float): y轴最大值。
        ymin (float): y轴最小值。
        outpath (str): 输出路径。
    """
    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 12
    plt.rcParams['font.weight'] = 'bold'

    # 提取键和值
    categories = list(data_dicts[0].keys())
    sorted_keys = sorted(data_dicts[0].keys())
    x_indexes = np.arange(len(sorted_keys))
    # 将 'LCZ'
    categories_with_lcz = [f"{str(cat)} " for cat in categories]

    # 准备数据
    data_lists = []
    for data_dict in data_dicts:
        data_list = [data_dict[key] for key in sorted_keys]
        data_lists.append(data_list)

    # 创建柱状图
    num_groups = len(data_dicts)
    bar_width = 0.8 / num_groups  # 根据组数动态调整柱宽
    plt.figure(figsize=(8, 7))  # 可以调整图形大小

    # 颜色列表
    colors = ['#77933c', '#31859c', '#c0504d', '#a58ab3', '#f79646']

    # 绘制每组数据
    for i, (data_list, label) in enumerate(zip(data_lists, labels)):
        # 计算每个柱子的位置
        x_positions = x_indexes + (i - (num_groups - 1) / 2) * bar_width
        plt.bar(x_positions, data_list, label=label, width=bar_width, 
                color=colors[i % len(colors)], edgecolor='black', linewidth=0.7)

    plt.xticks(x_indexes, categories_with_lcz, size=24)
    plt.ylim(ymin, ymax)

    plt.gca().set_axisbelow(True)
    plt.grid(True, linestyle='-', alpha=0.9)
    # y周0处的横线加粗
    plt.axhline(y=0, color='black', linewidth=1, linestyle='-')
    # 设置图例在图像上方，每行四个图例项
    num_cols = min(4, num_groups)
    legend_height = 0.05

    legend = plt.legend(bbox_to_anchor=(0., 1.02, 1., legend_height),
               loc='lower left', ncol=num_cols, mode="expand", borderaxespad=0.,fancybox=False)

    # 给图例加边框（frame）
    legend.set_frame_on(True)  # 显示边框（默认可能关闭）

    spine_width = 1.5
    # 获取图例的边框对象
    frame = legend.get_frame()

    # 设置边框颜色和线宽
    frame.set_edgecolor('black')  # 边框颜色
    frame.set_linewidth(spine_width)  # 边框线宽（和 spine 一致）

    # 添加标题和坐标轴标签，设置标题的位置
    plt.title(tit, pad=10, fontweight='bold')
    plt.xlabel('LCZ classification', fontweight='bold', size=24)
    plt.ylabel(y_label, fontweight='bold', size=24)

    ax = plt.gca()
    # 设置边框线宽
    for spine in ax.spines.values():
        spine.set_linewidth(spine_width)

    if outpath:
        plt.savefig(outpath, bbox_inches='tight')

    # 显示图表
    plt.show()

    
def draw_bar_chart(data_dict,tit,y_label,outpath=None):
    """
    给定一个字典，其中键是横坐标，值是纵坐标，绘制柱状图。
    参数:
        data_dict (dict): 包含数据的字典，键为横坐标，值为纵坐标。
    """
    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 15
    plt.rcParams['font.weight'] = 'bold'

    # 提取键和值
    categories = list(data_dict.keys())
    print(categories)
    x_indexes = np.arange(len(categories))
    values = list(data_dict.values())

    # 将 'LCZ' 添加到每个分类名称的末尾
    categories_with_lcz = [f"LCZ{str(cat)} " for cat in categories]

    # 创建柱状图
    bar_width = 0.5
    plt.figure(figsize=(8, 6))  # 可以调整图形大小
    plt.bar(x_indexes, values, width=bar_width,color='#31859c')  # 可以更改颜色
    plt.xticks(x_indexes,categories_with_lcz)
    # 设置Y轴最小值
    min_int=min(values)
    if min_int>1:
        min_int = int(min(values))
        plt.ylim(bottom=min_int)
    elif min_int<0:
        min_int=min_int+0.1*min_int
        plt.ylim(bottom=min_int)
    else:
        min_int=min_int-0.01*min_int
        plt.ylim(bottom=min_int)

        # 设置网格线在柱状图之下
    plt.gca().set_axisbelow(True)
    plt.grid(True, linestyle='-', alpha=0.9)

    # 添加标题和坐标轴标签
    plt.title(tit,pad=12)
    plt.ylabel(y_label)

    spine_width=1.5

    ax = plt.gca()
    # 设置边框线宽
    for spine in ax.spines.values():
        spine.set_linewidth(spine_width)
    if outpath:
        plt.savefig(outpath, bbox_inches='tight')

    # 显示图表
    plt.show()

def draw_HorizontalBar_chart(data_dict_1,data_dict_2, tit, y_label, min_val,max_val,outpath=None):
    """
    给定一个字典，其中键是横坐标，值是纵坐标，绘制横向柱状图。
    参数:
        data_dict (dict): 包含数据的字典，键为 LCZ 分类，值为温度值
        tit (str): 图表标题
        y_label (str): y 轴标签
        outpath (str): 输出文件路径（可选）
    """
    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 15
    plt.rcParams['font.weight'] = 'bold'

    # 提取键和值
    categories = list(data_dict_1.keys())
    values_1 = list(data_dict_1.values())

    values_2 = list(data_dict_2.values())
    lcz_names=['compact mid-rise','compact low-rise','open high-rise','open mid-rise','open low-rise','large low-rise','sparsely built','heavy industry']


    # 将 'LCZ' 添加到每个分类名称的末尾
    categories_with_lcz = [f"LCZ{str(cat)} ({lcz_names[i]})" for i, cat in enumerate(categories)]

    # 创建横向柱状图
    plt.figure(figsize=(8, 5))  # 调整图形大小以适应横向布局
    bar_height = 0.25
    y_positions = np.arange(len(categories))

    plt.barh(y_positions, values_1, height=bar_height, color='#e46c0a')
    plt.barh(y_positions-bar_height, values_2, height=bar_height, color='#fabc8a')

    # 设置 y 轴刻度和标签
    plt.yticks(y_positions-bar_height*0.5, categories_with_lcz)

    # 添加一些边距
    plt.xlim(left=min_val, right=max_val)

    # 设置 x 轴刻度，固定12个刻度
    # 计算总范围
    total_range = max_val - min_val
    # 计算步长，确保有12个刻度（包括两端）
    step = total_range / 11  # 11个间隔，12个刻度
    
    # 四舍五入到合适的数值
    # 找到最接近的"好看"的步长值
    magnitude = 10 ** np.floor(np.log10(step))
    normalized_step = step / magnitude
    
    if normalized_step < 1.5:
        step = 1 * magnitude
    elif normalized_step < 3:
        step = 2 * magnitude
    elif normalized_step < 7:
        step = 5 * magnitude
    else:
        step = 10 * magnitude
    
    # 生成刻度，确保包含0点（如果在范围内）
    start = np.floor(min_val / step) * step
    end = np.ceil(max_val / step) * step
    x_ticks = np.linspace(start, end, 12)
    
    # 动态保留小数位数
    # 绝对值 < 1，保留两位小数
    # 大于 1 小于 100，保留一位小数
    # 大于 100，保留整数
    abs_max = max(abs(min_val), abs(max_val))
    if abs_max < 1:
        x_ticks = np.round(x_ticks, 2)
    elif abs_max < 100:
        x_ticks = np.round(x_ticks, 1)
    else:
        x_ticks = np.round(x_ticks)
    plt.xticks(x_ticks)

    # 设置网格线
    plt.gca().set_axisbelow(True)
    # 替换原有的 plt.grid() 代码为以下代码：
    plt.gca().set_axisbelow(True)
    # 只设置垂直方向的网格线，并加粗
    plt.grid(True, axis='x', linestyle='-', alpha=1, linewidth=0.8, color='black')
    # 如果需要水平网格线，可以单独设置
    plt.grid(True, axis='y', linestyle='-', alpha=0.2, linewidth=0.5)

    plt.axvline(x=0, color='black', linewidth=1.2, linestyle='-')
    # 添加标题和坐标轴标签
    # plt.title(tit, pad=12,fontweight='bold')
    plt.xlabel(y_label, fontweight='bold') # 现在温度是 x 轴

    # 设置边框线宽
    spine_width = 1
    ax = plt.gca()
    for spine in ax.spines.values():
        spine.set_linewidth(spine_width)

    # 调整布局
    plt.tight_layout()

    if outpath:
        plt.savefig(outpath, bbox_inches='tight')

    # 显示图表
    plt.show()



