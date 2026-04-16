from PIL import Image

def print_unique_image_colors(image_path):
    # 用于存储已遇到的颜色的集合
    seen_colors = set()

    # 打开图像文件
    with Image.open(image_path) as img:
        # 遍历图像中的每个像素
        for x in range(img.width):
            for y in range(img.height):
                # 获取指定像素的颜色
                pixel_color = img.getpixel((x, y))

                # 如果图像是RGBA模式，则只取RGB值忽略透明度
                if img.mode == "RGBA":
                    r, g, b, _ = pixel_color
                else:
                    r, g, b = pixel_color

                # 将RGB值转换为十六进制表示形式
                hex_color = "#{:02x}{:02x}{:02x}".format(r, g, b)

                # 如果该颜色尚未被记录，则打印并添加到集合中
                if hex_color not in seen_colors:

                    seen_colors.add(hex_color)
    print(seen_colors)

# 调用函数，传入目标图片路径
pic_path = fr'E:\study_idea\小论文\参考图片\color_distribution.png'
print_unique_image_colors(pic_path)