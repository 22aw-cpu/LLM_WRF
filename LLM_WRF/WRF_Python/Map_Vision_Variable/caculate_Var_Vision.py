import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import matplotlib.colors as mcolors
from netCDF4 import Dataset
import re
import os
from datetime import datetime, timedelta
from PIctureLayout import TidyLayout
import geopandas as gpd
from Caculate import caculate_WBGT
#对需要进行计算的变量，WBGT,风速，湿球温度可视化
# 打开 WRF NetCDF 文件
def Set_Color(units):
    if units=='℃':
        colors_hex = [
            "#5a285b", "#533293", "#0562af", "#008fd2",
            "#00a6e6", "#00b8ee", "#00bef1", "#00beef",
            "#00b8bf", "#31b44e", "#8ac756", "#c8dc5c",
            "#fdec5e", "#f9da60", "#f2aa61", "#ef7e5f",
            "#ea425d", "#ee7eb2", "#eeafcf", "#f9d8e8"
        ]
    elif units == 'm/s':
        colors_hex = [
            "#100012",'#200123','#300135','#4a235a','#5b2c6f','#6c3483',
            '#7d3c98','#8e44ad','#a569bd','#bb8fce','#d2b4de','#e8daef','#f4ecf7'
        ]
    elif units == '%':
        colors_hex = [
            '#987a19','#a1912e','#a5ad39','#9dad39',
            '#7aad39','#6abd00','#00bd3d','#01da47',
            '#30ffa7','#30dcff','#30dcff','#30dcff',
            '#30a4ff','#3080ff','#0063ff','#0016ff'
        ]


    # 将16进制颜色码转换为RGB元组
    colors_rgb = [mcolors.hex2color(c) for c in colors_hex]
    # 创建自定义 ListedColormap
    cmap = mcolors.ListedColormap(colors_rgb, name='custom_cmap')
    return cmap

lake_color = '#DDA0DD'
non_lake_color = 'white'
def ExtractTime(filename):
    match = re.search(r'(\d{4}-\d{2}-\d{2}_\d{2})', filename)
    if match:
        # 提取出的日期时间字符串
        datetime_str = match.group(1)
        # 进一步处理以得到"08-06_00"格式
        formatted_datetime = datetime_str[5:11] + datetime_str[11:13]#不包括第5位
        print(formatted_datetime)  # 输出：08-06_00
        # 将其转换为标准的日期时间格式
        full_datetime_str = datetime_str[:13]  # 获取 "2035-08-06_00"
        dt = datetime.strptime(full_datetime_str, "%Y-%m-%d_%H")

        # 加上8小时
        dt_plus_8 = dt + timedelta(hours=8)

        # 格式化输出加上8小时后的时间
        final_formatted_datetime = dt_plus_8.strftime("%m/%d/%H")

        print("加8小时后的时间:", final_formatted_datetime)  # 输出新的时间
        return final_formatted_datetime
    else:
        print("未找到匹配的日期时间字符串")

def SavePicture(variable):
    # 在 plt.show() 之前添加以下代码以保存图像
    output_dir = f"E:\study_idea\小论文\\{time_scenario}_{variable}"  # 输出目录，请根据实际情况修改
    output_filename = f"\{BJ_Time}_{variable}.png".replace("/","-")  # 使用时间作为文件名，避免特殊字符
    output_filepath = output_dir + output_filename
    # 确保输出目录存在
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    # 保存图像，当设置 bbox_inches='tight' 时，Matplotlib 会尝试自动调整图像的边界框，使其“紧贴”图形中所有元素的外缘
    plt.savefig(output_filepath, dpi=300, bbox_inches='tight')

def Vision_Variable(filename,choose,lakepath,lake):
    global BJ_Time
    ncfile = Dataset(filename, 'r')
    lakefile = Dataset(lakepath, 'r')

    if choose=='WBGT':
        process_var=caculate_WBGT.WBGT(ncfile)
        units = '℃'
        DIY_color = Set_Color(units)

    elif choose == 'wind_speed':
        process_var = caculate_WBGT.wind_speed(ncfile)
        units = 'm/s'
        DIY_color = Set_Color(units)

    elif choose== 'T2':
        T_Air = ncfile.variables['T2'][:]
        process_var = T_Air[0, :, :] - 273.15
        units = '℃'
        DIY_color = Set_Color(units)

    elif choose == 'RH':
        _, process_var = caculate_WBGT.wet_globe(ncfile)
        units = '%'
        DIY_color = Set_Color(units)

    around_var = lakefile.variables[lake][:]
    around_var = around_var[0, :, :]
    # 获得wrf文件的时间
    BJ_Time = ExtractTime(filename)

    # 读取变量
    Deal_variable = choose

    time_dim_name = "Time"
    num_times = len(ncfile.dimensions[time_dim_name])
    print(f"Number of time steps: {num_times}")

    # 读取维度数据
    lat = ncfile.variables['XLAT'][0, :, :]
    lon = ncfile.variables['XLONG'][0, :, :]

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高

    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())

    # 绘制数据
    print(plt.colormaps())
    # 绘制数据，增加颜色梯度
    levels = 20  # 增加颜色分级的数量
    cf = plt.contourf(lon, lat, process_var, levels=levels, transform=ccrs.PlateCarree(), cmap=DIY_color)  #有关
    lk = plt.contourf(lon, lat, around_var, levels=[-0.5, 0.5, 1.5], transform=ccrs.PlateCarree(), colors=[non_lake_color, lake_color])
    # 添加海岸线
    ax.coastlines()

    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=1.5, transform=ccrs.PlateCarree())
    # 设置标题
    plt.title(f"{BJ_Time}  UTC+8")
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='gray', alpha=0.5, linestyle='--')
    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签
    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(cf, orientation='horizontal', pad=0.07, fraction=0.045, shrink=0.9,label=f'{Deal_variable} ({units})')
    cbar.set_label(f'{Deal_variable} ({units})', rotation=0)

    # 自动保存图片
    SavePicture(choose)
    # 显示图形
    # plt.show()

    # 关闭 NetCDF 文件
    ncfile.close()


shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
gdf = gpd.read_file(shapefile_path)
gdf_filtered = gdf[gdf['ct_name'] == '武汉市']

lakepath=r'E:\study_idea\wrfout_Wuhan_removed'
lake='LAKEMASK'


# 运行前需要输入：  处理起止时间
starttime="2024-07-28_00"
starttime=datetime.strptime(starttime, "%Y-%m-%d_%H")
endtime="2024-08-07_00"
endtime=datetime.strptime(endtime, "%Y-%m-%d_%H")
current_time = starttime

# 定义时间步长（例如每小时）
time_step = timedelta(hours=1)
# 运行前需要输入：  文件路径
time_scenario= "2060_GR"#2024_history,2060_case2,2060_GR,2060_cr
filepath =f"E:\\WRF\\WRFOUT\\{time_scenario}"

# 运行前需要输入：  选择的变量
choose_variable='wind_speed'#wind_speed


while current_time <= endtime:
    # 格式化时间
    Processing = current_time.strftime("%Y-%m-%d_%H_00_00")
    fullpath=f"{filepath}\wrfout_d03_{Processing}"

    print(fullpath)
    Vision_Variable(fullpath,choose_variable,lakepath,lake)
    current_time=current_time+time_step

# 图片合并
# TidyLayout.layout_figures(8,0,f'{time_scenario}_{choose_variable}')



