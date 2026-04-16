import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np

from  WRF_Python.Color import LCZ_Color


def plot_lcz_donut_chart(value_to_coords,colors,save_path=None):
    """
    绘制LCZ类型的环状图，表示不同土地利用类型的占比。

    参数:
        value_to_coords (dict): 键为LCZ编号，值为对应的网格点坐标列表
    """
    # 统计每类LCZ的点数
    lcz_counts = {lcz: len(coords) for lcz, coords in value_to_coords.items()}

    # 提取标签和数值
    labels = [f'LCZ {lcz}' for lcz in lcz_counts.keys()]
    sizes = list(lcz_counts.values())

    # 绘制饼图/环状图
    fig, ax = plt.subplots(figsize=(8, 8))
    wedges, texts = ax.pie(sizes, colors=colors, startangle=90,
                           wedgeprops=dict(width=0.2))

    # 添加图例（LCZ类别说明）
    ax.legend(wedges, labels,
              title="LCZ Types",
              loc="center left",
              bbox_to_anchor=(1, 0, 0.5, 1))

    plt.setp(texts, color='black', fontsize=10)
    ax.axis('equal')  # 确保饼图为圆形
    ax.set_title('Proportion of LCZ Types in Wuhan City', fontsize=14)
    plt.tight_layout()
    # 如果提供了保存路径，则保存图表
    if save_path:
        plt.savefig(save_path, dpi=200, bbox_inches='tight')
    plt.show()

def plot_concentric_donut_charts(title,dict1, dict2, colors1, colors2,label1='Outer Ring', label2='Inner Ring', save_path=None):
    """
    绘制同心双环图（双层饼图/环状图）

    参数:
        dict1 (dict): 外环数据，键为分类名，值为对应数量或点列表
        dict2 (dict): 内环数据
        colors1 (list): 外环颜色列表
        colors2 (list): 内环颜色列表
        label1 (str): 外环图例标题
        label2 (str): 内环图例标题
        save_path (str or None): 图像保存路径，可选
    """

    # 统计每类的数量
    data1 = {k: len(v) if isinstance(v, list) else v for k, v in dict1.items()}
    data2 = {k: len(v) if isinstance(v, list) else v for k, v in dict2.items()}

    dict_key=dict1.keys()
    labels1=[]
    for key in dict_key:
        labels1.append(f'LCZ {int(key) - 30}')
    sizes1 = list(data1.values())
    total1 = sum(sizes1)
    percentages1 = [(size / total1) * 100 for size in sizes1]

    labels2 = [f"{k}" for k in data2.keys()]
    sizes2 = list(data2.values())
    total2 = sum(sizes2)
    percentages2 = [(size / total2) * 100 for size in sizes2]

    # 检查颜色数量是否足够
    if len(colors1) < len(sizes1) or len(colors2) < len(sizes2):
        raise ValueError("颜色列表长度不足，请提供更多颜色")

    # 创建图形和坐标轴
    fig, ax = plt.subplots(figsize=(9, 7))

    # 外环（大环）
    wedges1, texts1 = ax.pie(sizes1, radius=1.0, colors=colors1,
                            startangle=90, wedgeprops=dict(width=0.2),
                            pctdistance=0.85)

    # 内环（小环）
    wedges2, texts2 = ax.pie(sizes2, radius=0.7, colors=colors2,
                            startangle=90, wedgeprops=dict(width=0.15),
                            pctdistance=0.75)

    # 添加图例
    legend_elements1 = [
        plt.Rectangle((0, 0), 1, 1, color=colors1[i], label=f"{labels1[i]}: {percentages1[i]:.2f}%")
        for i in range(len(labels1))
    ]

    legend_elements2 = [
        plt.Rectangle((0, 0), 1, 1, color=colors2[i], label=f"{labels2[i]}: {percentages2[i]:.2f}%")
        for i in range(len(labels2))
    ]

    ax.legend(handles=legend_elements1 + legend_elements2, title="Categories",
              loc="center left", bbox_to_anchor=(1, 0, 0.5, 1))

    # 设置标题
    plt.setp(texts1, color='white', fontsize=8)
    plt.setp(texts2, color='white', fontsize=8)
    ax.set_title(title, fontsize=14)

    # 确保是正圆
    ax.axis('equal')

    # 布局优化
    plt.tight_layout()

    # 保存图像
    if save_path:
        plt.savefig(save_path, dpi=200, bbox_inches='tight')

    plt.show()

def plot_lcz_hourly_line(data_dict,title,y_label,ymin=None,ymax=None,save_path=None):
    """
    输入：LCZ_hours_avg 字典，格式 {lcz_type: [hour_0_avg, ..., hour_23_avg]}
    输出：绘制每种 LCZ 类型的小时变化折线图
    """
    plt.figure(figsize=(5, 4))
    # colors = ['#7d61a0', '#00ad4a',  '#994908', '#7d61a0', '#00ad4a',  '#00a7ee', '#00084f', '#ffb900']
    colors = ['#f80000', '#fb0000',  '#be4b00', '#f76700', '#ff9b56',  '#bdbdbd', '#fecdac', '#565253']
    markers = ['o', 's', '^', 'o', 's', ',', 'x','+']
    # markers = ['o', 's', '^', 'p', '*', 'v', 'D','H']
    i=0

    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 15
    plt.rcParams['font.weight'] = 'bold'  # 全局字体加粗

    for key in data_dict:
        data_dict[key] = data_dict[key][16:] + data_dict[key][:16]

    for lcz_type, values in data_dict.items():

        hours = list(range(24))
        # markerfacecolor = 'white', markeredgecolor = 'blue'
        if i in [2, 3, 4]:
            plt.plot(hours, values, label=f'LCZ {lcz_type}', marker=markers[i], markersize=6, markerfacecolor=colors[i]+'CD',
                     linestyle='-', color=colors[i], markeredgecolor=colors[i], lw=2)
        else:
            plt.plot(hours, values, label=f'LCZ {lcz_type}', marker=markers[i], markersize=6, markerfacecolor='white',
                     linestyle='-', color=colors[i], markeredgecolor=colors[i], lw=2)

        i=i+1

    custom_labels = ['L', 'E'] + [str(i) for i in range(2, 24)]


    # 使用 plt.gca() 获取当前的 Axes
    ax = plt.gca()
    # 在左侧外侧添加竖排标题（类似侧边标签）
    # plt.text(0.5, 0.02, title,
    #          transform=ax.transAxes,  # 使用轴坐标系
    #          verticalalignment='center',  # 文本垂直对齐到底部
    #          horizontalalignment='center',
    #          rotation=90,
    #          bbox=None)
    # plt.text(0.5, 0.02,title, ha='center', va='top', fontsize=12)

    # 使用 plt.figtext 添加底部标题
    plt.figtext(0.55, 1, title, ha='center', va='top')
    # ymin = -0.5
    # ymax = 1.4
    # 如果 ymin 和 ymax 都被提供，则设置 Y 轴的范围
    if ymin is not None and ymax is not None:
        plt.ylim(ymin, ymax)


    plt.xlabel('BJT', fontweight='bold')
    plt.ylabel(y_label, fontweight='bold')
    plt.xticks(hours[::4], [f"{h}:00" for h in hours[::4]])
    plt.grid(True, linestyle='-', alpha=0.9)
    # plt.legend(title='LCZ Types', bbox_to_anchor=(1.05, 1), loc='upper left')

    plt.legend(title='LCZ Types', bbox_to_anchor=(0., -0.3, 1., .102), loc='lower left',
               ncol=len(data_dict), mode="expand", borderaxespad=0.)

    # 设置图例在图像上方，每行四个图例项
    num_cols = 4
    num_rows = (len(data_dict) + num_cols - 1) // num_cols  # 计算需要的行数
    legend_height = 0.05 * num_rows  # 每行高度为 0.05，根据行数计算总高度

    legend = plt.legend(bbox_to_anchor=(0., 1.02, 1., legend_height),
               loc='lower left', ncol=num_cols, mode="expand", borderaxespad=0.,fancybox=False)
    # 给图例加边框（frame）
    legend.set_frame_on(True)  # 显示边框（默认可能关闭）

    spine_width = 1.5
    # 获取图例的边框对象
    frame = legend.get_frame()
    # 隐藏图例，但不删除图例对象
    legend.set_visible(False)

    # 设置边框颜色和线宽
    frame.set_edgecolor('black')  # 边框颜色
    frame.set_linewidth(spine_width)  # 边框线宽（和 spine 一致）

    # 设置边框线宽
    for spine in ax.spines.values():
        spine.set_linewidth(spine_width)

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, bbox_inches='tight')
        print(f'已经保存到{save_path}')
    plt.show()

def plot_lcz_hourly_line_legend (data_dict,title,y_label,ymin=None,ymax=None,save_path=None):
    """
    输入：LCZ_hours_avg 字典，格式 {lcz_type: [hour_0_avg, ..., hour_23_avg]}
    输出：绘制每种 LCZ 类型的小时变化折线图
    """
    # 8,6 或者 5  6
    plt.figure(figsize=(8, 7))
    colors = ['#f80000', '#fb0000', '#be4b00', '#f76700', '#ff9b56', '#bdbdbd', '#fecdac', '#565253']
    markers = ['o', 's', '^', 'o', 's', ',', 'x', '+']
    # markers = ['o', 's', '^', 'p', '*', 'v', 'D','H']
    i=0

    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 18
    plt.rcParams['font.weight'] = 'bold'  # 全局字体加粗

    for key in data_dict:
        data_dict[key] = data_dict[key][16:] + data_dict[key][:16]

    # 计算时间步长和x轴标签
    # 从第一个LCZ的数据点数量推断时间步长
    first_lcz_values = next(iter(data_dict.values()))
    num_points = len(first_lcz_values)
    
    # 计算时间步长
    time_step = 24 / num_points
    
    # 生成x轴坐标和标签
    hours = [i * time_step for i in range(num_points)]
    
    # 确定x轴刻度和标签
    if num_points <= 4:
        # 数据点较少时，显示所有标签
        x_ticks = hours
        x_labels = [f"{int(h)}:00" for h in hours]
    else:
        # 数据点较多时，每4小时显示一个标签
        x_ticks = [h for h in hours if h % 4 == 0]
        x_labels = [f"{int(h)}:00" for h in x_ticks]

    for lcz_type, values in data_dict.items():

        # markerfacecolor = 'white', markeredgecolor = 'blue'
        if i in [2, 3, 4]:
            plt.plot(hours, values, label=f'LCZ {lcz_type}', marker=markers[i], markersize=6, markerfacecolor=colors[i]+'CD',
                     linestyle='-', color=colors[i], markeredgecolor=colors[i], lw=2)
        else:
            plt.plot(hours, values, label=f'LCZ {lcz_type}', marker=markers[i], markersize=6, markerfacecolor='white',
                     linestyle='-', color=colors[i], markeredgecolor=colors[i], lw=2)

        i=i+1

    custom_labels = ['L', 'E'] + [str(i) for i in range(2, 24)]


    # 使用 plt.gca() 获取当前的 Axes
    ax = plt.gca()

    # 使用 plt.figtext 添加底部标题
    plt.figtext(0.55, 0.02, title, ha='center', va='top')
    # ymin = -0.5
    # ymax = 1.4
    # 如果 ymin 和 ymax 都被提供，则设置 Y 轴的范围
    if ymin is not None and ymax is not None:
        plt.ylim(ymin, ymax)


    plt.xlabel('UTC', fontweight='bold')
    plt.ylabel(y_label, fontweight='bold')


    # 设置 y 轴显示 5 个刻度
    yticks = np.linspace(ymin, ymax, num=5)
    plt.yticks(yticks.round(2))
    plt.xticks(x_ticks, x_labels)
    plt.grid(True, linestyle='-', alpha=0.9)
    # plt.legend(title='LCZ Types', bbox_to_anchor=(1.05, 1), loc='upper left')

    # plt.legend(title='LCZ Types', bbox_to_anchor=(0., -0.3, 1., .102), loc='lower left',
    #            ncol=len(data_dict), mode="expand", borderaxespad=0.)

    # 设置图例在图像上方，每行四个图例项
    num_cols = 4
    num_rows = (len(data_dict) + num_cols - 1) // num_cols  # 计算需要的行数
    legend_height = 0.05 * num_rows  # 每行高度为 0.05，根据行数计算总高度

    legend = plt.legend(bbox_to_anchor=(0., 1.02, 1., legend_height),
               loc='lower left', ncol=num_cols, mode="expand", borderaxespad=0.,fancybox=False)
    # 给图例加边框（frame）
    legend.set_frame_on(True)  # 显示边框（默认可能关闭）

    spine_width = 1.5
    # 获取图例的边框对象
    frame = legend.get_frame()
    # 隐藏图例，但不删除图例对象
    legend.set_visible(True)

    # 设置边框颜色和线宽
    frame.set_edgecolor('black')  # 边框颜色
    frame.set_linewidth(spine_width)  # 边框线宽（和 spine 一致）

    # 设置边框线宽
    for spine in ax.spines.values():
        spine.set_linewidth(spine_width)

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, bbox_inches='tight')
        print(f'已经保存到{save_path}')


def plot_dict_line_noLCZ(data_dict_1, data_dict_2,data_dict_3,title,):
    """
    根据字典绘制折线图，键为 x 轴，值为 y 轴

    :param data_dict: 字典，键作为 x 轴标签，值作为 y 轴数值
    :param title: 图形标题
    :param xlabel: x 轴标签
    :param ylabel: y 轴标签
    :param figsize: 图形大小
    :param marker: 数据点标记样式
    :param linestyle: 线条样式
    """

    # 提取键和值
    x = list(data_dict_1.keys())
    y_1 = list(data_dict_1.values())
    y_2 = list(data_dict_2.values())
    y_3 = list(data_dict_3.values())

    # 创建图形
    plt.figure(figsize=(10, 6))
    plt.plot(x, y_1, marker='o', linestyle='-',color='black')
    plt.plot(x, y_2, marker='o', linestyle='-',color='green')
    plt.plot(x, y_3, marker='o', linestyle='-',color='red')

    # 设置标题和标签
    plt.title(title)
    # plt.xlabel(xlabel)
    # plt.ylabel(ylabel)

    # 旋转 x 轴标签（如果键是字符串且较长）
    plt.xticks(rotation=0, ha='right')

    # 网格
    plt.grid(True, alpha=0.3,linestyle='-')

    # 自动调整布局，防止标签被截断
    plt.tight_layout()

    # 显示图形
    plt.show()

