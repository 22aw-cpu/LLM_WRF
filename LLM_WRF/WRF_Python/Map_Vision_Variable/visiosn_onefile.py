import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import matplotlib.colors as mcolors
from netCDF4 import Dataset
import geopandas as gpd
import re
import os
from datetime import datetime, timedelta
from PIctureLayout import TidyLayout
#可视化
# 打开 WRF NetCDF 文件
shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
gdf = gpd.read_file(shapefile_path)
gdf_filtered = gdf[gdf['ct_name'] == '武汉市']
def Set_Color():
    colors_hex = [
        "#5a285b", "#533293", "#0562af", "#008fd2",
        "#00a6e6", "#00b8ee", "#00bef1", "#00beef",
        "#00b8bf", "#31b44e", "#8ac756", "#c8dc5c",
        "#fdec5e","#f9da60","#f2aa61","#ef7e5f",
        "#ea425d","#ee7eb2","#eeafcf","#f9d8e8"
    ]

    # 将16进制颜色码转换为RGB元组
    colors_rgb = [mcolors.hex2color(c) for c in colors_hex]
    # 创建自定义 ListedColormap
    cmap = mcolors.ListedColormap(colors_rgb, name='custom_cmap')
    return cmap

lake_color = '#f1d6ff'
non_lake_color = '#fdf9ff'

def Vision_Variable(filename,choose,lakepath,lake):
    ncfile = Dataset(filename, 'r')
    lakefile=Dataset(lakepath, 'r')

    around_var = lakefile.variables[lake][:]
    around_var = around_var[0, :, :]

    # 读取变量
    Deal_variable = choose

    time_dim_name = "Time"
    num_times = len(ncfile.dimensions[time_dim_name])
    print(f"Number of time steps: {num_times}")

    process_var = ncfile.variables[Deal_variable][:]  # HFX显热,LH潜热
    obj_var = ncfile.variables[Deal_variable]
    units = obj_var.getncattr('units') if 'units' in obj_var.ncattrs() else ''
    # 假设你只对第一个时间步感兴趣，我们可以这样提取：
    process_var = process_var[0, :, :]  # 取第一个时间步

    # 读取维度数据
    lat = ncfile.variables['XLAT'][0, :, :]
    lon = ncfile.variables['XLONG'][0, :, :]
    # 将温度从开尔文转换为摄氏度
    if units == 'K':
        process_var = process_var - 273.15
        units='℃'

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())



    # 绘制数据
    print(plt.colormaps())
    # 绘制数据，增加颜色梯度
    levels = 20  # 增加颜色分级的数量
    cf = plt.contourf(lon, lat, process_var, levels=levels, transform=ccrs.PlateCarree(), cmap=DIY_color)
    lk = plt.contourf(lon, lat, around_var, levels=[-0.5, 0.5, 1.5], transform=ccrs.PlateCarree(), colors=[non_lake_color, lake_color])
    # 添加海岸线
    ax.coastlines()

    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=2,linestyle='--', transform=ccrs.PlateCarree())
    # 设置标题
    plt.title(f" UTC+8")  # 2 Meter Temperature,TSK,Q2
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='gray', alpha=0.5, linestyle='--')
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签
    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(cf, orientation='horizontal', pad=0.07, fraction=0.045, shrink=0.9,label=f'{Deal_variable} ({units})')
    cbar.set_label(f'{Deal_variable} ({units})', rotation=0)


    # 显示图形
    plt.show()

    # 关闭 NetCDF 文件
    ncfile.close()

# 定义16进制颜色码列表
DIY_color=Set_Color()
fullpath=r'E:\WRF\WRFOUT\2024_history\wrfout_d03_2024-07-25_11_00_00'
lakepath=r'E:\study_idea\wrfout_Wuhan_removed'
choose_variable='LU_INDEX'

lake='LU_INDEX'
Vision_Variable(fullpath,choose_variable,lakepath,lake)




