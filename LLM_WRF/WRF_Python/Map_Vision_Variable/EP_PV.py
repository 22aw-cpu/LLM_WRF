'''
目的：可视化太阳能光伏板情景的产生电的平均值
'''
from CommanFunction import Average
from CommanFunction import Vision
import netCDF4 as nc
import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
from matplotlib.colors import ListedColormap,BoundaryNorm
import geopandas as gpd
import matplotlib.colors as mcolors
from netCDF4 import Dataset
from Color import Gradient_color, LCZ_Color
def vision_Grid_avg(time_scenario,array_var,pic_title,process_var,out_path=None):
    units='Wh*m-2/day'
    # 这里的文件只是用来读取地理范围
    plt.rcParams['font.size'] = 18
    filepath = fr"E:\WRF\WRFOUT\{time_scenario}\wrfout_d03_2024-08-01_08_00_00"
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

    shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
    gdf = gpd.read_file(shapefile_path)
    gdf_filtered = gdf[gdf['ct_name'] == '武汉市']
    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=1.5,linestyle='-.', transform=ccrs.PlateCarree())

    # # 将 GeoDataFrame 转换为统一 CRS（确保与 PlateCarree 一致，即 EPSG:4326）
    # gdf_filtered = gdf_filtered.to_crs(epsg=4326)
    #
    # 创建掩膜：判断每个格点是否在武汉市内
    from shapely.geometry import Point
    # 方法2（推荐）：使用 vectorized 操作（更快）
    # 注意：如果 array_var 形状是 (ny, nx)，lon/lat 也应是 (ny, nx)
    points = gpd.GeoSeries([Point(x, y) for x, y in zip(lon.ravel(), lat.ravel())], crs="EPSG:4326")
    points_gdf = gpd.GeoDataFrame(geometry=points)
    # 空间连接：判断每个点是否在武汉市多边形内
    points_in_wuhan = gpd.sjoin(points_gdf, gdf_filtered, how='left', predicate='within')
    mask = ~points_in_wuhan['index_right'].isna().values.reshape(lat.shape)

    # 应用掩膜：武汉市外设为 np.nan（或 0）
    array_var_masked = np.where(mask, array_var, 0)  # 或者用 0：np.where(mask, array_var, 0)

    total_power_kWh = np.nansum(array_var_masked/1000 *0.2* 1e6)
    print(f'整个武汉市一天太阳能光伏板产生的电量{total_power_kWh:.2f} kWh')

    im = ax.imshow(array_var_masked,
                   extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                   transform=ccrs.PlateCarree(),
                   cmap=DIY_color,
                   interpolation='none',
                   origin='lower',
                   vmax=300,
                   vmin=0
                   )

    # 格式化数字（带千分位）
    energy_str = f"{total_power_kWh:,.0f} kWh"

    # 在图像左下角添加文本
    ax.text(0.02, 0.02, f"Total: {energy_str}",
            transform=ax.transAxes,
            fontsize=18,
            verticalalignment='bottom',
            horizontalalignment='left',
            bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8),
            zorder=10)
    # 添加海岸线
    ax.coastlines()

    # 设置标题
    plt.title(f"{pic_title}",pad=10)  #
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
    cbar = plt.colorbar(im, orientation='horizontal', pad=0.05, fraction=0.05, shrink=0.6,label=f'{process_var} ({units})')
    cbar.set_label(f' Electric  ({units})', rotation=0)

    # 自动保存图片
    if out_path:
        plt.savefig(out_path, dpi=200, bbox_inches='tight')
    # 显示图形
    plt.show()


time_scenario= "2024_PV",'C60LCZ60ecology_PV','C60LCZ60nature_PV','C60LCZ60fast_PV'
name= "PV_CTL",'PV_GW_EP','PV_GW_SD','PV_GW_ED'
i=3
name_scenario=name[i]
file_scenario=time_scenario[i]

var_caculate='EP_PV_URB3D'
unit_var='W*m-2'
output_path = fr'E:\study_idea\小论文\pic\elec\avg{var_caculate}_{file_scenario}'
title=f'{name_scenario}'
elec_avg_array=Average.avg_elec_pv(file_scenario)

vision_Grid_avg(file_scenario,elec_avg_array,title,var_caculate,output_path)

