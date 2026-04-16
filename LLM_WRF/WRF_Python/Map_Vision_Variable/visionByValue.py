import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import numpy as np
from netCDF4 import Dataset
from matplotlib.colors import ListedColormap, BoundaryNorm
import geopandas as gpd
from Color import LCZ_Color

'''
可视化 WRFOUT的中土地类型
打开 WRF NetCDF 文件
需要统计武汉市内的LCZ情况
'''


lake_color = '#DDA0DD'
non_lake_color = 'white'

def Vision_Variable(filename,choose,lakepath,lake,title,output_path=None):

    ncfile = Dataset(filename, 'r')
    lakefile = Dataset(lakepath, 'r')

    # around_var = lakefile.variables[lake][:]
    # around_var = around_var[0, :, :]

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
    # lk = plt.contourf(lon, lat, around_var, levels=[-0.5, 0.5, 1.5], transform=ccrs.PlateCarree(), colors=[non_lake_color, lake_color])
    # 标记值为36的位置为黑点
    # mask = (process_var == 36)
    # lons, lats = np.meshgrid(lon, lat)
    # ax.plot(lons[mask], lats[mask], 'k.', markersize=2, transform=ccrs.PlateCarree())
    # 添加海岸线
    ax.coastlines()

    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=2.5,linestyle='-.', transform=ccrs.PlateCarree())
    # 设置标题
    plt.title(title)
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='gray', alpha=0.5, linestyle='--')
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签

    # 控制经纬度格线的疏密
    gl.xlocator = plt.FixedLocator([113.8, 114.2, 114.6, 115.0])  # 设置经度格线的位置
    gl.ylocator = plt.FixedLocator([30, 30.4, 30.8, 31.2])  # 设置纬度格线的位置

    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(im, orientation='horizontal', pad=0.07, fraction=0.045, shrink=0.9,label=f'{Deal_variable} ({units})')
    cbar.set_label(f'{Deal_variable} ({units})', rotation=0)

    if output_path:
        plt.savefig(output_path, dpi=200, bbox_inches='tight')
    # 显示图形
    plt.show()

    # 关闭 NetCDF 文件
    ncfile.close()

shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
gdf = gpd.read_file(shapefile_path)
gdf_filtered = gdf[gdf['ct_name'] == '武汉市']

lakepath=r'E:\study_idea\wrfout_Wuhan_removed'
lake='LAKEMASK'

# 定义16进制颜色码列表
case_file='2024_History'#C24LCZ60_ecology,C24LCZ60_fast,C24LCZ60_nature,2024_History
filepath =fr"E:\WRF\WRFOUT\{case_file}\wrfout_d03_2024-07-26_00_00_00"

# Ecological Protection ,Rapid Development, Natural Development,2024
# Land Types in 2060:Ecological Protection
pic_title='Land Types in 2024'

output_path=fr'E:\study_idea\小论文\pic\{case_file}_types.png'
# 运行前需要输入：  选择的变量
choose_variable='LU_INDEX'
Vision_Variable(filepath,choose_variable,lakepath,lake,pic_title)