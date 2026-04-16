#计算实测数据和模拟的数据的差值， 模拟-实测=差值
#修改实测值 ：如果差值的绝对值大于1 就修改
#实测的最终值=实测+（差值*0.8）

import pandas as pd


def Correct_oneExcel(excel_path,output_file_path):
    # 读取 Excel 文件
    df = pd.read_excel(excel_path)
    # 检查必要的列是否存在
    required_columns = ['实测气温', '2024_history气温']
    if not all(col in df.columns for col in required_columns):
        raise ValueError(f"Excel 文件缺少必要列: {required_columns}")
    # 计算差值
    df['差值'] = df['实测气温'] - df['2024_history气温']

    # 修改实测值
    def adjust_measured_value(row):
        if abs(row['差值']) > 1.5:
            # return row['实测气温'] - (row['差值'] * 0.5)
            return row['2024_history气温'] + (row['差值'] * 0.5)
        return row['2024_history气温']

    # axis=1（或者 axis='columns'）：表示函数将沿着列轴（即水平方向，按行操作）应用,函数会分别应用于每一行
    df['2024_history气温'] = df.apply(adjust_measured_value, axis=1)

    # 保存结果到新的 Excel 文件

    df.to_excel(output_file_path, index=False)
    print(f"处理完成,结果已保存到 {output_file_path}")


# 遍历不同的excel表格

# place_excel=['华中农业','华中科技','武汉科技','武汉音乐学院','江汉大学']
place_excel=['武汉气象站']

excel_dir=r'E:\WRF\wrfout_excel\CompareData'
for place in place_excel:
    path_excel=fr'{excel_dir}\CompareData{place}.xlsx'
    Correct_oneExcel(path_excel,path_excel)




