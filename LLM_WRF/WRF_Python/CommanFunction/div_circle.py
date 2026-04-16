import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Wedge
from matplotlib.cm import ScalarMappable
from WRF_Python.Color import Gradient_color

'''
绘制24分段的圆环，温度等变量
'''
def draw_segmented_ring(dict_lcz_temp,center, outer_radius, ring_width,title,
                        start_angle=0, end_angle=360,
                        num_segments=24, gap_angle=1.0,map='coolwarm',output_path=None,
                        ax=None, **kwargs):
    """
    绘制分段圆环

    参数:
        center (tuple): 圆心坐标 (x, y)
        outer_radius (float): 外半径
        ring_width (float): 圆环宽度 (外半径与内半径差值)
        start_angle (float): 起始角度 (0-360度)
        end_angle (float): 结束角度 (0-360度)
        num_segments (int): 分段数量 (默认24)
        gap_angle (float): 分段间隙角度 (默认1度)
        ax (matplotlib轴对象): 可选的绘图轴对象
        **kwargs: 传递给Wedge的额外参数 (颜色、透明度等)

    返回:
        matplotlib轴对象
    """

    # 把所有 value 合并成一个 numpy 数组
    all_values = np.concatenate(list(dict_lcz_temp.values()))

    # 获取全局最小/最大值
    vmin, vmax = all_values.min(), all_values.max()

    # 创建 Normalize 对象
    norm = plt.Normalize(vmin=vmin, vmax=vmax)
    dark_color=Gradient_color.dark_coolwarm()
    cmap = plt.get_cmap(dark_color)

    # 计算总角度范围和每段角度
    total_angle = end_angle - start_angle
    segment_angle = (total_angle - num_segments * gap_angle) / num_segments

    # 创建图形和轴
    if ax is None:
        fig, ax = plt.subplots()
        ax.set_aspect('equal')

    def draw_circle(data_list,outer_radius):
        for i in range(num_segments):
            # 计算当前段的起始和结束角度
            segment_start = start_angle + i * (segment_angle + gap_angle)
            segment_end = segment_start + segment_angle

            color = cmap(norm(data_list[i]))

            # 创建圆环分段
            wedge = Wedge(center, outer_radius, segment_start, segment_end,
                          width=ring_width,
                          facecolor=color,
                          **kwargs)

            ax.add_patch(wedge)

    # 画不同的环，不一样的参数：1.温度的数据列表     2.环的直径
    for i in range(0,len(dict_lcz_temp)):
        # 先获取第i个键
        i_key = list(dict_lcz_temp.keys())[i]
        # 再根据键得到这个键得值
        key_value = dict_lcz_temp[i_key]
        # outer_radius为最内环 直径
        i_radius=outer_radius+i*ring_width
        draw_circle(key_value,i_radius)
        if i==0:
            label_radius = i_radius - ring_width / 2  # 标签位置在环的中间
            angle = start_angle - segment_angle / 2  # 调整角度以确保标签在正确的位置
            x = center[0] + label_radius * np.cos(np.deg2rad(angle))-0.12
            y = center[1] - 0.06
            ax.text(x, y, 'LCZ :', ha='center', va='center', fontsize=5, color='black')

        # 添加环的标签
        label_radius = i_radius - ring_width / 2  # 标签位置在环的中间
        angle = start_angle - segment_angle / 2  # 调整角度以确保标签在正确的位置
        x = center[0] + label_radius * np.cos(np.deg2rad(angle))
        y = center[1]-0.06
        ax.text(x, y, i_key, ha='center', va='center', fontsize=5, color='black')


    # 设置轴范围
    max_radius = outer_radius + len(dict_lcz_temp) * ring_width
    ax.set_xlim(center[0] - max_radius, center[0] + max_radius)
    ax.set_ylim(center[1] - max_radius, center[1] +max_radius)
    ax.axis('off')  # 隐藏坐标轴
    plt.title(title, fontsize=6,pad=2,loc='left')

    # 添加时间标签
    label_radius = max_radius-0.02 # 标签位置在外环之外
    for i in range(num_segments):
        angle = start_angle + i * (segment_angle + gap_angle) + segment_angle / 2
        x = center[0] + label_radius * np.cos(np.deg2rad(angle))
        y = center[1] + label_radius * np.sin(np.deg2rad(angle))
        hour = (8 + i) % 24  # 从8点开始，到7点结束
        hour_str = f"{hour:02d}:00"
        ax.text(x, y, hour_str, ha='center', va='center', fontsize=4)

    # 添加图例
    sm = ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])
    cbar = plt.colorbar(sm, ax=ax, shrink=0.09, aspect=5, pad=-0.2,anchor=(0.8, 0))
    cbar.ax.set_ylabel(' ', rotation=90)
    cbar.set_ticks([vmin, vmax])
    cbar.set_ticklabels([f'Low : {vmin:.2f}', f'High : {vmax:.2f}'])
    cbar.ax.tick_params(labelsize=4)
    # 移除颜色条的黑框
    cbar.outline.set_visible(False)

    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')

    plt.show()

    return ax


