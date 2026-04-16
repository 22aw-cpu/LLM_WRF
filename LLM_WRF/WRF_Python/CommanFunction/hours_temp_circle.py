'''
将一个情景中的WRFOUT按每个小时 处理
    一个小时有很多文件，统计到一个词典中，键是LCZ类别，on_hour_LCZs
    对一个小时统计完成后，计算每个键的平均值，每个键会得到一个值，将这个值放到最终的字典中：hours_LCZs   一个LCZ最终对应24个值
'''
import os
from datetime import datetime, timedelta
from netCDF4 import Dataset
from  WRF_Python.CommanFunction import extract_var
from  WRF_Python.CommanFunction import Wuhan_Points
import  WRF_Python.CommanFunction
from WRF_Python.CommanFunction.Average import timerange_from_wrf_files
import config.config as config

config = config.Config()

def LCZ_tendays(time_scenario):
    """
    文件夹下的nc文件，
    选择适合时间段的文件
    不计算每小时的平均值
    :return:
    """
    # 构建文件路径
    filepath = os.path.join(config.wrf_data_path, time_scenario)
    
    # 使用timerange_from_wrf_files获取所有文件时间
    starttime, endtime, wrf_files = timerange_from_wrf_files(time_scenario)
    
    value_to_coords = Wuhan_Points.points_LCZ_landuse(time_scenario, 31, 40)
    # 假设 value_to_coords 是一个字典，键是数字类型
    value_to_coords = {int(k - 30): v for k, v in value_to_coords.items()}

    value_to_coords = dict(sorted(value_to_coords.items()))
    print('打印value_to_coords的key')
    print(value_to_coords.keys())
    LCZ_temp = {k: [] for k in value_to_coords.keys()}
    
    # 按小时分组处理
    for hour in range(0, 24):
        # 过滤出当前小时的文件
        hour_files = [f for f in wrf_files if f.hour == hour]
        
        for current_time in hour_files:
            # 格式化时间
            Processing= current_time.strftime("%Y-%m-%d_%H_%M_%S")
            # 生成要处理文件的名称
            wrfpath = f"{filepath}\wrfout_d0{config.domain_index}_{Processing}"

            nc_file = Dataset(wrfpath, 'r')
            # 提取温度，剔除不在武汉市类的，且按照LCZ类别存入字典
            result = extract_var.extract_T2_byLCZs(nc_file,value_to_coords,'T2')
            for key in result:
                #求每个键的平均值
                avg = sum(result[key]) / len(result[key])
                LCZ_temp[key].append(avg)

    return LCZ_temp

# 计算一个情景下，每个小时每个LCZ的平均温度，一个小时  一个LCZ  一个值
def LCZ_Hours(time_scenario, variable):
    """
    文件夹下的nc文件，
    选择适合时间段的文件
    :return:
    """
    filepath = os.path.join(config.wrf_data_path, time_scenario)
    # 使用timerange_from_wrf_files获取所有文件时间
    starttime, endtime, wrf_files = timerange_from_wrf_files(time_scenario)

    value_to_coords = Wuhan_Points.points_LCZ_landuse(time_scenario, 31, 40)
    # 假设 value_to_coords 是一个字典，键是数字类型（如整数或浮点数）
    value_to_coords = {int(k - 30): v for k, v in value_to_coords.items()}

    value_to_coords = dict(sorted(value_to_coords.items()))

    LCZ_hours_avg = {k: []for k in value_to_coords.keys()}

    # 按小时分组处理
    for hour in range(0, 24):
        # 过滤出当前小时的文件
        hour_files = [f for f in wrf_files if f.hour == hour]
        
        # 初始化一个新字典，所有键对应值设为None
        LCZ_temp = {k: [] for k in value_to_coords.keys()}
        
        for current_time in hour_files:
            # 格式化时间
            Processing= current_time.strftime("%Y-%m-%d_%H_%M_%S")
            # 生成要处理文件的名称
            wrfpath = f"{filepath}\wrfout_d0{config.domain_index}_{Processing}"

            nc_file = Dataset(wrfpath, 'r')
            # 提取温度，剔除不在武汉市类的，且按照LCZ类别存入字典
            result = extract_var.extract_T2_byLCZs(nc_file,value_to_coords,variable)
            for key in result:
                LCZ_temp[key].extend(result[key])

        for key, values in LCZ_temp.items():
            if values:
                avg = sum(values) / len(values)
                print(avg)
                # LCZ_hours_avg 键为LCZ类别，值是该LCZ类别下该小时平均温度
                LCZ_hours_avg[key].append(avg)

        # 计算所有 LCZ 类别和小时中的全局最大、最小值
        all_values = []
        for values in LCZ_hours_avg.values():
            all_values.extend(values)

        if all_values:
            max_val = max(all_values)
            min_val = min(all_values)
        else:
            max_val = None
            min_val = None

    # print(LCZ_hours_avg)
    return LCZ_hours_avg, max_val, min_val

def noLCZ_Hours(time_scenario):
    """
    计算指定情景下武汉市所有有效格点的每小时平均温度（不区分LCZ）
    :param time_scenario: 情景名称，如 "CTL", "URB", "EXP1" 等
    :return: 字典，键为时间字符串（如 "00:00"），值为该小时的平均温度
    """
    starttime = "2024-07-28"
    endtime = "2024-08-07"
    start_dt = datetime.strptime(starttime, "%Y-%m-%d")
    end_dt = datetime.strptime(endtime, "%Y-%m-%d")

    time_step = timedelta(days=1)

    # 获取武汉市所有有效格点坐标（合并所有LCZ）
    all_coords = []
    value_to_coords = Wuhan_Points.points_LCZ_landuse(time_scenario, 0, 41)
    for coords_list in value_to_coords.values():
        all_coords.extend(coords_list)
    all_coords = list(set(all_coords))  # 去重

    # 存储结果：键为时间字符串，值为温度列表（用于求平均）
    # 正确初始化：所有小时（00~23）都创建空列表
    hourly_temp_dict = {f"{(h + 8) % 24}": [] for h in range(24)}

    filepath = f"E:\\WRF\\WRFOUT\\{time_scenario}"

    # 遍历每一天
    current_day = start_dt
    while current_day <= end_dt:
        for hour in range(24):
            target_time = current_day + timedelta(hours=hour)

            # 超出结束时间则跳出
            if target_time > datetime.strptime("2024-08-07 00:00", "%Y-%m-%d %H:%M"):
                continue

            # 构造文件路径
            formatted_time = target_time.strftime("%Y-%m-%d_%H_00_00")
            wrfpath = f"{filepath}\\wrfout_d03_{formatted_time}"

            try:
                nc_file = Dataset(wrfpath, 'r')
                t2_data = nc_file.variables['T2'][0, :, :]-273.15  # 读取 T2 的第一个时间步 (south_north, west_east)
                local_time=(hour+8)%24
                time_key = f"{local_time}"

                # 提取所有有效格点的温度
                for lat_idx, lon_idx in all_coords:
                    if lat_idx < t2_data.shape[0] and lon_idx < t2_data.shape[1]:
                        temp_val = t2_data[lat_idx, lon_idx]
                        hourly_temp_dict[time_key].append(temp_val)
                nc_file.close()
            except Exception as e:
                print(f"Error reading {wrfpath}: {e}")

        current_day += time_step

    # 计算每小时的平均温度
    result_dict = {}
    for time_key, temps in hourly_temp_dict.items():
        if temps:
            avg_temp = sum(temps) / len(temps)
        else:
            avg_temp = None  # 或 float('nan')
        result_dict[time_key] = avg_temp

    return result_dict
# 这个对比上一个，可以选择变量
def LCZ_Hours_choose(time_scenario,choose):
    """
    文件夹下的nc文件，
    选择适合时间段的文件
    :return:
    """
    # 构建文件路径
    filepath = os.path.join(config.wrf_data_path, time_scenario)
    
    # 使用timerange_from_wrf_files获取所有文件时间
    starttime, endtime, wrf_files = timerange_from_wrf_files(time_scenario)
    
    value_to_coords = Wuhan_Points.points_LCZ_landuse(time_scenario, 31, 40)
    # 假设 value_to_coords 是一个字典，键是数字类型（如整数或浮点数）
    value_to_coords = {int(k - 30): v for k, v in value_to_coords.items()}

    value_to_coords = dict(sorted(value_to_coords.items()))

    LCZ_hours_avg = {k: []for k in value_to_coords.keys()}
    
    # 按小时分组处理
    for hour in range(0, 24):
        # 过滤出当前小时的文件
        hour_files = [f for f in wrf_files if f.hour == hour]
        
        # 初始化一个新字典，所有键对应值设为None
        LCZ_temp = {k: [] for k in value_to_coords.keys()}
        
        for current_time in hour_files:
            # 格式化时间
            Processing= current_time.strftime("%Y-%m-%d_%H_%M_%S")
            # 生成要处理文件的名称
            wrfpath = f"{filepath}\wrfout_d0{config.domain_index}_{Processing}"

            nc_file = Dataset(wrfpath, 'r')
            # 提取温度，剔除不在武汉市类的，且按照LCZ类别存入字典
            result = extract_var.extract_T2_byLCZs(nc_file,value_to_coords,choose)
            for key in result:
                LCZ_temp[key].extend(result[key])

        for key, values in LCZ_temp.items():
            if values:
                avg = sum(values) / len(values)
                print(avg)
                LCZ_hours_avg[key].append(avg)

    # print(LCZ_hours_avg)
    return LCZ_hours_avg