'''
目的：可视化一个情景的平均值
'''
from CommanFunction import Average
from CommanFunction import Vision
from datetime import datetime, timedelta
from netCDF4 import Dataset
from CommanFunction import extract_var
import CommanFunction
import netCDF4 as nc
import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
from matplotlib.colors import ListedColormap,BoundaryNorm
import geopandas as gpd
import matplotlib.colors as mcolors
from netCDF4 import Dataset
from Color import Gradient_color, LCZ_Color

def avg_nc_domain1(time_scenario,day_night):
    """
    todo：文件夹下的nc文件，
            选择适合时间段的文件（区分日夜）
    :return:
    """
    # 运行前需要输入： 处理起止时间,日出时间6点，日落19点
    starttime = "2024-07-28_00"
    starttime = datetime.strptime(starttime, "%Y-%m-%d_%H")
    endtime = "2024-07-28_00"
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
        if (day_night == "Nocturnal" and 11 <= hour < 22) or \
                (day_night == "Diurnal" and (hour >= 22 or hour < 11)):
            # 格式化时间，先循环
            Processing = current_time.strftime("%Y-%m-%d_%H_00_00")
            print(Processing)
            # 生成要处理文件的名称
            wrfpath = f"{filepath}\wrfout_d01_{Processing}"
            nc_file = Dataset(wrfpath, 'r')
            var_single = extract_var.extract_var_domain3(nc_file,'T2')
            var_sum=var_single+var_sum
            i=i+1

        current_time = current_time + time_step

    var_avg=var_sum/i
    return var_avg

def vision_Grid_avg(time_scenario,array_var,pic_title,process_var,units,out_path=None):
    # 这里的文件只是用来读取地理范围
    plt.rcParams['font.size'] = 18
    filepath = fr"E:\WRF\WRFOUT\{time_scenario}\wrfout_d01_2024-08-01_00_00_00"
    lonlat_nc = nc.Dataset(filepath)

    vmin, vmax = np.nanmin(array_var), np.nanmax(array_var)
    # norm = mcolors.TwoSlopeNorm(vmin=vmin,vmax=vmax)

    # 读取维度数据
    lat = lonlat_nc.variables['XLAT'][0, :, :]
    lon = lonlat_nc.variables['XLONG'][0, :, :]

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    print(plt.colormaps())

    DIY_color = Gradient_color.Color_pur()




    im = ax.imshow(array_var,
                   extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                   transform=ccrs.PlateCarree(),
                   cmap='coolwarm',
                   interpolation='none',
                   origin='lower'
                   )

    # 添加海岸线
    ax.coastlines()

    shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
    gdf = gpd.read_file(shapefile_path)
    gdf_filtered = gdf[gdf['ct_name'] == '武汉市']
    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=1.5,linestyle='-.', transform=ccrs.PlateCarree())

    # 设置标题
    plt.title(f"{pic_title}",pad=10)  # 2 Meter Temperature,TSK,Q2
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='white', alpha=0.5, linestyle='--')
    # 控制经纬度格线的疏密

    # 设置经纬度标签的字体大小
    gl.xlocator = plt.FixedLocator([113.8, 114.2, 114.6, 115.0])  # 设置经度格线的位置
    gl.ylocator = plt.FixedLocator([30, 30.4, 30.8, 31.2])  # 设置纬度格线的位置
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签
    gl.left_labels = False  # 不显示右侧的经度标签
    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(im, orientation='horizontal', pad=0.05, fraction=0.05, shrink=0.5,label=f'{process_var} ({units})')
    cbar.set_label(f'{process_var}  ({units})', rotation=0)

    # 自动保存图片
    if out_path:
        plt.savefig(out_path, dpi=200, bbox_inches='tight')
    # 显示图形
    plt.show()
# time_scenario= "2024_History",'C60LCZ24','C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast'
file_scenario='2024_History'
day_or_night='Diurnal' #Nocturnal,Diurnal
var_caculate='T2'
unit_var='℃'
output_path = fr'E:\study_idea\小论文\pic\map_t\{day_or_night}_avg{var_caculate}_{file_scenario}'
title=f'(a){day_or_night} Average T2 in CTL'
t2_avg_array=avg_nc_domain1(file_scenario,day_or_night)

vision_Grid_avg(file_scenario,t2_avg_array,title,var_caculate,unit_var)
