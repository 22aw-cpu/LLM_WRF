import glob
import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('WXAgg')  # 使用wxPython的后端
from PIctureLayout import TidyLayout
from pypinyin import pinyin, Style
from AI_API import AI_Translate
# 用途：1.读取excel,生成图表，折线图
# 读取Excel文件
file_path = r'E:\WRF\wrfout_excel\CompareData'

# 指定可视化的地点
# place="武汉气象站"
# 指定可视化的时间范围
start_time = pd.to_datetime('07/28/08', format='%m/%d/%H')
end_time = pd.to_datetime('08/07/08', format='%m/%d/%H')

def chinese_to_pinyin(text):
    # 转换为不带声调的拼音，并用空格连接
    return ' '.join([p[0] for p in pinyin(text, style=Style.NORMAL)])
def SavePicture(place):
    # 在 plt.show() 之前添加以下代码以保存图像
    output_dir = fr"E:\study_idea\小论文\pic\valia"  # 输出目录，请根据实际情况修改
    output_filename = f"\Chart_{place}.svg".replace("/","-")  # 使用时间作为文件名，避免特殊字符
    output_filepath = output_dir + output_filename
    # 确保输出目录存在
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    # 保存图像，当设置 bbox_inches='tight' 时，Matplotlib 会尝试自动调整图像的边界框，使其“紧贴”图形中所有元素的外缘
    plt.savefig(output_filepath, bbox_inches='tight')
def CompareData_Chart(place,start_time,end_time):
    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 25
    plt.rcParams['font.weight'] = 'bold'

    excel_path = f'{file_path}\CompareData{place}.xlsx'
    df = pd.read_excel(excel_path)
    # 假设Excel文件中有 'Time', 'temperature', '2024年' 三列
    # 将 'Time' 列转换为日期时间格式
    df['Time'] = pd.to_datetime(df['Time'], format='%m/%d/%H')

    # 过滤数据，只保留 '08/01/00' 到 '08/18/23' 之间的数据
    df_filtered = df[(df['Time'] >= start_time) & (df['Time'] <= end_time)].copy()

    # 将日期时间格式化为字符串（去掉年份）
    df_filtered.loc[:, 'Time_str'] = df_filtered['Time'].dt.strftime('%d/%H')
    # 创建一个新的列 'Index'，表示从 0 开始的行号
    df_filtered['Index'] = range(len(df_filtered))




    # 绘制图表
    plt.figure(figsize=(8,7 ))
    # df:读取excel的某一列,^是三角形，*是五角星
    plt.plot(df_filtered['Time_str'], df_filtered['实测气温'], label='Observed Value', marker='o', markerfacecolor='white',color='black',markersize=5,markeredgewidth=1)
    plt.plot(df_filtered['Time_str'], df_filtered['2024_History气温'], label='Baseline Case', marker='o',markerfacecolor='#fdeada', color='#e26200',markersize=5,markeredgewidth=1)

    # 设置图表标题和标签
    Eng_place =AI_Translate.translate_TO_ENG(place)
    print(Eng_place)

    # plt.title(f'{Eng_place} Observation')
    plt.xlabel('Time:[h]')
    plt.ylabel('Air Temperature[°C]')
    # plt.legend()

    # 设置字体
    plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
    # 设置x轴刻度格式
    # ticks：指定 X 轴刻度的位置（通常是数值或索引）。
    # labels：指定 X 轴刻度的标签（如 100~08-04 等）。
    # rotation：旋转标签的角度（如 45 度）。
    # 控制 X 轴标签间距
    n = 48  # 每 6 个数据点显示一个标签
    plt.xticks(range(0, len(df_filtered['Time_str']), n), df_filtered['Index'][::n], rotation=0)
    plt.yticks(rotation=0)
    # 显示网格
    plt.grid(True, linestyle='-', alpha=0.9,color='black')
    spine_width=1.5

    ax = plt.gca()
    # 设置边框线宽
    for spine in ax.spines.values():
        spine.set_linewidth(spine_width)
    # 显示图表
    plt.tight_layout()
    SavePicture(place)
    # plt.show()


os.chdir(file_path)
# 使用 glob 模块查找所有 .xlsx 文件
excel_files = glob.glob('compareData*.xlsx')

# 打印所有找到的 Excel 文件
for file in excel_files:
    filename=file.split('.')[0]
    place=filename.split('CompareData')[1]
    print(place)
    CompareData_Chart(place, start_time, end_time)

# 图片合并
# TidyLayout.layout_figures(4,0,f'Compared')
