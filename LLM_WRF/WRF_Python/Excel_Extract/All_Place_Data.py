# 提取到一个新的表格
import pandas as pd
import os


# 功能：将实测的气温数据整理到新的excel表格中
# 1.从CoordinateProcess导入地点的坐标和名称
# 2.和filename拼接成完成的路径，以及拼接完成的输出路径
# 3.定义方法，要输入的形参是地点名称，如果没有对应文件就打印出问题

def ExtractData_FromMeanExcel(ExcelName):
    # 假设你的数据文件名为 'temperature_data.csv'，并且第一列是日期，后续列为每小时温度。
    # 请根据实际的数据文件路径调整 'filename' 变量。
    parts = ExcelName.split('mean')
    chinese_part = parts[0]
    filename = f'E:\WRF\ValuableObservation\\{ExcelName}'
    # 使用 pandas 加载数据
    df = pd.read_excel(filename)
    # 将第一列（日期）转换为    日期时间格式,   df.iloc[:, 0] 是用来选取 DataFrame 中所有行（因为使用了 :）的第一个列（因为索引是 0）
    df['datetime'] = pd.to_datetime(df.iloc[:, 1], errors='coerce')
    # 创建一个新的 DataFrame 来存储结果
    result_df = pd.DataFrame()
    # 目标日期
    target_date = pd.to_datetime('2024-08-19')
    for i in range(len(df)):
        if pd.notna(df.loc[i, 'datetime']):  # 检查是否不是 NaT not a time
            date_str = df.loc[i, 'datetime']  # 格式化日期

            # 如果当前日期大于或等于目标日期，则停止处理
            if date_str >= target_date:
                print(f"Stopping at date: {date_str.strftime('%Y-%m-%d')}")
                break
            date_str = date_str.strftime('%m/%d')
            temp_rows = []
            for hour in range(24):  # 假定每天有24小时的数据
                time_str = f'{date_str}/{hour:02d}'
                temp = df.iloc[i, hour + 2]  # 第二列及以后为温度数据，+1是因为第一列是日期
                temp_rows.append({'Time': time_str, '实测气温': temp})

            result_df = pd.concat([result_df, pd.DataFrame(temp_rows)], ignore_index=True)
        else:
            print(f"Skipping row {i} due to missing datetime.")
    # 打印结果或保存到新文件
    print(result_df)
    # 如果需要保存到新的 excel 文件中
    result_df.to_excel(fr'E:\WRF\wrfout_excel\CompareData\CompareData{chinese_part}.xlsx', index=False)

directory = r'E:\WRF\ValuableObservation'
# 遍历目录中的文件
for filename in os.listdir(directory):
    # 检查文件名是否以'.xlsx'结尾并且包含'mean'
    if filename.endswith('.xlsx') and 'mean' in filename:
        print(f"正在处理:{filename}")
        ExtractData_FromMeanExcel(filename)


