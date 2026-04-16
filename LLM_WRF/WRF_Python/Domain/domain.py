import netCDF4 as nc
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import geopandas as gpd
import numpy as np

from CommanFunction.Gis_ticks_connections import draw_tick_connections


def plot_wrf_domain_box(filename, ax, color='red', linewidth=2):
    """
    读取WRF输出文件的地理范围，并在给定的ax上绘制矩形框。

    参数:
        filename (str): WRF输出文件的路径。
        ax (matplotlib.axes.Axes): 绘图的坐标轴。
        color (str): 矩形框的颜色。
        linewidth (int): 矩形框的线宽。
    """
    # 打开WRF输出文件
    ncfile = nc.Dataset(filename)

    # 获取经纬度信息
    lats_var = ncfile.variables['XLAT'][0, :, :]
    lons_var = ncfile.variables['XLONG'][0, :, :]

    # 获取WRF区域的边界范围
    min_lat, max_lat = lats_var.min(), lats_var.max()
    min_lon, max_lon = lons_var.min(), lons_var.max()

    # 在地图上绘制矩形框
    ax.plot([min_lon, max_lon, max_lon, min_lon, min_lon],
            [min_lat, min_lat, max_lat, max_lat, min_lat],
            color=color, linewidth=linewidth,linestyle='--', transform=ccrs.PlateCarree())

    return ax

# 读取WRF输出文件
filename = r'E:\WRF\WRFOUT\2024_history\wrfout_d01_2024-07-26_00_00_00'
ncfile = nc.Dataset(filename)

# 使用你提供的方法获取经纬度变量
lats_var = ncfile.variables['XLAT'][0, :, :]
lons_var = ncfile.variables['XLONG'][0, :, :]

# 获取WRF区域的边界范围（用于限制Shapefile绘图范围）
min_lat, max_lat = lats_var.min(), lats_var.max()
min_lon, max_lon = lons_var.min(), lons_var.max()

plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 12

# 读取Shapefile
shapefile_path = r'E:\卫星数据\SHP\Province\province.shp'
gdf = gpd.read_file(shapefile_path)

shapefile_city = r'E:\卫星数据\SHP\City\city.shp'
gdf_city = gpd.read_file(shapefile_city)
print(gdf_city.columns)
# 创建绘图环境
fig = plt.figure()
ax = fig.add_subplot(1, 1, 1, projection=ccrs.PlateCarree())  # 使用PlateCarree投影

# 设置显示范围为WRF模拟区域
ax.set_extent([min_lon, max_lon, min_lat, max_lat], crs=ccrs.PlateCarree())

# 绘制Shapefile边界
gdf.boundary.plot(ax=ax, edgecolor='black', linewidth=1.2,linestyle=':', transform=ccrs.PlateCarree())
gdf_city.boundary.plot(ax=ax, edgecolor='black', linewidth=0.1,linestyle='-', transform=ccrs.PlateCarree())
# 添加标题和网格线（可选）
ax.set_title("WRF Domain", fontsize=14)

# 设置经纬度格点



# 添加网格线并设置只在左边和下边显示经纬度标签
gl = ax.gridlines(draw_labels=True, linewidth=1, color='black', alpha=0.3, linestyle='--')
gl.top_labels = False
gl.right_labels = False
# 控制经纬度格线的疏密：横竖各4条格线（均分）
num_x_lines = 4
num_y_lines = 4

# 生成均匀分布的经度和纬度位置
x_ticks = np.linspace(min_lon, max_lon, num_x_lines)
y_ticks = np.linspace(min_lat, max_lat, num_y_lines)

# fontsize=10
# # 设置经纬度标签的字体大小
# gl.xlabel_style = {'size': fontsize, 'color': 'black'}  # 修改这里的12为你想要的字体大小
# gl.ylabel_style = {'size': fontsize, 'color': 'black'}  # 修改这里的12为你想要的字体大小

# 控制经纬度格线的疏密
# 设置网格线位置
gl.xlocator = plt.FixedLocator(x_ticks)
gl.ylocator = plt.FixedLocator(y_ticks)

domain2_filename=r'E:\WRF\WRFOUT\2024_history\wrfout_d02_2024-07-26_00_00_00'
domain3_filename=r'E:\WRF\WRFOUT\2024_history\wrfout_d03_2024-07-26_00_00_00'

# 绘制额外WRF文件的地理范围框
plot_wrf_domain_box(domain2_filename, ax, color='black', linewidth=1.5)
plot_wrf_domain_box(domain3_filename, ax, color='black', linewidth=1.5)

# 设置边框线宽
spine_width=2

# 设置边框线宽
for spine in ax.spines.values():
    spine.set_linewidth(spine_width)


output_path=r'E:\study_idea\小论文\pic\WRF_Domain'
plt.savefig(output_path, dpi=200, bbox_inches='tight')
plt.show()