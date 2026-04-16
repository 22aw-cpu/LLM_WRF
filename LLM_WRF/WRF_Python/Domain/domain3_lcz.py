import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import numpy as np
from netCDF4 import Dataset
from matplotlib.colors import ListedColormap, BoundaryNorm
import geopandas as gpd
from Color import LCZ_Color
from CoordinateProcess import coordinateToDecimalism
import matplotlib.patches as mpatches

'''
可视化 WRFOUT的中土地类型
打开 WRF NetCDF 文件
需要统计武汉市内的LCZ情况
'''


lake_color = '#DDA0DD'
non_lake_color = 'white'

def plot_wrf_domain_box(ax, color='red', linewidth=2):
    """
    读取WRF输出文件的地理范围，并在给定的ax上绘制矩形框。

    参数:
        filename (str): WRF输出文件的路径。
        ax (matplotlib.axes.Axes): 绘图的坐标轴。
        color (str): 矩形框的颜色。
        linewidth (int): 矩形框的线宽。
    """

    # 获取WRF区域的边界范围
    min_lat, max_lat = 30.30 , 30.89
    min_lon, max_lon = 113.96,114.48

    # 在地图上绘制矩形框
    ax.plot([min_lon, max_lon, max_lon, min_lon, min_lon],
            [min_lat, min_lat, max_lat, max_lat, min_lat],
            color=color, linewidth=linewidth,linestyle='--', transform=ccrs.PlateCarree())

    return ax
def Vision_Variable(filename,choose,lakepath,lake,title,output_path=None):
    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 15
    plt.rcParams['font.weight'] = 'bold'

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

    # 获取WRF区域的边界范围（用于限制Shapefile绘图范围）
    min_lat, max_lat = lat.min(), lat.max()
    min_lon, max_lon = lon.min(), lon.max()
    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())
    Obs_points = coordinateToDecimalism.deci_list

    Obs_pubpoints = coordinateToDecimalism.points_pub

    # 绘制数据
    print(plt.colormaps())

    # 使用 pcolormesh 绘制数据，并显示栅格边界
    im = ax.pcolormesh(lon, lat, process_var,
                       cmap=cmap,
                       norm=norm)  # 设置栅格边界的线宽
    im_edge = ax.pcolormesh(lon, lat, process_var,
                            facecolors='none',  # 不填充颜色
                            edgecolors='#00b100',
                            linewidth=0.5,
                            alpha=0.1)  # 设置边框的透明度,数值越小，可见度越低

    # 要标记的观测点索引
    point_indices = [6,16,3,9,5]

    point_pubindices = [0, 1, 2, 3]

    # 定义框的大小（单位：一个像素）
    pixel_width = lon[0, 1] - lon[0, 0]  # 经度方向一个像素的宽度（假设均匀网格）
    pixel_height = lat[1, 0] - lat[0, 0]  # 纬度方向一个像素的高度

    # 遍历每个要标记的点
    for idx in point_indices:
        pt_lon = Obs_points[idx][0]
        pt_lat = Obs_points[idx][1]

        # 查找最接近该 (lon, lat) 的网格点索引
        # 注意：lat 和 lon 是二维数组
        abs_diff = (np.abs(lat - pt_lat) + np.abs(lon - pt_lon))
        y_idx, x_idx = np.unravel_index(abs_diff.argmin(), abs_diff.shape)

        # 获取该像素左下角的坐标（用于 Rectangle）
        rect_lon = lon[y_idx, x_idx] - pixel_width / 2
        rect_lat = lat[y_idx, x_idx] - pixel_height / 2

        # 创建矩形框（宽高各为一个像素）
        rect = mpatches.Rectangle((rect_lon, rect_lat), pixel_width, pixel_height,
                                  linewidth=3, edgecolor='black', facecolor='none',
                                  transform=ccrs.PlateCarree(), linestyle='-')
        # ax.add_patch(rect)

        for idx in point_pubindices:
            pt_lon = Obs_pubpoints[idx][0]
            pt_lat = Obs_pubpoints[idx][1]

            # 查找最接近该 (lon, lat) 的网格点索引
            # 注意：lat 和 lon 是二维数组
            abs_diff = (np.abs(lat - pt_lat) + np.abs(lon - pt_lon))
            y_idx, x_idx = np.unravel_index(abs_diff.argmin(), abs_diff.shape)

            # 获取该像素左下角的坐标（用于 Rectangle）
            rect_lon = lon[y_idx, x_idx] - pixel_width / 2
            rect_lat = lat[y_idx, x_idx] - pixel_height / 2

            # 创建矩形框（宽高各为一个像素）
            rect = mpatches.Rectangle((rect_lon, rect_lat), pixel_width, pixel_height,
                                      linewidth=3, edgecolor='black', facecolor='none',
                                      transform=ccrs.PlateCarree(), linestyle='-')
            # ax.add_patch(rect)

    # plot_wrf_domain_box(ax)
    # 添加海岸线
    ax.coastlines()

    # gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=2.5,linestyle='-.', transform=ccrs.PlateCarree())
    # 设置标题
    plt.title(title,pad=10)


    # 控制经纬度格线的疏密：横竖各4条格线（均分）
    num_x_lines = 3
    num_y_lines = 3
    start_lon=113.996
    end_lon=114.781
    start_lat=30.2591
    end_lat=31.0384


    # 生成均匀分布的经度和纬度位置
    x_ticks = np.linspace(start_lon, end_lon, num_x_lines)
    y_ticks = np.linspace(start_lat, end_lat, num_y_lines)

    gl = ax.gridlines(draw_labels=True, linewidth=1, color='black', alpha=0.3, linestyle='--')
    # # 设置经纬度标签的字体大小
    # gl.xlabel_style = {'size': 12, 'color': 'black'}  # 修改这里的12为你想要的字体大小
    # gl.ylabel_style = {'size': 12, 'color': 'black'}  # 修改这里的12为你想要的字体大小
    # 控制经纬度格线的疏密
    gl.top_labels = False
    gl.right_labels = False
    # 设置网格线位置
    gl.xlocator = plt.FixedLocator(x_ticks)
    gl.ylocator = plt.FixedLocator(y_ticks)

    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(im, orientation='horizontal', pad=0.07, fraction=0.045, shrink=0.9,label=f'{Deal_variable} ({units})')
    cbar.set_label(f'{Deal_variable} ({units})', rotation=0)

    spine_width=1.5

    # 设置边框线宽
    for spine in ax.spines.values():
        spine.set_linewidth(spine_width)

    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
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
case_file='C24LCZ60_nature'#C24LCZ60_ecology,C24LCZ60_fast,C24LCZ60_nature,2024_History
filepath =fr"E:\WRF\WRFOUT\{case_file}\wrfout_d03_2024-07-26_00_00_00"

# Ecological Protection ,Sustainable Development, Economic Development,2024
# Land Types in 2060:Ecological Protection
pic_title=fr'Scenario:Economic Development'

output_path=fr'E:\study_idea\小论文\pic\{case_file}study_area_points.png'
# 运行前需要输入：  选择的变量
choose_variable='LU_INDEX'
Vision_Variable(filepath,choose_variable,lakepath,lake,pic_title,output_path)




