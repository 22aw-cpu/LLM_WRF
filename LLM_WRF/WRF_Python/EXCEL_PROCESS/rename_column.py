import pandas as pd
import os

# 指定文件夹路径
folder_path = r'E:\WRF\wrfout_excel\wuhan_station'  # 注意：使用原始字符串（加 r）避免转义问题

# 检查路径是否存在
if not os.path.exists(folder_path):
    raise FileNotFoundError(f"指定的路径不存在: {folder_path}")

# 定义输出文件夹（可以与原文件夹相同，也可以另设）
output_folder = fr'E:\WRF\wrfout_excel\CompareData'

# 确保输出文件夹存在
os.makedirs(output_folder, exist_ok=True)

# 遍历文件夹中所有的 .xlsx 文件
for filename in os.listdir(folder_path):
    if filename.endswith('.xlsx') or filename.endswith('.xls'):
        file_path = os.path.join(folder_path, filename)

        try:
            # 读取 Excel 文件
            df = pd.read_excel(file_path)

            # 确保至少有两列
            if df.shape[1] < 2:
                print(f"⚠️ 跳过 {filename}：列数少于2")
                continue

            # 修改列名
            df.rename(columns={df.columns[0]: 'Time', df.columns[1]: '实测气温'}, inplace=True)

            # 转换时间格式
            df['Time'] = pd.to_datetime(df['Time'], format='%Y-%m-%d %H:%M %z').dt.strftime('%m/%d/%H')

            # 保留前两列
            df = df[['Time', '实测气温']]

            # 生成输出文件路径
            output_file_name = f"CompareData{filename}"
            output_file_path = os.path.join(output_folder, output_file_name)

            # 保存到 Excel
            df.to_excel(output_file_path, index=False)
            print(f"✅ 已处理并保存: {output_file_path}")

        except Exception as e:
            print(f"❌ 处理 {filename} 时出错: {e}")

print("🎉 所有文件处理完成！")