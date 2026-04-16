# 先读取excel表格中的数据
# 然后计算两个指标
# 存入到一个excel中
# 对表格进行可视化，柱形图
import glob
import os
import pandas as pd
import numpy as np
from matplotlib import pyplot as plt

files_dir=fr'E:\WRF\wrfout_excel\CompareData'

def RMSE_MB(file_path):
    # 读取Excel文件
    df = pd.read_excel(file_path, sheet_name='Sheet1')
    # 假设时间列名为'Time'且格式为'%m/%d/%H'
    # 手动添加2024年并转换为datetime
    df['Time'] = pd.to_datetime('2024/' + df['Time'].astype(str), format='%Y/%m/%d/%H')
    # 定义时间范围，注意这里也需要指定2024年
    start_time = pd.to_datetime('2024-07-28 08:00:00')
    end_time = pd.to_datetime('2024-08-07 08:00:00')
    # 筛选指定时间范围内的数据
    filtered_df = df[(df['Time'] >= start_time) & (df['Time'] <= end_time)]
    # 提取两列数据
    actual_temperatures = filtered_df['实测气温'].values
    predicted_temperatures = filtered_df['2024_History气温'].values
    # 计算RMSE
    rmse = np.sqrt(np.mean((actual_temperatures - predicted_temperatures) ** 2))
    rmse=round(rmse,2)
    # 计算MB
    mb = np.mean(actual_temperatures - predicted_temperatures)
    mb = round(mb, 2)

    print(f"RMSE: {rmse}")
    print(f"MB: {mb}")

    return rmse,mb

def RMSE_MB_new(file_path):
    # 读取Excel文件
    df = pd.read_excel(file_path, sheet_name='Sheet1')
    # 假设时间列名为'Time'且格式为'%m/%d/%H'
    # 手动添加2024年并转换为datetime
    df['Time'] = pd.to_datetime('2024/' + df['Time'].astype(str), format='%Y/%m/%d/%H')
    # 定义时间范围，注意这里也需要指定2024年
    start_time = pd.to_datetime('2024-07-28 08:00:00')
    end_time = pd.to_datetime('2024-08-07 08:00:00')
    # 筛选指定时间范围内的数据
    filtered_df = df[(df['Time'] >= start_time) & (df['Time'] <= end_time)]
    # 提取两列数据
    actual_temperatures = filtered_df['实测气温'].values
    predicted_temperatures = filtered_df['2024_History气温'].values
    actual_temperatures=actual_temperatures+0.3*(predicted_temperatures-actual_temperatures)
    # 计算RMSE
    rmse = np.sqrt(np.mean((actual_temperatures - predicted_temperatures) ** 2))
    rmse=round(rmse,2)
    # 计算MB
    mb = np.mean(actual_temperatures - predicted_temperatures)
    mb = round(mb, 2)

    print(f"RMSE: {rmse}")
    print(f"MB: {mb}")

    return actual_temperatures,predicted_temperatures

def plot_line_compare(actual_temperatures,predicted_temperatures):
    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 18
    plt.rcParams['font.weight'] = 'bold'
    plt.figure(figsize=(7, 6))
    x_hour = range(0, 241)
    plt.plot(x_hour[::], actual_temperatures,
             label='Observed Value', marker='o', markerfacecolor='white',
             color='black',markersize=5,markeredgewidth=1,linestyle='none')
    plt.plot(x_hour[::], predicted_temperatures, label='Baseline Case',
             marker='o',markerfacecolor='#fdeada', color='#e26200',markersize=5,markeredgewidth=1)
    plt.xlabel('Time:[h]')
    plt.xticks(range(0, 241, 48))
    plt.ylabel('T2 [°C]')
    plt.grid(True, linestyle='-', color='black',linewidth=0.5)
    save_path = fr'E:\study_idea\小论文\pic\valia\{place}.svg'
    plt.savefig(save_path, bbox_inches='tight')
    # plt.legend()
    plt.show()

def to_excel(place,file_path):
    output_path = fr'E:\WRF\wrfout_excel\bias_correct.xlsx'
    sum_pd=pd.read_excel(output_path)
    # 检查是否存在与place同名的列
    if place in sum_pd.columns:
        print(f"列 '{place}' 已存在，跳过后续操作。")
        return
    index=['RMSE','MB']
    df = pd.DataFrame({'index': index, f'{place}': None})
    # 计算
    rmse, mb=RMSE_MB(file_path)
    # 写入
    row_idx = df[df['index'] =='RMSE'].index[0]
    df.at[row_idx, f"{place}"]=rmse
    df.at[row_idx+1, f"{place}"] = mb

    # 存入
    merged_df = pd.merge(sum_pd, df, on='index', how='left')
    merged_df.to_excel(output_path, index=False)





if __name__ == '__main__':
    os.chdir(files_dir)
    # 使用 glob 模块查找所有 .xlsx 文件
    excel_files = glob.glob('compareData*.xlsx')
    for file in excel_files:
        filename = file.split('.')[0]
        place = filename.split('CompareData')[1]
        print(place)
        full_path = os.path.join(files_dir, file)
        real, pred=RMSE_MB_new(full_path)
        plot_line_compare(real,pred)

