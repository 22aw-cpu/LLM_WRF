import os

import netCDF4 as nc
import numpy as np
import matplotlib

from config.config import Config

matplotlib.use('Agg')  # 强制使用无头(headless)后台渲染后端
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
from matplotlib.colors import ListedColormap,BoundaryNorm
import geopandas as gpd
import matplotlib.colors as mcolors
from netCDF4 import Dataset
from WRF_Python.Color import Gradient_color, LCZ_Color



conf = Config()
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 21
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

def Gradient_Color():
    colors_hex = [
        "#fbeee6", '#f6ddcc','#edbb99','#e59866',
        '#dc7633','#d35400','#ba4a00','#a04000',
        '#873600','#6e2c00'
    ]

    # 将16进制颜色码转换为RGB元组
    colors_rgb = [mcolors.hex2color(c) for c in colors_hex]
    # 创建自定义 ListedColormap
    cmap = mcolors.ListedColormap(colors_rgb, name='custom_cmap')
    return cmap

def vision_one_color(time_scenario,array_var,pic_title,process_var,units,out_path=None):
    # 这里的文件只是用来读取地理范围
    filepath = fr"E:\WRF\WRFOUT\{time_scenario}\wrfout_d03_2024-08-01_08_00_00"
    lonlat_nc = nc.Dataset(filepath)
    # 读取维度数据
    lat = lonlat_nc.variables['XLAT'][0, :, :]
    lon = lonlat_nc.variables['XLONG'][0, :, :]

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    print(plt.colormaps())
    # 绘制数据，增加颜色梯度
    levels = 20  # 增加颜色分级的数量
    DIY_color = Gradient_Color()
    cf = plt.contourf(lon, lat, array_var, levels=levels, transform=ccrs.PlateCarree(), cmap=DIY_color)

    # 添加海岸线
    ax.coastlines()

    shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
    gdf = gpd.read_file(shapefile_path)
    gdf_filtered = gdf[gdf['ct_name'] == '武汉市']
    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=1.5, transform=ccrs.PlateCarree())
    # 设置标题
    plt.title(f"{pic_title}")  # 2 Meter Temperature,TSK,Q2
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='gray', alpha=0.5, linestyle='--')
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签
    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(cf, orientation='horizontal', pad=0.07, fraction=0.045, shrink=0.9,label=f'{process_var} ({units})')
    cbar.set_label(f'{process_var} ({units})', rotation=0)

    # 自动保存图片
    if out_path:
        plt.savefig(out_path, dpi=200, bbox_inches='tight')
    # 显示图形
    plt.show()


def vision_multi_color(time_scenario,array_var,pic_title,process_var,units,out_path=None):
    # 这里的文件只是用来读取地理范围
    filepath = fr"E:\WRF\WRFOUT\{time_scenario}\wrfout_d03_2024-08-01_08_00_00"
    lonlat_nc = nc.Dataset(filepath)
    # 读取维度数据
    lat = lonlat_nc.variables['XLAT'][0, :, :]
    lon = lonlat_nc.variables['XLONG'][0, :, :]

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    print(plt.colormaps())
    # 绘制数据，增加颜色梯度
    levels = 20  # 增加颜色分级的数量
    DIY_color = Set_Color()
    cf = plt.contourf(lon, lat, array_var, levels=levels, transform=ccrs.PlateCarree(), cmap=DIY_color)

    # 添加海岸线
    ax.coastlines()

    shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
    gdf = gpd.read_file(shapefile_path)
    gdf_filtered = gdf[gdf['ct_name'] == '武汉市']
    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=1.5, transform=ccrs.PlateCarree())
    # 设置标题
    plt.title(f"{pic_title}")  # 2 Meter Temperature,TSK,Q2
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='gray', alpha=0.5, linestyle='--')
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签
    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(cf, orientation='horizontal', pad=0.07, fraction=0.045, shrink=0.9,label=f'{process_var} ({units})')
    cbar.set_label(f'{process_var} ({units})', rotation=0)

    # 自动保存图片
    if out_path:
        plt.savefig(out_path, dpi=200, bbox_inches='tight')
    # 显示图形
    plt.show()

# 此函数仅仅适合数值中有 正 0 负 可视化
def vision_Grid_syner(time_scenario,array_var,pic_title,process_var,units,mean_built,out_path=None):
    # 这里的文件只是用来读取地理范围
    filepath = fr"E:\WRF\WRFOUT\{time_scenario}\wrfout_d03_2024-08-01_08_00_00"
    lonlat_nc = nc.Dataset(filepath)

    vmin, vmax = np.nanmin(array_var), np.nanmax(array_var)

    if vmin < 0:
        # ==========================================
        # 进阶版：左边用系统Blues，右边完全自定义颜色
        # ==========================================

        # 1. 定义分级数量
        n_neg_bins = 1
        # n_pos_bins 的数量必须和你下面定义的颜色列表长度一致

        # 2. 准备负值颜色 (保持之前的 Blues)
        cmap_blues = plt.get_cmap('Blues')
        colors_neg = cmap_blues(np.linspace(0.4, 1.0, n_neg_bins))[::-1]

        # 3. 【核心修改】自定义正值的5个颜色
        # 这里你可以填入任何你想要的 Hex 代码或颜色名称
        # 顺序建议：从浅红 -> 深红 (对应 0 -> 最大值)
        custom_red_list =  [
                '#ffe7e7',  # 1. 极浅粉红（起点/低值）
                '#ffcdcd',
                '#ff9090',  # 3. 浅红
                '#E20000',  # 5. 鲜红/深红过渡（新增过渡）
                '#790000',  # 6. 深红
                '#350000',   # 7. 黑色（终点/极值）
                '#3A3A3A']



        n_pos_bins = len(custom_red_list)  # 自动获取数量 (5个)

        # 将自定义的颜色列表转换为 RGBA 矩阵，以便能和 colors_neg 拼接
        colors_pos = mcolors.to_rgba_array(custom_red_list)

        # 4. 拼接颜色矩阵
        # colors_neg 是 (5, 4) 的数组，colors_pos 也是 (5, 4) 的数组
        all_colors = np.vstack((colors_neg, colors_pos))

        # 创建离散 Colormap
        DIY_color = mcolors.ListedColormap(all_colors)

        # 5. 定义分级边界 (Levels)
        current_max = max(vmax, 3.01)
        levels_neg = np.linspace(vmin, 0, n_neg_bins + 1)
        levels_pos = [0, 1, 1.2, 1.4,1.6,1.8,2,current_max]

        # 拼接边界 (去掉重复的 0)
        levels = np.concatenate([levels_neg, levels_pos[1:]])

        # 6. 创建 Norm
        norm = mcolors.BoundaryNorm(boundaries=levels, ncolors=len(all_colors))

        # 设置刻度
        ticks = levels
    else:
        # (大于0的情况保持之前的逻辑，或者按需改成纯红离散)
        n_bins = 8
        base_cmap = Gradient_color.color_onlywarm()  # 或者 plt.cm.Reds
        DIY_color = base_cmap.resampled(n_bins)
        levels = np.linspace(0, vmax, n_bins + 1)
        norm = mcolors.BoundaryNorm(boundaries=levels, ncolors=n_bins)
        ticks = np.linspace(0, vmax, n_bins + 1)


    # 读取维度数据
    lat = lonlat_nc.variables['XLAT'][0, :, :]
    lon = lonlat_nc.variables['XLONG'][0, :, :]

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    print(plt.colormaps())

    im = ax.imshow(array_var,
                   extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                   transform=ccrs.PlateCarree(),
                   norm=norm,  # <--- 关键修改
                   cmap=DIY_color,  # <--- 关键修改
                   interpolation='none',  # 保持 none 很重要，否则边缘会模糊
                   origin='lower'
                   )

    # 添加海岸线
    ax.coastlines()

    # 将array_var的平均值标注在图片的左下角
    if mean_built:
        ax.text(0.03, 0.03, f'daily mean ΔT2:{round(mean_built,2)}℃', transform=ax.transAxes)

    shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
    gdf = gpd.read_file(shapefile_path)
    gdf_filtered = gdf[gdf['ct_name'] == '武汉市']
    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=1.5,linestyle='-.', transform=ccrs.PlateCarree())

    # 设置标题
    plt.title(f"{pic_title}",pad=15)  # 2 Meter Temperature,TSK,Q2
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='black', alpha=0.5, linestyle='--')
    # 控制经纬度格线的疏
    gl.xlocator = plt.FixedLocator([113.8, 114.2, 114.6, 115.0])  # 设置经度格线的位置
    gl.ylocator = plt.FixedLocator([30, 30.4, 30.8, 31.2])  # 设置纬度格线的位置
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签
    gl.left_labels = False  # 不显示右侧的经度标签
    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(
        im, orientation='horizontal',
        pad=0.08, fraction=0.05, shrink=0.5,label=f'{process_var} ({units})', ticks=ticks,format='%.1f')
    cbar.set_label(f'{process_var} ({units})', rotation=0)

    # 自动保存图片
    if out_path:
        plt.savefig(out_path, dpi=220, bbox_inches='tight')
    # 显示图形
    plt.show()

def vision_Grid_individ(time_scenario,array_var,pic_title,process_var,units,mean_built,out_path=None):
    # 这里的文件只是用来读取地理范围
    filepath = fr"E:\WRF\WRFOUT\{time_scenario}\wrfout_d03_2024-08-01_08_00_00"
    lonlat_nc = nc.Dataset(filepath)

    vmin, vmax = np.nanmin(array_var), np.nanmax(array_var)

    custom_red_list = [
        '#ffe7e7',  # 1. 极浅粉红（起点/低值）
        '#ff9090',  # 3. 浅红
        '#ff1515',  # 4. 中等红（核心色）
        '#d00000',  # 5. 鲜红/深红过渡（新增过渡）
        '#790000',  # 6. 深红
        '#350000'    # 7. 黑色（终点/极值）
    ]
    if vmin < 0:
        # 1. 定义分级数量
        n_neg_bins = 1
        # n_pos_bins 的数量必须和你下面定义的颜色列表长度一致

        # 2. 准备负值颜色 (保持之前的 Blues)
        cmap_blues = plt.get_cmap('Blues')
        colors_neg = cmap_blues(np.linspace(0.4, 1.0, n_neg_bins))[::-1]

        # 3. 【核心修改】自定义正值的5个颜色
        # 这里你可以填入任何你想要的 Hex 代码或颜色名称
        # 顺序建议：从浅红 -> 深红 (对应 0 -> 最大值)

        n_pos_bins = len(custom_red_list)  # 自动获取数量 (5个)

        # 将自定义的颜色列表转换为 RGBA 矩阵，以便能和 colors_neg 拼接
        colors_pos = mcolors.to_rgba_array(custom_red_list)

        # 4. 拼接颜色矩阵
        # colors_neg 是 (5, 4) 的数组，colors_pos 也是 (5, 4) 的数组
        all_colors = np.vstack((colors_neg, colors_pos))

        # 创建离散 Colormap
        DIY_color = mcolors.ListedColormap(all_colors)

        # 5. 定义分级边界 (Levels)
        current_max = max(vmax, 2.5)
        levels_neg = np.linspace(vmin, 0, n_neg_bins + 1)
        levels_pos = [0, 0.2, 0.4,0.6, 0.8, 1, current_max]

        # 拼接边界 (去掉重复的 0)
        levels = np.concatenate([levels_neg, levels_pos[1:]])

        # 6. 创建 Norm
        norm = mcolors.BoundaryNorm(boundaries=levels, ncolors=len(all_colors))

        # 设置刻度
        ticks = levels
    else:
        # (大于0的情况保持之前的逻辑，或者按需改成纯红离散)
        n_bins = 8
        red_costom=mcolors.LinearSegmentedColormap.from_list('RED_DIY', custom_red_list, N=256)
        base_cmap = red_costom  # 或者 plt.cm.Reds
        DIY_color = base_cmap.resampled(n_bins)
        levels = np.linspace(0, vmax, n_bins + 1)
        norm = mcolors.BoundaryNorm(boundaries=levels, ncolors=n_bins)
        ticks = np.linspace(0, vmax, n_bins + 1)


    # 读取维度数据
    lat = lonlat_nc.variables['XLAT'][0, :, :]
    lon = lonlat_nc.variables['XLONG'][0, :, :]

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    print(plt.colormaps())

    im = ax.imshow(array_var,
                   extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                   transform=ccrs.PlateCarree(),
                   norm=norm,  # <--- 关键修改
                   cmap=DIY_color,  # <--- 关键修改
                   interpolation='none',  # 保持 none 很重要，否则边缘会模糊
                   origin='lower'
                   )

    # 添加海岸线
    ax.coastlines()

    # 将array_var的平均值标注在图片的左下角
    if mean_built:
        ax.text(0.03, 0.03, f'daily mean ΔT2:{round(mean_built,2)}℃', color='white',transform=ax.transAxes)

    shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
    gdf = gpd.read_file(shapefile_path)
    gdf_filtered = gdf[gdf['ct_name'] == '武汉市']
    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=1.5,linestyle='-.', transform=ccrs.PlateCarree())

    # 设置标题
    plt.title(f"{pic_title}",pad=15)  # 2 Meter Temperature,TSK,Q2
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='black', alpha=0.5, linestyle='--')
    # 控制经纬度格线的疏
    gl.xlocator = plt.FixedLocator([113.8, 114.2, 114.6, 115.0])  # 设置经度格线的位置
    gl.ylocator = plt.FixedLocator([30, 30.4, 30.8, 31.2])  # 设置纬度格线的位置
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签
    gl.left_labels = False  # 不显示右侧的经度标签
    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(
        im, orientation='horizontal',
        pad=0.08, fraction=0.05,
        shrink=0.5,label=f'{process_var} ({units})',
        ticks=ticks,format='%.1f')
    cbar.set_label(f'{process_var} ({units})', rotation=0)

    # 自动保存图片
    if out_path:
        plt.savefig(out_path, dpi=220, bbox_inches='tight')
    # 显示图形
    plt.show()
def vision_roof_disperse(time_scenario,array_var,pic_title,process_var,units,mean_built,out_path=None):
    # 这里的文件只是用来读取地理范围
    filepath = fr"E:\WRF\WRFOUT\{time_scenario}\wrfout_d03_2024-08-01_08_00_00"
    lonlat_nc = nc.Dataset(filepath)

    vmin, vmax = np.nanmin(array_var), np.nanmax(array_var)
    custom_red_list = [
        '#ffe7e7'# 1. 最浅的红 (接近0)
    ]
    custom_blue_list = [
        '#061E44',
        '#0d57a1',
        '#2a73ab',
        '#65b5e6',
        '#9cd1ec'
    ]
    n_neg_bins = len(custom_blue_list)
    if vmin < 0:
        # 顺序建议：从浅红 -> 深红 (对应 0 -> 最大值)
        n_pos_bins = len(custom_red_list)  # 自动获取数量 (5个)

        # 将自定义的颜色列表转换为 RGBA 矩阵，以便能和 colors_neg 拼接
        colors_pos = mcolors.to_rgba_array(custom_red_list)
        colors_neg = mcolors.to_rgba_array(custom_blue_list)

        # 4. 拼接颜色矩阵
        # colors_neg 是 (5, 4) 的数组，colors_pos 也是 (5, 4) 的数组
        all_colors = np.vstack((colors_neg, colors_pos))

        # 创建离散 Colormap
        DIY_color = mcolors.ListedColormap(all_colors)

        # 5. 定义分级边界 (Levels)
        current_max = max(vmax, 0.01)
        levels_neg = np.linspace(vmin, 0, n_neg_bins + 1)
        levels_pos = [0, current_max]

        # 拼接边界 (去掉重复的 0)
        levels = np.concatenate([levels_neg, levels_pos[1:]])

        # 6. 创建 Norm
        norm = mcolors.BoundaryNorm(boundaries=levels, ncolors=len(all_colors))

        # 设置刻度
        ticks = levels
    else:
        # (大于0的情况保持之前的逻辑，或者按需改成纯红离散)
        n_bins = 8
        red_costom=mcolors.LinearSegmentedColormap.from_list('RED_DIY', custom_red_list, N=256)
        base_cmap = red_costom  # 或者 plt.cm.Reds
        DIY_color = base_cmap.resampled(n_bins)
        levels = np.linspace(0, vmax, n_bins + 1)
        norm = mcolors.BoundaryNorm(boundaries=levels, ncolors=n_bins)
        ticks = np.linspace(0, vmax, n_bins + 1)


    # 读取维度数据
    lat = lonlat_nc.variables['XLAT'][0, :, :]
    lon = lonlat_nc.variables['XLONG'][0, :, :]

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    print(plt.colormaps())

    im = ax.imshow(array_var,
                   extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                   transform=ccrs.PlateCarree(),
                   norm=norm,  # <--- 关键修改
                   cmap=DIY_color,  # <--- 关键修改
                   interpolation='none',  # 保持 none 很重要，否则边缘会模糊
                   origin='lower'
                   )

    # 添加海岸线
    ax.coastlines()

    # 将array_var的平均值标注在图片的左下角
    if mean_built:
        ax.text(0.03, 0.03, f'daily mean ΔT2:{round(mean_built,2)}℃', color='black',transform=ax.transAxes)

    shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
    gdf = gpd.read_file(shapefile_path)
    gdf_filtered = gdf[gdf['ct_name'] == '武汉市']
    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=1.5,linestyle='-.', transform=ccrs.PlateCarree())

    # 设置标题
    plt.title(f"{pic_title}",pad=15)  # 2 Meter Temperature,TSK,Q2
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='black', alpha=0.5, linestyle='--')
    # 控制经纬度格线的疏
    gl.xlocator = plt.FixedLocator([113.8, 114.2, 114.6, 115.0])  # 设置经度格线的位置
    gl.ylocator = plt.FixedLocator([30, 30.4, 30.8, 31.2])  # 设置纬度格线的位置
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签
    gl.left_labels = False  # 不显示右侧的经度标签
    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(
        im, orientation='horizontal',
        pad=0.08, fraction=0.05,
        shrink=0.5,label=f'{process_var} ({units})',
        ticks=ticks,format='%.1f')
    cbar.set_label(f'{process_var} ({units})', rotation=0)

    # 自动保存图片
    if out_path:
        plt.savefig(out_path, dpi=220, bbox_inches='tight')
    # 显示图形
    plt.show()
def vision_Grid_roof(time_scenario,array_var,pic_title,process_var,units,mean_built,out_path=None):
    # 这里的文件只是用来读取地理范围
    filepath = fr"E:\WRF\WRFOUT\{time_scenario}\wrfout_d03_2024-08-01_08_00_00"
    lonlat_nc = nc.Dataset(filepath)
    # 1. 计算绝对值的最大边界
    limit = np.max(np.abs(array_var))
    limit_vals = [- limit,  limit]
    # 读取维度数据
    lat = lonlat_nc.variables['XLAT'][0, :, :]
    lon = lonlat_nc.variables['XLONG'][0, :, :]

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    print(plt.colormaps())
    DIY_color = Gradient_color.dark_coolwarm()

    im = ax.imshow(array_var,
                   extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                   transform=ccrs.PlateCarree(),
                   cmap=DIY_color,
                   interpolation='none',  # 保持 none 很重要，否则边缘会模糊
                   origin='lower',
                   vmin=-limit, vmax=limit
                   )

    # 添加海岸线
    ax.coastlines()

    # 将array_var的平均值标注在图片的左下角
    if mean_built:
        ax.text(0.03, 0.03, f'mean ΔT2:{round(mean_built,2)}℃', transform=ax.transAxes)

    shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
    gdf = gpd.read_file(shapefile_path)
    gdf_filtered = gdf[gdf['ct_name'] == '武汉市']
    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=1.5,linestyle='-.', transform=ccrs.PlateCarree())

    # 设置标题
    plt.title(f"{pic_title}",pad=15)  # 2 Meter Temperature,TSK,Q2
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='black', alpha=0.5, linestyle='--')
    # 控制经纬度格线的疏
    gl.xlocator = plt.FixedLocator([113.8, 114.2, 114.6, 115.0])  # 设置经度格线的位置
    gl.ylocator = plt.FixedLocator([30, 30.4, 30.8, 31.2])  # 设置纬度格线的位置
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签
    gl.left_labels = False  # 不显示右侧的经度标签
    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(
        im, orientation='horizontal',
        pad=0.08, fraction=0.05,
        shrink=0.5,label=f'{process_var} ({units})',
        format='%.2f',ticks=limit_vals
    )
    cbar.set_label(f'{process_var} ({units})', rotation=0)

    # 自动保存图片
    if out_path:
        plt.savefig(out_path, dpi=220, bbox_inches='tight')
    # 显示图形
    plt.show()
# 这个方法：为每一个值制定一个颜色，适合土地类型可视化
def vision_special_color_val(time_scenario,array_var,pic_title,process_var,units,out_path=None):
    # 这里的文件只是用来读取地理范围
    filepath = fr"E:\WRF\WRFOUT\{time_scenario}\wrfout_d03_2024-08-01_08_00_00"
    lonlat_nc = nc.Dataset(filepath)

    unique_values = np.unique(array_var)
    colors = LCZ_Color.caterory_41
    cmap = ListedColormap(colors)
    norm = BoundaryNorm(unique_values + [max(unique_values) + 1], cmap.N)

    # 读取维度数据
    lat = lonlat_nc.variables['XLAT'][0, :, :]
    lon = lonlat_nc.variables['XLONG'][0, :, :]

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    print(plt.colormaps())



    im = ax.imshow(array_var,
                   extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                   transform=ccrs.PlateCarree(),
                   cmap=cmap,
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
    plt.title(f"{pic_title}",pad=20)  # 2 Meter Temperature,TSK,Q2
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='white', alpha=0.5, linestyle='--')
    # 控制经纬度格线的疏密
    gl.xlocator = plt.FixedLocator([113.8, 114.2, 114.6, 115.0])  # 设置经度格线的位置
    gl.ylocator = plt.FixedLocator([30, 30.4, 30.8, 31.2])  # 设置纬度格线的位置
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签
    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(im, orientation='horizontal', pad=0.05, fraction=0.05, shrink=0.2,label=f'{process_var} ({units})')
    cbar.set_label(f'{process_var} ({units})', rotation=0)

    # 自动保存图片
    if out_path:
        plt.savefig(out_path, dpi=200, bbox_inches='tight')
    # 显示图形
    plt.show()


#这个适合不设置中间值为0的数据，比如平均值
def vision_Grid_avg(time_scenario,array_var,pic_title,process_var,units,out_path=None):
    # 这里的文件只是用来读取地理范围
    plt.rcParams['font.size'] = 14

    base_path = conf.wrf_data_path  # 从配置读取
    scenario_path=fr"{base_path}\{time_scenario}"
    files = [f for f in os.listdir(scenario_path) if f.startswith(f"wrfout_d0{conf.domain_index}_")]
    filename = files[0]  # 自动选择第一个
    filepath = os.path.join(scenario_path, filename)

    lonlat_nc = nc.Dataset(filepath)

    vmin, vmax = np.nanmin(array_var), np.nanmax(array_var)
    # norm = mcolors.TwoSlopeNorm(vmin=vmin,vmax=vmax)

    # 读取维度数据
    lat = lonlat_nc.variables['XLAT'][0, :, :]
    lon = lonlat_nc.variables['XLONG'][0, :, :]

    # 【修复2】在绘制图像后，获取真实的经纬度范围
    lon_min, lon_max = lon.min(), lon.max()
    lat_min, lat_max = lat.min(), lat.max()

    # 动态设置图幅大小，基于经纬度范围的宽高比
    lon_range = lon_max - lon_min
    lat_range = lat_max - lat_min
    aspect_ratio = lon_range / lat_range if lat_range > 0 else 1.0
    print(aspect_ratio)
    
    # 设置基础高度，根据宽高比计算宽度
    base_height = 8
    fig_width = base_height * aspect_ratio
    fig_height = base_height
    
    # 限制图像尺寸范围，避免过大或过小
    fig_width = max(8, min(16, fig_width))
    fig_height = max(6, min(12, fig_height))
    
    plt.figure(figsize=(fig_width, fig_height))

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    print(plt.colormaps())

    DIY_color = Gradient_color.Color_pur()

    im = ax.imshow(array_var,
                   extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                   transform=ccrs.PlateCarree(),
                   # coolwarm
                   cmap='OrRd',
                   interpolation='none',
                   origin='lower'
                   )

    # 添加海岸线
    ax.coastlines()

    # 设置标题
    plt.title(f"{pic_title}",pad=10)  # 2 Meter Temperature,TSK,Q2
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='white', alpha=0.5, linestyle='--')
    # 控制经纬度格线的疏密

    # 设置经纬度标签的字体大小
    # 生成 6 个等分点，取中间的 4 个（排除首尾）
    lon_ticks = np.linspace(lon_min, lon_max, 6)[1:-1]  # 6 等分，取索引 1,2,3,4
    lat_ticks = np.linspace(lat_min, lat_max, 6)[1:-1]  # 6 等分，取索引 1,2,3,4
    # print(lon_ticks)
    # print(lat_ticks)


    # 四舍五入到小数点后 1 位，便于阅读
    lon_ticks = np.round(lon_ticks, 1)
    lat_ticks = np.round(lat_ticks, 1)

    gl.xlocator = plt.FixedLocator(lon_ticks)
    gl.ylocator = plt.FixedLocator(lat_ticks)
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签
    gl.left_labels = True  # 显示左侧的纬度标签
    gl.bottom_labels = True  # 显示底部的经度标签
    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(im, orientation='horizontal', pad=0.05, fraction=0.05, shrink=0.5,label=f'{process_var} ({units})')
    cbar.set_label(f'{process_var}  ({units})', rotation=0)

    # 自动保存图片
    if out_path:
        plt.savefig(out_path, dpi=200, bbox_inches='tight')



def vision_wind_avg(time_scenario, array_var, u10, v10, pic_title, process_var, units, out_path=None):
    # 这里的文件只是用来读取地理范围
    plt.rcParams['font.size'] = 18
    filepath = fr"E:\WRF\WRFOUT\{time_scenario}\wrfout_d03_2024-08-01_08_00_00"
    lonlat_nc = nc.Dataset(filepath)

    vmin, vmax = np.nanmin(array_var), np.nanmax(array_var)

    # 读取维度数据
    lat = lonlat_nc.variables['XLAT'][0, :, :]
    lon = lonlat_nc.variables['XLONG'][0, :, :]

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    im = ax.imshow(array_var,
                   extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                   transform=ccrs.PlateCarree(),
                   cmap='viridis',
                   interpolation='none',
                   origin='lower'
                   )

    # 添加海岸线
    ax.coastlines()

    shapefile_path = 'E:\\卫星数据\\SHP\\City\\city.shp'
    gdf = gpd.read_file(shapefile_path)
    gdf_filtered = gdf[gdf['ct_name'] == '武汉市']
    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=1.5, linestyle='-.', transform=ccrs.PlateCarree())

    # 绘制风矢量
    a=4
    # 绘制风矢量，每隔5个网格点绘制一个箭头，使用白色颜色以便在背景上清晰可见
    ax.quiver(lon[::a, ::a], lat[::a, ::a], u10[::a, ::a], v10[::a, ::a],
              transform=ccrs.PlateCarree(), color='white', scale=80, width=0.004)

    # 设置标题
    plt.title(f"{pic_title}", pad=10)
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='white', alpha=0.5, linestyle='--')
    gl.xlocator = plt.FixedLocator([113.8, 114.2, 114.6, 115.0])
    gl.ylocator = plt.FixedLocator([30, 30.4, 30.8, 31.2])
    gl.top_labels = False
    gl.right_labels = False
    gl.left_labels = True

    cbar = plt.colorbar(im, orientation='horizontal', pad=0.05, fraction=0.05, shrink=0.5, label=f'{process_var} ({units})')
    cbar.set_label(f'{process_var}  ({units})', rotation=0)

    if out_path:
        plt.savefig(out_path, dpi=200, bbox_inches='tight')

    plt.show()

# 示例调用该函数时，请确保提供正确的参数
# 注意：u10 和 v10 应该是已经从相应的netCDF文件中提取的变量