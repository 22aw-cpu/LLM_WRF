import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.ticker import MultipleLocator

# 读取Excel文件
df = pd.read_excel(fr'E:\WRF\wrfout_excel\CompareData\bias.xlsx', sheet_name='Sheet1')

# 获取列名（假设第一行是列名）
column_names = df.columns.tolist()

# 提取RMSE和MB的数据
rmse_data = df.iloc[0, 1:].values  # 假设第一行是RMSE数据，去掉第一列（可能是索引或其它非数据列）
mb_data = df.iloc[1, 1:].values    # 假设第二行是MB数据，同上

# 创建一个包含所有学校名称的列表
schools = column_names[1:]  # 去掉第一个索引列

# 设置x轴的位置
x = range(len(schools))

fig, ax = plt.subplots()
bar_width = 0.35
opacity = 0.8

# 显示网格
plt.grid(True, linestyle='--', alpha=0.2)

rects1 = ax.bar(x, rmse_data, bar_width,
                alpha=opacity,
                color='#76EEC6',
                label='RMSE')

# 对于第二个柱状图，我们将x位置加上bar_width以使其偏移
rects2 = ax.bar([i + bar_width for i in x], mb_data, bar_width,
                alpha=opacity,
                color='#FFB5C5',
                label='MB')


ax.set_xlabel('  ')
ax.set_ylabel('单位：℃')
ax.set_title('RMSE and MB Values for Observation Points')
plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置字体为 SimHei
ax.yaxis.set_major_locator(MultipleLocator(0.5))  #y轴每隔2个单位设置一个刻度

# 将x轴上的标签设置为学校名称
ax.set_xticks([i + bar_width / 2 for i in x])
ax.set_xticklabels(schools)

ax.legend()

plt.show()
