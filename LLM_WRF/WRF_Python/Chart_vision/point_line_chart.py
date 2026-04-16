import os
import sys
# 将项目根目录添加到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

import numpy as np
import matplotlib.pyplot as plt
from netCDF4 import Dataset
from config import config
config = config.Config()

# 设置字体
plt.rcParams['font.sans-serif'] = ['SimSun', 'Times New Roman']  # 中文使用宋体，英文使用Times New Roman
plt.rcParams['font.serif'] = ['Times New Roman']  # 衬线字体使用Times New Roman
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

'''
绘制指定经纬度点的24小时折线图
'''

def get_wrf_file_paths(scenario_dir):
    """
    获取指定情景目录下的所有WRF输出文件
    
    Args:
        scenario_dir: 情景目录路径
    
    Returns:
        list: WRF输出文件路径列表（按时间排序）
    """
    # 构建完整的情景目录路径
    scenario_path = os.path.join(config.wrf_data_path, scenario_dir)
    
    if not os.path.exists(scenario_path):
        raise ValueError(f"情景目录不存在: {scenario_path}")
    
    # 查找所有wrfout文件
    wrf_files = []
    for filename in os.listdir(scenario_path):
        if filename.startswith('wrfout_'):
            wrf_files.append(os.path.join(scenario_path, filename))
    
    if not wrf_files:
        raise ValueError(f"情景目录中没有找到WRF输出文件: {scenario_path}")
    
    # 按文件名排序（时间顺序）
    wrf_files.sort()
    
    return wrf_files

def get_wrf_domain_bounds(wrf_files):
    """
    获取WRF模拟域的经纬度范围
    
    Args:
        wrf_files: WRF输出文件路径列表
    
    Returns:
        tuple: (min_lon, max_lon, min_lat, max_lat)
    """
    if not wrf_files:
        raise ValueError("WRF文件列表为空")
    
    # 读取第一个文件的经纬度信息
    first_file = wrf_files[0]
    with Dataset(first_file, 'r') as nc:
        lon = nc.variables['XLONG'][0, :, :]
        lat = nc.variables['XLAT'][0, :, :]
    
    min_lon = np.min(lon)
    max_lon = np.max(lon)
    min_lat = np.min(lat)
    max_lat = np.max(lat)
    
    return min_lon, max_lon, min_lat, max_lat

def is_point_in_domain(lon, lat, domain_bounds):
    """
    判断经纬度点是否在WRF模拟域内
    
    Args:
        lon: 经度
        lat: 纬度
        domain_bounds: 模拟域边界 (min_lon, max_lon, min_lat, max_lat)
    
    Returns:
        bool: 是否在域内
    """
    min_lon, max_lon, min_lat, max_lat = domain_bounds
    return min_lon <= lon <= max_lon and min_lat <= lat <= max_lat

def get_point_hourly_data(scenario_dir, variable, points):
    """
    获取指定经纬度点的24小时数据
    
    Args:
        scenario_dir: 情景目录名
        variable: 变量名
        points: 经纬度点列表，格式为 [(lon1, lat1, name1), (lon2, lat2, name2), ...]
    
    Returns:
        dict: 每个点的24小时数据
    """
    # 获取WRF文件路径
    wrf_files = get_wrf_file_paths(scenario_dir)
    
    # 获取模拟域边界
    domain_bounds = get_wrf_domain_bounds(wrf_files)
    
    # 过滤在域内的点
    valid_points = []
    for lon, lat, name in points:
        if is_point_in_domain(lon, lat, domain_bounds):
            valid_points.append((lon, lat, name))
        else:
            print(f"警告：点 {name} ({lon}, {lat}) 不在模拟域内，将被忽略")
    
    if not valid_points:
        raise ValueError("没有有效的经纬度点在模拟域内")
    
    # 限制最多10个点
    if len(valid_points) > 10:
        print("警告：点数量超过10个，只处理前10个点")
        valid_points = valid_points[:10]
    
    # 初始化每个点的数据
    point_data = {name: [] for _, _, name in valid_points}
    
    # 遍历所有文件，按时间顺序处理
    for file_path in wrf_files:
        with Dataset(file_path, 'r') as nc:
            # 获取变量数据
            var_data = nc.variables[variable][0, :, :]
            lon_data = nc.variables['XLONG'][0, :, :]
            lat_data = nc.variables['XLAT'][0, :, :]
            
            # 对每个点，找到最近的网格点
            for lon, lat, name in valid_points:
                # 计算距离并找到最近的网格点
                dist = np.sqrt((lon_data - lon)**2 + (lat_data - lat)**2)
                min_idx = np.unravel_index(np.argmin(dist), dist.shape)
                
                # 获取该点的值
                value = var_data[min_idx]
                point_data[name].append(value)
    
    # 按24小时平均
    hourly_data = {}
    for name, values in point_data.items():
        # 假设数据是按小时顺序排列的
        # 计算24小时平均值
        if len(values) >= 24:
            # 确保数据长度是24的倍数
            n = len(values) // 24 * 24
            values = values[:n]
            # 重塑为24小时一组
            values_24h = np.reshape(values, (-1, 24))
            # 计算每小时的平均值
            hourly_avg = np.mean(values_24h, axis=0)
            hourly_data[name] = hourly_avg.tolist()
        else:
            print(f"警告：点 {name} 的数据不足24小时，使用原始数据")
            hourly_data[name] = values
    
    return hourly_data

def plot_point_hourly_line_chart(point_data, title, ylabel, ymin, ymax, save_path):
    """
    绘制经纬度点的24小时折线图
    
    Args:
        point_data: 点数据字典，键为点名称，值为24小时数据列表
        title: 图表标题
        ylabel: y轴标签
        ymin: y轴最小值
        ymax: y轴最大值
        save_path: 保存路径
    """
    # 定义颜色列表，支持最多10个点
    colors = ['blue', 'green', 'red', 'purple', 'orange', 'brown', 'pink', 'gray', 'olive', 'cyan']
    
    # 创建图形
    plt.figure(figsize=(12, 6))
    
    # 绘制每个点的折线
    for i, (point_name, values) in enumerate(point_data.items()):
        if i < len(colors):
            color = colors[i]
        else:
            # 如果点数量超过颜色数量，使用默认颜色
            color = None
        
        # 绘制折线
        plt.plot(range(24), values, marker='o', linestyle='-', color=color, label=point_name, linewidth=2, markersize=5)
    
    # 设置标题和标签
    plt.title(title, fontsize=14, fontweight='bold')
    plt.xlabel('Hour of Day', fontsize=12)
    plt.ylabel(ylabel, fontsize=12)
    
    # 设置x轴刻度
    plt.xticks(range(24), [f'{h:02d}:00' for h in range(24)], rotation=45, ha='right')
    
    # 设置y轴范围
    plt.ylim(ymin, ymax)
    
    # 添加图例
    plt.legend(loc='upper right', bbox_to_anchor=(1.15, 1))
    
    # 添加网格
    plt.grid(True, alpha=0.3, linestyle='--')
    
    # 自动调整布局
    plt.tight_layout()
    
    # 保存图形
    if save_path:
        plt.savefig(save_path, bbox_inches='tight', dpi=300)
        print(f'已经保存到 {save_path}')
    
    # 关闭图形
    plt.close()


def plot_point_hourly_line(scenario_index, variable, unit, points):
    """
    绘制经纬度点的24小时折线图
    
    Args:
        scenario_index: 情景索引
        variable: 变量名（如'T2'）
        unit: 单位（如'°C'）
        points: 经纬度点列表，格式为 [(lon1, lat1, name1), (lon2, lat2, name2), ...]
    """
    scenario_dir = config.wrf_scenarios[scenario_index]
    
    # 获取点的24小时数据
    point_data = get_point_hourly_data(scenario_dir, variable, points)
    
    if not point_data:
        print("没有有效的点数据")
        return
    
    # 计算数据范围
    all_values = []
    for values in point_data.values():
        all_values.extend(values)
    if not all_values:
        print("没有数据值")
        return
    
    max_y = max(all_values)
    min_y = min(all_values)
    
    # 创建输出目录
    dir_output = os.path.join(config.pic_put_path, f'point_line_chart/{variable}')
    os.makedirs(dir_output, exist_ok=True)
    
    # 构建标题
    scenario_name = config.name_scenario[scenario_index]
    title_line = f'{variable} 24小时平均值（经纬度点） - {scenario_name}'
    
    # 生成文件名
    point_names = '_'.join([name.replace(' ', '_') for name in point_data.keys()])
    output_path = fr'{dir_output}\{title_line.replace(' ', '_')}_{point_names[:50]}.png'  # 限制文件名长度
    
    # 设置标签和范围
    ylabel = f'{variable} [{unit}]'
    ymin = min_y - 0.005 * abs(min_y) if min_y != 0 else -1
    ymax = max_y + 0.005 * abs(max_y) if max_y != 0 else 1
    
    # 绘制折线图
    plot_point_hourly_line_chart(point_data, title_line, ylabel, ymin, ymax, output_path)


def plot_point_hourly_line_diff(scenario_index1, scenario_index2, variable, unit, points):
    """
    绘制两个情景下经纬度点的差值折线图（情景2 - 情景1）
    
    Args:
        scenario_index1: 第一个情景索引（基准情景）
        scenario_index2: 第二个情景索引（对比情景）
        variable: 变量名（如'T2'）
        unit: 单位（如'°C'）
        points: 经纬度点列表，格式为 [(lon1, lat1, name1), (lon2, lat2, name2), ...]
    """
    scenario_dir1 = config.wrf_scenarios[scenario_index1]
    scenario_dir2 = config.wrf_scenarios[scenario_index2]
    
    # 获取两个情景下的点数据
    point_data1 = get_point_hourly_data(scenario_dir1, variable, points)
    point_data2 = get_point_hourly_data(scenario_dir2, variable, points)
    
    if not point_data1 or not point_data2:
        print("没有有效的点数据")
        return
    
    # 计算差值（情景2 - 情景1）
    diff_data = {}
    for point_name in point_data1:
        if point_name in point_data2:
            values1 = point_data1[point_name]
            values2 = point_data2[point_name]
            # 确保两个情景的数据长度相同
            min_len = min(len(values1), len(values2))
            diff_values = [v2 - v1 for v1, v2 in zip(values1[:min_len], values2[:min_len])]
            diff_data[point_name] = diff_values
    
    if not diff_data:
        print("没有共同的点数据")
        return
    
    # 计算数据范围
    all_values = []
    for values in diff_data.values():
        all_values.extend(values)
    if not all_values:
        print("没有数据值")
        return
    
    max_y = max(all_values)
    min_y = min(all_values)
    
    # 创建输出目录
    dir_output = os.path.join(config.pic_put_path, f'point_line_chart/{variable}')
    os.makedirs(dir_output, exist_ok=True)
    
    # 构建标题
    scenario_name1 = config.name_scenario[scenario_index1]
    scenario_name2 = config.name_scenario[scenario_index2]
    title_line = f'{variable} 24小时差值（经纬度点）\n{scenario_name2} - {scenario_name1}'
    
    # 生成文件名
    point_names = '_'.join([name.replace(' ', '_') for name in diff_data.keys()])
    output_path = fr'{dir_output}\{title_line.replace(' ', '_').replace('\n', '_')}_{point_names[:50]}.png'  # 限制文件名长度
    
    # 设置标签和范围
    ylabel = f'{variable} 差值 [{unit}]'
    # 确保y轴范围包含0
    ymin = min(min_y - 0.05 * abs(min_y), -0.1) if min_y != 0 else -1
    ymax = max(max_y + 0.05 * abs(max_y), 0.1) if max_y != 0 else 1
    
    # 绘制折线图
    plot_point_hourly_line_chart(diff_data, title_line, ylabel, ymin, ymax, output_path)


if __name__ == '__main__':
    # 示例：绘制指定经纬度点的折线图
    print("绘制经纬度点的折线图...")
    
    # 定义经纬度点列表 [(经度, 纬度, 点名称), ...]
    # 使用模拟域中心附近的点（根据配置文件中的WRF_area_longitude和WRF_area_latitude）
    test_points = [
        (114.3, 30.6, '中心点'),
        (114.4, 30.6, '东点'),
        (114.2, 30.6, '西点'),
        (114.3, 30.7, '北点'),
        (114.3, 30.5, '南点')
    ]
    
    # 调用函数绘制折线图
    plot_point_hourly_line(1, 'T2', '°C', test_points)
    
    # 示例：绘制两个情景的差值折线图
    print("\n绘制两个情景的差值折线图...")
    plot_point_hourly_line_diff(0, 1, 'T2', '°C', test_points)
