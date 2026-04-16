# 功能：将模拟的数据追加到实测数据表格中，并对应相应的时间
# 1.先读取实测数据的表格，按照名称寻找对应的模拟数据的表格

import os
import pandas as pd


# 存放观测数据的地址
ObservationExcels="E:\WRF\wrfout_excel\CompareData"
# 存放模拟数据的地址
time_scenario= "2024_history"#文件夹的名字
SimulationExcels=f"E:\WRF\EXCEL\{time_scenario}"


for filename in os.listdir(ObservationExcels):
    # 检查文件名是否以'.xlsx'结尾
    if filename.endswith('.xlsx'):
        parts = filename.split('.')
        words = parts[0]
        print(f'{words}')
        place=words.split('CompareData')[1]
        SimulationData=f'{SimulationExcels}\{place}_T2.xlsx'

        # 检查 SimulationData 文件是否存在
        if not os.path.exists(SimulationData):
            print(f"文件 {SimulationData} 不存在，跳过处理。")
            continue  # 跳过当前循环，继续处理下一个文件

        print(f"正在处理:{place}")
        # 读取观测数据表格
        observation_df = pd.read_excel(os.path.join(ObservationExcels, filename))

        # 检查是否已经存在“模拟气温”列
        column_name = f'{time_scenario}气温'
        if f'{time_scenario}气温' in observation_df.columns:
            print(f"文件 {filename} 中已存在 '{column_name}' 列，正在删除...")
            # 删除该列
            observation_df.drop(columns=[column_name], inplace=True)
            print(f"文件 {filename} 中已存在 '模拟气温' 列，跳过合并。")

        # 读取模拟数据表格
        simulation_df = pd.read_excel(SimulationData)

        # 假设时间列名为 'time'，实测气温列名为 '实测气温'，模拟气温列名为 '模拟气温'
        # 将两个表格通过时间列进行合并
        merged_df = pd.merge(observation_df, simulation_df, on='Time', how='left')

        # 保存更新后的表格
        merged_df.to_excel(os.path.join(ObservationExcels, filename), index=False)
