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
#绘制先计算WBGT,在绘制箱型图
#绘制某一个变量的箱型图

lake_color = '#DDA0DD'
non_lake_color = 'white'
def Vision_Variable(filename,choose):

    ncfile = Dataset(filename, 'r')
    lakefile = Dataset(lakepath, 'r')

    around_var = lakefile.variables[lake][:]
    around_var = around_var[0, :, :]

    # 创建颜色映射和边界
    unique_values = list(range(1, 42))
    # [1.  2.  4.  5.  6.  7.  8.  9. 10. 11. 12. 14. 16. 17. 32. 33. 34. 35.
     # 36. 38. 39. 40.]

    colors=LCZ_Color.caterory_41
    cmap = ListedColormap(colors)
    norm = BoundaryNorm(unique_values + [max(unique_values) + 1], cmap.N)

    # 读取变量
    Deal_variable = choose

    time_dim_name = "Time"
    num_times = len(ncfile.dimensions[time_dim_name])
    print(f"Number of time steps: {num_times}")

    process_var = ncfile.variables[Deal_variable][:]  # HFX显热,LH潜热
    obj_var = ncfile.variables[Deal_variable]
    values, counts = np.unique(obj_var,return_counts=True)
    # 计算总数量
    total_count = np.sum(counts)

    # 计算比例
    value_proportions = counts / total_count

    # 打印每个值及其对应的比例
    for value, proportion in zip(values, value_proportions):
        print(f"Value: {value}, Proportion: {proportion:.2%}")
    # print(unique_values)


    units = obj_var.getncattr('units') if 'units' in obj_var.ncattrs() else ''
    # 假设你只对第一个时间步感兴趣，我们可以这样提取：
    process_var = process_var[0, :, :]  # 取第一个时间步

    # 读取维度数据
    lat = ncfile.variables['XLAT'][0, :, :]
    lon = ncfile.variables['XLONG'][0, :, :]
    # 将温度从开尔文转换为摄氏度

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    print(plt.colormaps())

    im = ax.imshow(process_var,
                   extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                   transform=ccrs.PlateCarree(),
                   cmap=cmap,
                   norm=norm,
                   interpolation='none',
                   origin='lower')
    lk = plt.contourf(lon, lat, around_var, levels=[-0.5, 0.5, 1.5], transform=ccrs.PlateCarree(), colors=[non_lake_color, lake_color])

    # 标出 value_to_coords 中的点
    if 39 in value_to_coords:
        coords_32 = value_to_coords[39]
        color = 'black'  # 你可以选择一个固定颜色，比如红色
        for coord in coords_32:
            row, col = coord
            plt.scatter(lon[row, col], lat[row, col],
                        color=color,
                        label='Value 32',
                        transform=ccrs.PlateCarree(),
                        s=5)  # s 是点的大小

    # 添加海岸线
    ax.coastlines()

    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=2.5,linestyle=':', transform=ccrs.PlateCarree())
    # 设置标题
    plt.title(f" UTC+8")
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='gray', alpha=0.5, linestyle='--')
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签
    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(im, orientation='horizontal', pad=0.07, fraction=0.045, shrink=0.9,label=f'{Deal_variable} ({units})')
    cbar.set_label(f'{Deal_variable} ({units})', rotation=0)

    output_path=r'E:\study_idea\小论文\pic\LULC'
    # plt.savefig(output_path, dpi=300, bbox_inches='tight')
    # 显示图形
    plt.show()

    # 关闭 NetCDF 文件
    ncfile.close()

def extract_T2_temperatures(ncfile,value_to_coords):
    """
    根据给定的坐标字典和T2温度数组，提取对应坐标的温度值。

    参数:
    - value_to_coords: dict, 键为特定值，值为包含(row, col)元组的列表。
    - T2: 2D numpy array, 包含不同位置的温度值。

    返回:
    - 一个新的字典，键为原始值，值为对应的T2温度组成的列表。
    """
    var_wbgt=caculate_WBGT.WBGT(ncfile)

    result = {}

    for key, coords in value_to_coords.items():
        temperatures = [var_wbgt[row, col] for coord in coords for row, col in [coord]]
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
        print(f"  {choose}_{day_night}_Max: {max_val:.2f} K")
        print(f"  {choose}_{day_night}_Min: {min_val:.2f} K")
        print(f"  {choose}_{day_night}_Mean: {mean_val:.2f} K")
        print(f"  {choose}_{day_night}_Median: {median_val:.2f} K")
        print("-" * 40)

    # 将结果写入 Excel 的 'history' sheet
    excel_path='E:\study_idea\小论文\LCZ_变量统计.xlsx'

    df_new = pd.DataFrame(results)

    # 如果文件存在，读取并合并
    if os.path.exists(excel_path):
        df_existing = pd.read_excel(excel_path, sheet_name=time_scenario)
        # df.merge是合并两个df,on表示对齐，how='left' 表示保留 df_existing 中所有的行
        df_combined = df_existing.merge(df_new, on="LCZ Class", how='left')
    # 写回 Excel
    with pd.ExcelWriter(excel_path, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
        df_combined.to_excel(writer, sheet_name=time_scenario, index=False)

    print(f"✅ 已将 {choose}_{day_night} 列添加至 {time_scenario} 表中")


lakepath=r'E:\study_idea\wrfout_Wuhan_removed'
lake='LAKEMASK'
LAKE_nc = Dataset(lakepath, 'r')
var_lake = LAKE_nc.variables[lake][:]
var_lake = var_lake[0, :, :]

shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
gdf = gpd.read_file(shapefile_path)
gdf_filtered = gdf[gdf['ct_name'] == '武汉市']

fullpath=r'E:\WRF\WRFOUT\2024_history\wrfout_d03_2024-07-28_00_00_00'
ncfile = Dataset(fullpath, 'r')
var_urban = ncfile.variables['LU_INDEX'][:]
var_urban = var_urban[0, :, :]
# 获取经纬度信息，方便坐标点转换成经纬度
lat = ncfile.variables['XLAT'][0, :, :]
lon = ncfile.variables['XLONG'][0, :, :]

# 查找值在 30 到 40 之间的位置
rows, cols = np.where(np.logical_and(var_urban >30, var_urban <= 40))

# 创建字典：键是 LU_INDEX 值，值是对应的 (row, col) 坐标列表
value_to_coords = {}
# 筛选出LCZ1-10的点
for row, col in zip(rows, cols):
    value = var_urban[row, col]#提取在row,col的值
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
lcz_temperatures = {}

choose='T2'
# 运行前需要输入： 处理起止时间,日出时间6点，日落19点
starttime="2024-07-28_00"
starttime=datetime.strptime(starttime, "%Y-%m-%d_%H")
endtime="2024-08-07_00"
endtime=datetime.strptime(endtime, "%Y-%m-%d_%H")
current_time = starttime

# 定义时间步长（例如每小时）
time_step = timedelta(hours=1)
# 运行前需要输入：  文件路径
# time_scenario= "2024_History",'C60LCZ24',
# 'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast'
#  C60LCZ60_ecology,C60LCZ60_fast,C60LCZ60_nature
# C60LCZ60fast_CR,C60LCZ60fast_GR,C60LCZ60fast_PV
time_scenario= "2024_History"
day_night="nocturnal"#diurnal日间，nocturnal夜间
filepath =f"E:\\WRF\\WRFOUT\\{time_scenario}"

while current_time <= endtime:
    # 提取当前小时
    hour = current_time.hour
    # 时间记得加8,日出时间当地时间6点，那么对应WRFOUT中的时间-8，那就是22点
    if (day_night == "nocturnal" and 11 <= hour < 22) or \
            (day_night == "diurnal" and (hour >= 22 or hour < 11)):
        # 格式化时间，先循环
        Processing = current_time.strftime("%Y-%m-%d_%H_00_00")
        wrfpath = f"{filepath}\wrfout_d03_{Processing}"
        nc_file = Dataset(wrfpath, 'r')
        print(Processing)
        temp_results=extract_T2_temperatures(nc_file,value_to_coords)

        for key, temps in temp_results.items():
            if key not in lcz_temperatures:
                lcz_temperatures[key] = []
            lcz_temperatures[key].extend(temps)

    current_time = current_time + time_step

# 准备数据用于绘图
data = []
labels = []

# 获取并排序键值
sorted_keys = sorted(lcz_temperatures.keys())

# 打印每个键有多少值
for key in sorted_keys:
    print(f"{key} 有 {len(lcz_temperatures[key])} 个值")
for key in sorted_keys:
    temps = lcz_temperatures[key]
    data.append(temps)
    labels.append(f'LCZ {int(key) - 30}')

statis_group(lcz_temperatures)

colors = ['#cd0000', '#fb0000', '#be4b00', '#f76700', '#ff9b56', '#bdbdbd', '#fecdac', '#565253']

# 创建箱型图
fig, ax = plt.subplots(figsize=(8, 8))
bp = ax.boxplot(data, labels=labels, patch_artist=True,widths=0.3)

# 设置每个箱子的颜色
for patch, color in zip(bp['boxes'], colors):
    patch.set_facecolor(color)

means = [np.mean(d) for d in data]
positions = np.arange(1, len(data) + 1)
ax.scatter(positions, means, color='green', marker='^', zorder=3)  # 使用红色'x'标记表示平均值

# 设置标题和标签
plt.title(f'{day_night} {choose} Distribution by LCZ Class')
plt.xlabel('LCZ Class')
plt.ylabel(f'{choose} (℃)')
plt.xticks(rotation=45)  # 旋转x轴标签以防止重叠

# 显示图形
plt.tight_layout()
output_path = fr'E:\study_idea\小论文\pic\{time_scenario}_{choose}_{day_night}'
# plt.savefig(output_path, dpi=300, bbox_inches='tight')
plt.show()