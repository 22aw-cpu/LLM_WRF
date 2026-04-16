import pandas as pd
import matplotlib.pyplot as plt

# 用途：1.读取excel,生成图标
# 读取Excel文件
file_path = 'E:\WRF\EXCEL\华中科技2035ssp126.xlsx'  # 替换为您的Excel文件路径
df = pd.read_excel(file_path)

# 假设Excel文件中有 'Time', 'temperature', '2024年' 三列
# 将 'Time' 列转换为日期时间格式
df['Time'] = pd.to_datetime(df['Time'], format='%m-%d_%H')
# 将日期时间格式化为字符串（去掉年份）
df['Time_str'] = df['Time'].dt.strftime('%d-%H')

# 绘制图表
plt.figure(figsize=(10, 6))
# df:读取excel的某一列
plt.plot(df['Time_str'], df['temperature'], label='2035年预测气温', marker='o',markerfacecolor='white',markeredgecolor='blue')
plt.plot(df['Time_str'], df['2024年'], label='2024年观测气温', marker='x',color='red')

# 设置图表标题和标签
plt.title('华中科技大学观测点')
plt.xlabel('时间：天-时')
plt.ylabel('温度 (°C)')
plt.legend()
# 设置字体
plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置字体为 SimHei
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 设置x轴刻度格式
# ticks：指定 X 轴刻度的位置（通常是数值或索引）。
# labels：指定 X 轴刻度的标签（如 100~08-04 等）。
# rotation：旋转标签的角度（如 45 度）。
# 控制 X 轴标签间距
n = 8  # 每 6 个数据点显示一个标签
plt.xticks(range(0, len(df['Time_str']), n), df['Time_str'][::n], rotation=0)
# 显示网格
plt.grid(True, linestyle='--', alpha=1)

# 显示图表
plt.tight_layout()
plt.show()