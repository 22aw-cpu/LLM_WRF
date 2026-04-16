from CommanFunction import div_circle
from CommanFunction import hours_temp_circle
from CommanFunction import Chart
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np

from Color import LCZ_Color

'''
绘制每个LCZ 24小时的折线图
'''

def plot_lcz_days_line(data_dict, title, y_label, ymin=None, ymax=None, save_path=None):
 """
 输入：LCZ_hours_avg 字典，格式 {lcz_type: [hour_0_avg, ..., hour_23_avg]}
 输出：绘制每种 LCZ 类型的小时变化折线图
 """
 plt.figure(figsize=(9, 5))
 colors = ['#7d61a0', '#00ad4a', '#994908', '#7d61a0', '#00ad4a', '#00a7ee', '#00084f', '#ffb900']
 markers = ['o', 's', '^', 'o', 's', '*', 'D', 'v']
 # markers = ['o', 's', '^', 'p', '*', 'v', 'D','H']
 i = 0

 plt.rcParams['font.family'] = 'Times New Roman'
 plt.rcParams['font.size'] = 15
 plt.rcParams['font.weight'] = 'bold'  # 全局字体加粗

 for key in data_dict:
  data_dict[key] = data_dict[key][16:] + data_dict[key][:16]

 for lcz_type, values in data_dict.items():

  hours = list(range(24))
  # markerfacecolor = 'white', markeredgecolor = 'blue'
  if i in [2, 3, 4]:
   plt.plot(hours, values, label=f'LCZ {lcz_type}', marker=markers[i], markersize=6, markerfacecolor=colors[i] + 'CD',
            linestyle='-', color=colors[i], markeredgecolor=colors[i], lw=2)
  else:
   plt.plot(hours, values, label=f'LCZ {lcz_type}', marker=markers[i], markersize=6, markerfacecolor='white',
            linestyle='-', color=colors[i], markeredgecolor=colors[i], lw=2)

  i = i + 1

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
 plt.xticks(hours[::2], [f"{h}:00" for h in hours[::2]])
 plt.grid(True, linestyle='-', alpha=0.9)
 # plt.legend(title='LCZ Types', bbox_to_anchor=(1.05, 1), loc='upper left')

 # plt.legend(title='LCZ Types', bbox_to_anchor=(0., -0.3, 1., .102), loc='lower left',
 #            ncol=len(data_dict), mode="expand", borderaxespad=0.)

 # 设置图例在图像上方，每行四个图例项
 num_cols = 4
 num_rows = (len(data_dict) + num_cols - 1) // num_cols  # 计算需要的行数
 legend_height = 0.05 * num_rows  # 每行高度为 0.05，根据行数计算总高度

 legend = plt.legend(bbox_to_anchor=(0., 1.02, 1., legend_height),
                     loc='lower left', ncol=num_cols, mode="expand", borderaxespad=0., fancybox=False)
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




time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_fast','C60LCZ60_nature',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']
scenario_files=time_scenario[0]

temp_lczs=hours_temp_circle.LCZ_Hours(scenario_files)
output_path = fr'E:\study_idea\小论文\pic\line_hour\{scenario_files}compare46_24hours.svg'
print(temp_lczs[2])
print(len(temp_lczs[6]))

# 保留字典前两个键值对
temp_lczs = {k: temp_lczs[k] for k in list(temp_lczs.keys())[3:5]}
# pic_title=f'{scenario_files}'
# def plot_lcz_hourly_line(data_dict,title,y_label,save_path=None):
title_line=f'Hourly Average T2 in CTL'
ylabel='T2  [℃]'
# ymin = -0.5
# ymax = 1.4

plot_lcz_days_line(temp_lczs,title_line,ylabel,ymin=None,ymax=None,save_path=output_path)


