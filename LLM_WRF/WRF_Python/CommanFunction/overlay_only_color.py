import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import numpy as np
from netCDF4 import Dataset
from matplotlib.colors import ListedColormap, BoundaryNorm
import geopandas as gpd
from Color import LCZ_Color
from Color import Gradient_color
import matplotlib.colors as mcolors

'''
    绘制图像：
      1.两个图层
      2.一个图层是温度，一个图层是用地
      3.指定值的 LANDUSE  是红色，其余值都是黑白
'''
def overlay_SpecialColor(landuse_file,special_val ,array_var, title, output_path=None):

    ncfile = Dataset(landuse_file, 'r')


    # 创建颜色映射和边界
    unique_values = list(range(1, 42))
    # [1.  2.  4.  5.  6.  7.  8.  9. 10. 11. 12. 14. 16. 17. 32. 33. 34. 35.
     # 36. 38. 39. 40.]

    colors=LCZ_Color.caterory_41
    for i in range(0,len(colors)):
        if i%3==0:
            colors[i]='black'
        elif i%3==1:
            colors[i] = 'grey'
        elif i % 3 == 2:
            colors[i] = 'white'
    colors[special_val+30-1]='red'

    cmap = ListedColormap(colors)
    normm = BoundaryNorm(unique_values + [max(unique_values) + 1], cmap.N)

    time_dim_name = "Time"
    num_times = len(ncfile.dimensions[time_dim_name])
    print(f"Number of time steps: {num_times}")

    process_var = ncfile.variables['LU_INDEX'][:]
    obj_var = ncfile.variables['LU_INDEX']
    values, counts = np.unique(obj_var,return_counts=True)

    units = obj_var.getncattr('units') if 'units' in obj_var.ncattrs() else ''
    # 假设你只对第一个时间步感兴趣，我们可以这样提取：
    process_var = process_var[0, :, :]  # 取第一个时间步

    # 读取维度数据
    lat = ncfile.variables['XLAT'][0, :, :]
    lon = ncfile.variables['XLONG'][0, :, :]

    # __________________________________
    # 然后处理温度
    vmin, vmax = np.nanmin(array_var), np.nanmax(array_var)
    if  vmin<0:
        norm = mcolors.TwoSlopeNorm(vmin=vmin, vcenter=0., vmax=vmax)
        DIY_color = Gradient_color.color_coolwarm()
    else:
        norm = mcolors.TwoSlopeNorm(vmin=vmin, vcenter=(vmin+vmax)/2,vmax=vmax)
        DIY_color = Gradient_color.color_onlywarm()

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    print(plt.colormaps())

# 可视化土地类型
    im_landuse = ax.imshow(process_var,
                   extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                   transform=ccrs.PlateCarree(),
                   cmap=cmap,
                   norm=normm,
                   interpolation='none',
                   origin='lower',
                   alpha=1,  # 设置透明度
                   zorder = 1)

    im_temp = ax.imshow(array_var,
                   extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                   transform=ccrs.PlateCarree(),
                   norm=norm,
                   cmap=DIY_color,
                   interpolation='none',
                   origin='lower',
                   zorder = 0
    )

    # 添加海岸线
    ax.coastlines()

    shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
    gdf = gpd.read_file(shapefile_path)
    gdf_filtered = gdf[gdf['ct_name'] == '武汉市']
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
    # cbar = plt.colorbar(im, orientation='horizontal', pad=0.07, fraction=0.045, shrink=0.9,label=f'{Deal_variable} ({units})')
    # cbar.set_label(f'{Deal_variable} ({units})', rotation=0)

    if output_path:
        plt.savefig(output_path, dpi=200, bbox_inches='tight')
    # 显示图形
    plt.show()

    # 关闭 NetCDF 文件
    ncfile.close()








