import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import matplotlib.colors as mcolors
from netCDF4 import Dataset
import re
import os
from datetime import datetime, timedelta
#可视化
# 打开 WRF NetCDF 文件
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


def SavePicture():
    # 在 plt.show() 之前添加以下代码以保存图像
    output_dir = f"E:\study_idea\小论文\\{time_scenario}_"  # 输出目录，请根据实际情况修改
    output_filename = f"\{BJ_Time}_T2.png".replace("/","-")  # 使用时间作为文件名，避免特殊字符
    output_filepath = output_dir + output_filename
    # 确保输出目录存在
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    # 保存图像，当设置 bbox_inches='tight' 时，Matplotlib 会尝试自动调整图像的边界框，使其“紧贴”图形中所有元素的外缘
    plt.savefig(output_filepath, dpi=300, bbox_inches='tight')

def Vision_Temp(filename):
    global BJ_Time
    ncfile = Dataset(filename, 'r')
    # 获得wrf文件的时间
    BJ_Time = ExtractTime(filename)

    # 读取变量
    Deal_variable = 'T2'
    time_dim_name = "Time"
    num_times = len(ncfile.dimensions[time_dim_name])
    print(f"Number of time steps: {num_times}")
    t2 = ncfile.variables[Deal_variable][:]  # HFX显热,LH潜热
    # 假设你只对第一个时间步感兴趣，我们可以这样提取：
    t2 = t2[0, :, :]  # 取第一个时间步
    # 读取维度数据
    lat = ncfile.variables['XLAT'][0, :, :]
    lon = ncfile.variables['XLONG'][0, :, :]
    # 将温度从开尔文转换为摄氏度
    t2 = t2 - 273.15

    # 设置图幅大小
    plt.figure(figsize=(12, 8))  # 例如，12英寸宽，8英寸高
    # 创建地图投影
    ax = plt.axes(projection=ccrs.PlateCarree())
    # 绘制数据
    print(plt.colormaps())
    # 绘制数据，增加颜色梯度
    levels = 20  # 增加颜色分级的数量
    cf = plt.contourf(lon, lat, t2, levels=levels, transform=ccrs.PlateCarree(), cmap=DIY_color)
    # 添加海岸线
    ax.coastlines()
    # 设置标题
    plt.title(f"{BJ_Time}  UTC+8")  # 2 Meter Temperature,TSK,Q2
    # 设置经纬度格点
    gl = ax.gridlines(draw_labels=True, linewidth=1, color='gray', alpha=0.5, linestyle='--')

    gl.top_labels = False  # 不显示顶部的纬度标签
    gl.right_labels = False  # 不显示右侧的经度标签

    # 在下方添加水平的颜色条,fraction=0.046：这个参数控制颜色条相对于图表的高度比例,shrink=0.8：这个参数用于缩小颜色条的整体长度。它接受一个介于0到1之间的浮点数，数值越小，颜色条越短。
    cbar = plt.colorbar(cf, orientation='horizontal', pad=0.07, fraction=0.045, shrink=0.9,label=f'{Deal_variable} (°C)')
    cbar.set_label(f'{Deal_variable} (°C)', rotation=0)

    # 自动保存图片
    SavePicture()
    # 显示图形
    # plt.show()

    # 关闭 NetCDF 文件
    ncfile.close()

# 定义16进制颜色码列表
DIY_color=Set_Color()

starttime="2024-08-02_00"
starttime=datetime.strptime(starttime, "%Y-%m-%d_%H")
endtime="2024-08-06_00"
endtime=datetime.strptime(endtime, "%Y-%m-%d_%H")
# 用户输入：存放wrfout的文件夹
time_scenario= "2060_ssp245"
# 定义时间步长（例如每小时）
time_step = timedelta(hours=1)

# 定义文件路径模板
# 假设文件名格式为 wrfout_d03_YYYY-MM-DD_HH_00_00
filepath =f"E:\\WRF\\WRFOUT\\{time_scenario}"
# 循环遍历时间范围
current_time = starttime
# 判断需要时间格式，构成文件名需要格式化时间

time_step = timedelta(hours=1)
while current_time <= endtime:
    # 格式化时间
    Processing = current_time.strftime("%Y-%m-%d_%H_00_00")
    fullpath=f"{filepath}\wrfout_d03_{Processing}"

    print(fullpath)
    Vision_Temp(fullpath)
    current_time=current_time+time_step