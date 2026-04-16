import netCDF4 as nc
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import geopandas as gpd
import numpy as np

from CoordinateProcess import coordinateToDecimalism


def scatter_point(lat,lon):
    # 绘制中间一个点外面一个圈的形式
    ax.scatter(lat, lon,
               s=100,  # 外圈大小
               facecolors='none',  # 空心圆
               edgecolors='red',
               marker='o',
               linewidth=1,
               transform=ccrs.PlateCarree(),
               zorder=5)

    ax.scatter(lat, lon,
               s=10,  # 中间点大小
               color='red',
               marker='o',
               transform=ccrs.PlateCarree(),
               zorder=6)
# 读取WRF输出文件
filename = r'E:\WRF\WRFOUT\2024_history\wrfout_d03_2024-07-26_00_00_00'
ncfile = nc.Dataset(filename)

# 使用你提供的方法获取经纬度变量
lats_var = ncfile.variables['XLAT'][0, :, :]
lons_var = ncfile.variables['XLONG'][0, :, :]

# 获取WRF区域的边界范围（用于限制Shapefile绘图范围）
min_lat, max_lat = lats_var.min(), lats_var.max()
min_lon, max_lon = lons_var.min(), lons_var.max()

# 读取Shapefile
shapefile_path = r'E:\卫星数据\SHP\City\city.shp'
gdf = gpd.read_file(shapefile_path)
print(gdf.columns)

shapefile_district = r'E:\卫星数据\SHP\District\district.shp'
gdf_district = gpd.read_file(shapefile_district)
print(gdf_district.columns)

Obs_points=coordinateToDecimalism.deci_list

# 创建绘图环境
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(1, 1, 1, projection=ccrs.PlateCarree())  # 使用PlateCarree投影

# 设置显示范围为WRF模拟区域
ax.set_extent([min_lon, max_lon, min_lat, max_lat], crs=ccrs.PlateCarree())

# 绘制Shapefile边界
gdf.boundary.plot(ax=ax, edgecolor='black', linewidth=0.2,linestyle='-', transform=ccrs.PlateCarree())

gdf_district.boundary.plot(ax=ax, edgecolor='black', linewidth=0.2,linestyle='-', transform=ccrs.PlateCarree())

# scatter_point(Obs_points[1][0],Obs_points[1][1])
# scatter_point(Obs_points[2][0],Obs_points[2][1])
# scatter_point(Obs_points[5][0],Obs_points[5][1])
# scatter_point(Obs_points[6][0],Obs_points[6][1])
# scatter_point(Obs_points[16][0],Obs_points[16][1])

# 筛选出 ct_name 是 "武汉市" 的行（注意字段名是否正确，如不是 ct_name，请改为正确的列名）
wuhan = gdf[gdf['ct_name'] == '武汉市']

# 如果找到了武汉市，则绘制其面状图形并填充颜色
if not wuhan.empty:
    wuhan.plot(ax=ax, color='#DDA0DD', edgecolor='black', linewidth=1.5, linestyle=':',transform=ccrs.PlateCarree(), label='武汉市')

# 添加标题和网格线（可选）
ax.set_title("Study Area", fontsize=14)

# 添加网格线并设置只在左边和下边显示经纬度标签
# 控制经纬度格线的疏密：横竖各4条格线（均分）
num_x_lines = 4
num_y_lines = 4

# 生成均匀分布的经度和纬度位置
x_ticks = np.linspace(min_lon, max_lon, num_x_lines)
y_ticks = np.linspace(min_lat, max_lat, num_y_lines)
gl = ax.gridlines(draw_labels=True, linewidth=1, color='black', alpha=0.3, linestyle='--')
# 控制经纬度格线的疏密
gl.top_labels = False
gl.right_labels = False
# 设置网格线位置
gl.xlocator = plt.FixedLocator(x_ticks)
gl.ylocator = plt.FixedLocator(y_ticks)

output_path=r'E:\study_idea\小论文\pic\StudyArea'
plt.savefig(output_path, dpi=200, bbox_inches='tight')
plt.show()