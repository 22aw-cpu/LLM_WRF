from datetime import datetime, timedelta
import os
import numpy as np
from netCDF4 import Dataset
import pandas as pd
from CoordinateProcess import coordinateToDecimalism


# 功能：将所有wrfout的文件中的特定坐标的变量数据导出excel
# 创建一个函数来找到最接近的网格点

def find_nearest(array, value):
    idx = (np.abs(array - value)).argmin()
    return idx

# 定义开始时间和结束时间,此处是wrfout文件的时间，未矫正的时间，年   月    日  时   分   秒
# 2024年模拟时间 2024，8，1，0，0，到 2024,8,6,0,0
# 2035年处理时间 2035，8，3，0，0，到 2035,8,8,0,0
start_time = datetime(2024, 7, 28, 0, 0, 0)
end_time = datetime(2024, 8, 7, 0, 0, 0)

time_scenario= "2024_History"

choose_variable='T2'
# 计算时间差，以小时为单位
delta = timedelta(hours=1)

# 创建一个空列表来保存文件名
filenames = []

# 生成所有可能的文件名
current_time = start_time
while current_time <= end_time:
    filename = f"wrfout_d03_{current_time.strftime('%Y-%m-%d_%H_%M_%S')}"
    filenames.append(filename)#添加到filenames几何中
    current_time += delta #delta是时间间隔

# WRF的输出文件地址
base_dir = f"E:\\WRF\\WRFOUT\\{time_scenario}" # 更改此处以指向文件所在目录
temperatures=[]
times_series=[]

Obs_points=coordinateToDecimalism.deci_list
i=0
for obs_lon,obs_lat in Obs_points:
    Obs_place=coordinateToDecimalism.places[i]
    # 遍历文件名并处理文件
    for filename in filenames:     #判断目录下的文件是不是与生成的文件名集合相符
        full_path = os.path.join(base_dir, filename)#full_path就是要处理的文件的完整路径
        if os.path.exists(full_path):
            print(f"正在处理{full_path}")
            time_wrf=filename[16:24]
            print(time_wrf)
            # 解析时间字符串
            date_time_obj = datetime.strptime(time_wrf, "%m-%d_%H")
            # 转换为 CST 时间
            cst_time = date_time_obj + timedelta(hours=8)
            # 格式化时间字符串
            formatted_time = cst_time.strftime("%m/%d/%H")
            print(formatted_time)
            times_series.append(formatted_time)
            print(f"UTC时间{formatted_time}时")
            ncfile = Dataset(full_path, 'r')

            # 读取变量
            t2 = ncfile.variables[choose_variable][:]

            # 假设你只对第一个时间步感兴趣，我们可以这样提取：
            t2 = t2[0, :, :]  # 取第一个时间步

            # 读取维度数据
            lat = ncfile.variables['XLAT'][0, :, :]
            lon = ncfile.variables['XLONG'][0, :, :]

            # # 地理坐标转换为十进制度数
            # latitude = 30 + 31 / 60 + 29 / 3600
            # longitude = 114 + 20 / 60 + 42 / 3600


            # 找到最接近的网格点的索引
            lat_idx = find_nearest(lat.flatten(), obs_lat)
            lon_idx = find_nearest(lon.flatten(), obs_lon)

            # 确保 lat_idx 和 lon_idx 是二维数组的索引
            lat_idx, lon_idx = np.unravel_index(lat_idx, lat.shape)
            _, lon_idx = np.unravel_index(lon_idx, lon.shape)

            # 提取温度值
            temperature_at_query = t2[lat_idx, lon_idx]
            Celsius=temperature_at_query-273.15
            temperatures.append(Celsius)

            print(f"坐标({obs_lat:.6f}, {obs_lon:.6f}) 处的2m高度的气温是{Celsius:.2f} ℃")


        else:
            print(f"警告：文件 {full_path} 不存在。")

    print("所有文件处理完毕。")
    print(len(temperatures))
    # 将列表转换为 DataFrame
    df = pd.DataFrame({'Time':times_series, f'{time_scenario}气温':temperatures})
    # 构建文件夹路径
    folder_path = fr'E:\WRF\EXCEL\{time_scenario}'

    # 检查文件夹是否存在，不存在则创建
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print(f"已创建文件夹: {folder_path}")
    else:
        print(f"文件夹已存在: {folder_path}")

    # 构建完整的文件路径
    output_path = fr'{folder_path}\{Obs_place}_{choose_variable}.xlsx'

    # 导出到 Excel 文件
    df.to_excel(output_path, index=False)

    # 清空列表，准备处理下一个观测点的数据
    del temperatures[:]
    del times_series[:]

    i=i+1