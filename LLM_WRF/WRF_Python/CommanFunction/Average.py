import os
from datetime import datetime, timedelta
from netCDF4 import Dataset
from WRF_Python.CommanFunction import extract_var
from config.config import Config
import WRF_Python.CommanFunction
from config.config import Config
config = Config()
sunrise_time = config.sunrise_time
sunset_time = config.sunset_time

import os
import re
from datetime import datetime

def timerange_from_wrf_files(time_scenario):
    """
    从指定路径下所有 wrfout_d03_YYYY-MM-DD_HH_00_00 格式的文件中，
    自动提取最早的和最晚的模拟时间（UTC 时间）。
    
    :param filepath: WRF 输出文件所在目录路径
    :return: (starttime, endtime) 两个 datetime 对象，按时间顺序
    """
    # 构建文件路径
    filepath = os.path.join(config.wrf_data_path, time_scenario)
    
    # 扫描WRF输出文件，提取时间信息
    wrf_files = []
    if os.path.exists(filepath):
        for file in os.listdir(filepath):
            if file.startswith(f'wrfout_d0{config.domain_index}_'):
                # 提取文件名中的时间部分（包含秒）
                time_str = file.split('_')[2] + '_' + file.split('_')[3] + '_' + file.split('_')[4] + '_' + file.split('_')[5]
                # print(time_str)
                try:
                    file_time = datetime.strptime(time_str, "%Y-%m-%d_%H_%M_%S")
                    # print(file_time)
                    wrf_files.append(file_time)
                except ValueError:
                    pass
    
    # 确定开始和结束时间
    if wrf_files:
        starttime = min(wrf_files)
        endtime = max(wrf_files)
    else:
        # 如果没有找到文件，使用默认时间范围
        starttime = datetime.strptime("2024-07-28_00", "%Y-%m-%d_%H")
        endtime = datetime.strptime("2024-08-07_00", "%Y-%m-%d_%H")
    return starttime, endtime,wrf_files

def avg_nc(time_scenario, day_night,var_name):
    """
    todo：文件夹下的nc文件，
            选择适合时间段的文件（区分日夜或全天）
    :return:
    """
    # 构建文件路径
    filepath = os.path.join(config.wrf_data_path, time_scenario)
    # 获取文件时间列表
    starttime, endtime, wrf_files = timerange_from_wrf_files(time_scenario)

    var_sum = 0
    i = 0
    # 按顺序遍历文件时间列表
    for current_time in wrf_files:
        # 提取当前小时（WRF 文件名中的小时，视为标准时间/UTC，不加8）
        hour = current_time.hour

        # 判断是否纳入计算
        if day_night == "Daily":
            # 全天：所有小时都选
            include = True
        elif day_night == "Nocturnal":
            # 夜间：日落后到日出前（按你原有逻辑）
            include = (sunset_time <= hour < sunrise_time)
        elif day_night == "Diurnal":
            # 白天：日出到日落（按你原有逻辑）
            include = (hour >= sunrise_time or hour < sunset_time)
        else:
            raise ValueError("day_night 必须是 'Diurnal', 'Nocturnal' 或 'Daily'")

        if include:
            # 格式化时间
            Processing = current_time.strftime("%Y-%m-%d_%H_%M_%S")
            # print(Processing)
            # 生成要处理文件的名称
            wrfpath = fr"{filepath}\wrfout_d0{config.domain_index}_{Processing}"
            nc_file = Dataset(wrfpath, 'r')
            var_single = extract_var.extract_var_domain3(nc_file, var_name)
            var_sum = var_single + var_sum
            i = i + 1

    if i == 0:
        raise RuntimeError("未找到符合条件的时间步长数据。")

    var_avg = var_sum / i
    return var_avg

#计算每小时平均
def avg_hour(time_scenario):
    """
    todo:不区分日夜
    :return:
    """
    # 构建文件路径
    filepath = os.path.join(config.wrf_data_path, time_scenario)
    
    # 扫描WRF输出文件，提取时间信息
    wrf_files = []
    if os.path.exists(filepath):
        for file in os.listdir(filepath):
            if file.startswith(f'wrfout_d0{config.domain_index}_'):
                # 提取文件名中的时间部分
                time_str = file.split('_')[2] + '_' + file.split('_')[3]
                try:
                    file_time = datetime.strptime(time_str, "%Y-%m-%d_%H")
                    wrf_files.append(file_time)
                except ValueError:
                    pass
    
    # 确定开始和结束时间
    if wrf_files:
        starttime = min(wrf_files)
        endtime = max(wrf_files)
    else:
        # 如果没有找到文件，使用默认时间范围
        starttime = datetime.strptime("2024-07-28_00", "%Y-%m-%d_%H")
        endtime = datetime.strptime("2024-08-07_00", "%Y-%m-%d_%H")
    
    current_time = starttime

    # 定义时间步长（例如每小时）
    time_step = timedelta(hours=1)
    # 现在需要多几个字典，分别存放不同情景下的 变量数据
    lcz_temperatures = {}
    var_sum=0
    i=0
    while current_time <= endtime:

        # 格式化时间，先循环
        Processing = current_time.strftime("%Y-%m-%d_%H_00_00")
        # print(Processing)
        # 生成要处理文件的名称
        wrfpath = f"{filepath}\wrfout_d0{config.domain_index}_{Processing}"
        nc_file = Dataset(wrfpath, 'r')
        var_single = extract_var.extract_var_domain3(nc_file,'T2')
        var_sum=var_single+var_sum

        i=i+1
        current_time = current_time + time_step

    var_avg=var_sum/i
    return var_avg

def avg_hour_wind(time_scenario):
    """
    todo:不区分日夜
    :return:
    """
    # 运行前需要输入： 处理起止时间,日出时间6点，日落19点
    starttime = "2024-07-28_00"
    starttime = datetime.strptime(starttime, "%Y-%m-%d_%H")
    endtime = "2024-08-07_00"
    endtime = datetime.strptime(endtime, "%Y-%m-%d_%H")
    current_time = starttime

    # 定义时间步长（例如每小时）
    time_step = timedelta(hours=1)

    filepath = f"E:\\WRF\\WRFOUT\\{time_scenario}"
    # 现在需要多几个字典，分别存放不同情景下的 变量数据
    lcz_temperatures = {}
    var_sum=0
    i=0

    while current_time <= endtime:
        # 格式化时间，先循环
        Processing = current_time.strftime("%Y-%m-%d_%H_00_00")
        # print(Processing)
        # 生成要处理文件的名称
        wrfpath = f"{filepath}\wrfout_d0{config.domain_index}_{Processing}"
        nc_file = Dataset(wrfpath, 'r')
        var_single = extract_var.extract_var_domain3(nc_file,'wind_speed')
        var_sum=var_single+var_sum

        i=i+1
        current_time = current_time + time_step

    var_avg=var_sum/i
    return var_avg

# 示例调用该函数时，请确保提供正确的参数
# 注意：u10 和 v10 应该是已经从相应的netCDF文件中提取的变量
import netCDF4 as nc
import numpy as np


def load_u10_v10_from_wrf(time_scenario, day_night=None):

    # 运行前需要输入： 处理起止时间
    starttime = "2024-07-28_00"
    starttime = datetime.strptime(starttime, "%Y-%m-%d_%H")
    endtime = "2024-08-07_00"
    endtime = datetime.strptime(endtime, "%Y-%m-%d_%H")
    current_time = starttime

    # 定义时间步长（例如每小时）
    time_step = timedelta(hours=1)

    filepath = f"E:\\WRF\\WRFOUT\\{time_scenario}"

    # 初始化累加器和计数器
    u10_sum = None
    v10_sum = None
    count = 0

    while current_time <= endtime:
        # 如果指定了时间段，则检查当前小时是否符合条件
        if day_night is not None:
            hour = current_time.hour
            # 时间记得加8,日出时间当地时间6点，那么对应WRFOUT中的时间-8，那就是22点
            is_diurnal = (day_night == "Diurnal" and sunrise_time <= hour < sunset_time)
            is_nocturnal = (day_night == "Nocturnal" and (hour >= sunset_time or hour < sunrise_time))

            if not (is_diurnal or is_nocturnal):
                current_time += time_step
                continue

        # 格式化时间
        processing = current_time.strftime("%Y-%m-%d_%H_00_00")
        # 生成要处理文件的名称
        wrfpath = f"{filepath}\\wrfout_d0{config.domain_index}_{processing}"

        try:
            ds = nc.Dataset(wrfpath)

            # 检查变量是否存在
            if 'U10' not in ds.variables or 'V10' not in ds.variables:
                raise KeyError("文件中未找到 U10 或 V10 变量，请确认 WRF namelist 中启用了输出。")

            # 读取 U10 和 V10（形状: [Time, south_north, west_east]）
            # 默认读取第一个时间步的数据
            u10 = ds.variables['U10'][0, :, :]  # [ny, nx]
            v10 = ds.variables['V10'][0, :, :]

            # 初始化累加器或累加数据
            if u10_sum is None:
                # 初始化累加器
                u10_sum = np.zeros_like(u10)
                v10_sum = np.zeros_like(v10)

            u10_sum += u10
            v10_sum += v10

            count += 1
            ds.close()

        except Exception as e:
            print(f"处理文件 {wrfpath} 时出错: {e}")

        current_time += time_step

    # 计算平均值
    if count > 0:
        u10_avg = u10_sum / count
        v10_avg = v10_sum / count
        return u10_avg, v10_avg
    else:
        raise ValueError("没有找到符合条件的数据文件")


# 计算光伏板日间每小时平均 产生的电量
def avg_elec_pv(time_scenario):
    """
    文件夹下的nc文件，
    选择适合时间段的文件
    :return:
    """
    # 运行前需要输入： 处理起止时间,日出时间6点，日落19点
    starttime = "2024-07-28_00"
    starttime = datetime.strptime(starttime, "%Y-%m-%d_%H")
    endtime = "2024-08-07_00"
    endtime = datetime.strptime(endtime, "%Y-%m-%d_%H")
    current_time = starttime

    # 定义时间步长（例如每小时）
    time_step = timedelta(hours=1)

    filepath = f"E:\\WRF\\WRFOUT\\{time_scenario}"
    # 现在需要多几个字典，分别存放不同情景下的 变量数据
    lcz_temperatures = {}
    var_sum=0
    i=0
    # 计算每一天的产电平均值
    while current_time < endtime:

        # 格式化时间
        Processing = current_time.strftime("%Y-%m-%d_%H_00_00")
        # print(Processing)
        # 生成要处理文件的名称
        wrfpath = f"{filepath}\\wrfout_d0{config.domain_index}_{Processing}"
        nc_file = Dataset(wrfpath, 'r')
        var_single = extract_var.extract_var_domain3(nc_file, 'EP_PV_URB3D')
        var_sum = var_single + var_sum
        i = i + 1

        current_time = current_time + time_step


    days=(i ) / 24
    print(f'共{i}个小时')
    print(f'共{days}天')
    var_avg = var_sum / days
# 现在返回每日的平均值
    return var_avg

# todo:计算每天一共产生多少电量,栅格平均值*面积
# def avg_elec_pv_area(time_scenario):
    # 现在获得了每天/每平均面积的电量，
    # 要获得在武汉市建成区的栅格数量
    # 上个方法种获得的*栅格数量*面积换算




# 这个方法可以选择   计算平均值的变量
def avg_choose_var(time_scenario,day_night,choose_var):
    """
    文件夹下的nc文件，
    选择适合时间段的文件
    :return:
    """
    # 运行前需要输入： 处理起止时间,日出时间6点，日落19点
    starttime = "2024-07-28_00"
    starttime = datetime.strptime(starttime, "%Y-%m-%d_%H")
    endtime = "2024-08-07_00"
    endtime = datetime.strptime(endtime, "%Y-%m-%d_%H")
    current_time = starttime

    # 定义时间步长（例如每小时）
    time_step = timedelta(hours=1)

    filepath = f"E:\\WRF\\WRFOUT\\{time_scenario}"
    # 现在需要多几个字典，分别存放不同情景下的 变量数据
    lcz_temperatures = {}
    var_sum=0
    i=0
    while current_time <= endtime:
        # 提取当前小时
        hour = current_time.hour
        # 时间记得加8,日出时间当地时间6点，那么对应WRFOUT中的时间-8，那就是22点
        if (day_night == "Nocturnal" and (hour >= sunset_time or hour < sunrise_time)) or \
                (day_night == "Diurnal" and sunrise_time <= hour < sunset_time):
            # 格式化时间，先循环
            Processing = current_time.strftime("%Y-%m-%d_%H_00_00")
            print(Processing)
            # 生成要处理文件的名称
            wrfpath = f"{filepath}\\wrfout_d0{config.domain_index}_{Processing}"
            nc_file = Dataset(wrfpath, 'r')
            var_single = extract_var.extract_var_domain3(nc_file,choose_var)
            var_sum=var_single+var_sum
            i=i+1

        current_time = current_time + time_step

    var_avg=var_sum/i
    return var_avg