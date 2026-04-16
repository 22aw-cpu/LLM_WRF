import os
import pandas as pd


# 功能：删除不需要的日期的excel数据
def FilterData(excel):
    # 读取 Excel 文件
    df = pd.read_excel(excel)
    # 将日期列转换为 datetime 类型
    df['Time'] = pd.to_datetime(df['Time'], format='%m/%d/%H')
    # 筛选出指定日期的数据
    start_date = pd.to_datetime('07/15/00', format='%m/%d/%H')
    end_date = pd.to_datetime('08/18/23', format='%m/%d/%H')
    filtered_df = df[(df['Time'] >= start_date) & (df['Time'] <= end_date)]
    # 将时间列格式化为字符串，保持原格式
    filtered_df['Time'] = filtered_df['Time'].dt.strftime('%m/%d/%H').copy()
    # 覆盖原文件
    filtered_df.to_excel(excel, index=False)


# 存放数据的地址
Excels="E:\WRF\wrfout_excel\CompareData"

for filename in os.listdir(Excels):
    # 检查文件名是否以'.xlsx'结尾
    if filename.endswith('.xlsx'):
        # 构建文件的完整路径
        file_path = os.path.join(Excels, filename)
        # 调用函数处理文件
        FilterData(file_path)

