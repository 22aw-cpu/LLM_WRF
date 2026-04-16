import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import matplotlib.colors as mcolors
import numpy as np
from netCDF4 import Dataset
import re
import os
from datetime import datetime, timedelta
import geopandas as gpd
#可视化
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
lake_color = '#DDA0DD'
non_lake_color = 'white'
def wet_globe(ncfile):
    time_dim_name = "Time"
    num_times = len(ncfile.dimensions[time_dim_name])
    # print(f"Number of time steps: {num_times}")

    var_p = ncfile.variables['P'][:]
    var_pb = ncfile.variables['PB'][:]# HFX显热,LH潜热
    var_q = ncfile.variables['Q2'][:]
    temp = ncfile.variables['T2'][:]

    # 假设你只对第一个时间步感兴趣，我们可以这样提取：
    var_p = var_p[0, 0,:, :]  # 取第一个时间步,第二个0表示地面
    var_pb = var_pb[0, 0, :, :]
    var_q= var_q[0,:, :]
    temp = temp[0, :, :]- 273.15

    P_total = (var_p + var_pb) / 100.0

    # 1. 从比湿计算实际水汽压 e (hPa)
    e_hpa = (var_q * P_total) / (0.622 + var_q)
    # print(e_hpa)

    es_hpa = 6.112 * np.exp(17.625 *temp / (temp + 243.04))
    # print(es_hpa)

    # 3. 计算相对湿度 RH (%)
    RH = (e_hpa / es_hpa) * 100

    # 确保 RH 在合理范围内
    RH = np.clip(RH, 0.1, 100)

    # 初始猜测值：湿球温度约等于露点温度
    e_pa = e_hpa * 100
    T_d = 243.04 * (np.log(e_pa / 611.2)) / (17.67 - np.log(e_pa / 611.2))
    Tw = T_d.copy()  # 初始猜测值设为露点温度


    # 迭代计算
    max_iterations = 100
    tolerance = 1e-3  # 收敛容差 (℃)

    for i in range(max_iterations):
        # 计算当前猜测的湿球温度对应的饱和水汽压
        e_s_Tw = 6.112 * np.exp(17.625 * Tw / (Tw + 243.04))

        # 计算实际水汽压 (hPa)
        e_actual = (RH / 100) * es_hpa

        # 计算新的湿球温度 (Magnus公式的反解)
        numerator = 1005 * temp * (P_total - e_actual)
        denominator = 2.5e6 * e_actual + 1005 * (temp - Tw)
        Tw = temp - numerator / denominator

        # 检查收敛性
        if np.max(np.abs(Tw - Tw)) < tolerance:
            break

    return Tw,RH

def wind_speed(ncfile):
    var_u = ncfile.variables['U10'][:]
    var_v = ncfile.variables['V10'][:]

    var_u = var_u[0, :, :]
    var_v = var_v[0, :, :]

    wind_s = np.sqrt(var_u ** 2 + var_v ** 2)


    return wind_s

def black_globe(ncfile):
    solar_rad = ncfile.variables['SWDOWN'][:]
    temp = ncfile.variables['T2'][:]


    solar_rad =solar_rad[0, :, :]
    temp = temp[0, :, :]- 273.15
    wind_s=wind_speed(ncfile)

    # 风速平方根，用于两个条件下的计算
    sqrt_wind = np.sqrt(wind_s)
    # 根据太阳辐射强度选择不同的计算公式
    t_black = np.where(
        solar_rad > 400,
        temp + 12.1 + 0.0067 * solar_rad - 2.40 * sqrt_wind,
        temp - 0.3 + 0.0256 * solar_rad - 0.18 * sqrt_wind
    )

    return t_black

def WBGT(ncfile):
    black_temp=black_globe(ncfile)
    Tw,RH=wet_globe(ncfile)

    temp = ncfile.variables['T2'][:]
    # 在这里将开尔文转换成了摄氏度
    temp = temp[0, :, :] - 273.15

    wbgt=0.7*Tw+0.2*black_temp+0.1*temp
    # print(wbgt)
    return wbgt

def vision_var(ncfile,var):
    # 读取维度数据
    lat = ncfile.variables['XLAT'][0, :, :]
    lon = ncfile.variables['XLONG'][0, :, :]

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    # print(plt.colormaps())
    # 绘制数据，增加颜色梯度
    levels = 40  # 增加颜色分级的数量
    CMAP=Set_Color()
    cf = plt.contourf(lon, lat, var, levels=levels, transform=ccrs.PlateCarree(), cmap= CMAP)
    lk = plt.contourf(lon, lat, var_lake, levels=[-0.5, 0.5, 1.5], transform=ccrs.PlateCarree(),colors=[non_lake_color, lake_color])
    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=2.5,linestyle=':', transform=ccrs.PlateCarree())

    # 添加海岸线
    ax.coastlines()


    # 设置标题
    plt.title(f" UTC+8")  # 2 Meter Temperature,TSK,Q2
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='gray', alpha=0.5, linestyle='--')
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签
    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(cf, orientation='horizontal', pad=0.07, fraction=0.045, shrink=0.9,label=f' ')
    cbar.set_label(f' ', rotation=0)

    # 显示图形
    plt.show()

    # 关闭 NetCDF 文件
    ncfile.close()


# shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
# gdf = gpd.read_file(shapefile_path)
# gdf_filtered = gdf[gdf['ct_name'] == '武汉市']
#
# lakepath=r'E:\study_idea\wrfout_Wuhan_removed'
# lake='LAKEMASK'
# LAKE_nc = Dataset(lakepath, 'r')
# var_lake = LAKE_nc.variables[lake][:]
# var_lake = var_lake[0, :, :]
#
#
# fullpath=r'E:\WRF\WRFOUT\2024_history\wrfout_d03_2024-07-28_00_00_00'
# ncfile = Dataset(fullpath, 'r')
#
# wbgt=WBGT(ncfile)
# vision_var(ncfile,wbgt)





