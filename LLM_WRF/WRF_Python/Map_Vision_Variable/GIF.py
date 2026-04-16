import os
from PIL import Image
from datetime import datetime, timedelta

# 定义图片所在目录
case_var=r'2060_cr_wind_speed'#2024_history,2060_case2,2060_GR,2060_cr
file_dir = r"E:\study_idea\小论文"
image_dir = os.path.join(file_dir,case_var)
var=case_var.split('_')[2]
print(var)

# 定义起始时间、终止时间和频率
start_time_str = "07-28-08"  # 起始时间，格式为月-日-时
end_time_str = "08-07-08"    # 终止时间，格式为月-日-时
frequency_hours = 1  # 每小时生成一个图片

# 解析起始时间和终止时间
start_time = datetime.strptime(start_time_str, "%m-%d-%H")
print(start_time)
end_time = datetime.strptime(end_time_str, "%m-%d-%H")
print(end_time)

# 根据时间范围生成图片文件名列表
current_time = start_time.replace(year=1900)  # 假设年份为2023或根据实际情况调整
image_files = []
while current_time <= end_time:
    print(current_time)
    image_name = current_time.strftime("%m-%d-%H") + f"_{var}_speed.png"  # 假设图片格式为.jpg，并添加_T2后缀
    print(image_name)
    image_path = os.path.join(image_dir, image_name)
    if os.path.exists(image_path):  # 确保图片存在
        image_files.append(image_path)
    else:
        print(f"警告：图片 {image_name} 不存在")
    current_time += timedelta(hours=frequency_hours)  # 增加时间间隔

# 打开所有图片并加载到列表中
if not image_files:
    raise ValueError("未找到任何符合条件的图片")

images = [Image.open(f) for f in image_files]

# 确保所有图片大小一致（如果不同需要调整）
first_image = images[0]
# for img in images:
#     print(img.size)
#     if img.size != first_image.size:
#         raise ValueError("图片大小不一致，请确保所有图片大小相同")

# 保存为GIF文件
output_path = os.path.join(file_dir,case_var)
output_gif_path = os.path.join(output_path,f'{case_var}.gif')
images[0].save(
    output_gif_path,
    save_all=True,
    append_images=images[1:],
    duration=300,  # 每帧持续时间（毫秒）
    loop=0         # 0 表示无限循环
)

print(f"GIF文件已生成：{output_gif_path}")