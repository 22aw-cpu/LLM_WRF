def ToDecimalism(angle_str):
    # 先分割 '°'
    degree_parts = angle_str.split('°')
    degrees = float(degree_parts[0])   # 获取度数部分
    # 再分割 ' ' 和 "'"
    minute_second_part = degree_parts[1]  # 获取包含分钟和秒的部分
    minutes_seconds = minute_second_part.split('\'')  # 这里假设没有多余的空格
    minutes = float(minutes_seconds[0]) # 分钟
    seconds = float(minutes_seconds[1])# 秒
    deci = degrees + minutes / 60 + seconds / 3600
    return deci


points = [("114°23'3", "30°30'16"),("114°24'35", "30°30'54"),
        ("114°25'25", "30°35'19"),("114°22'21", "30°37'18"),
        ("114°13'51", "30°38'24"),("114° 9'47", "30°30'41"),
        ("114°21'10", "30°28'5"),("114°13'43.63", "30°34'14.71"),
        ("114°16'6", "30°27'36"),("114°17'21", "30°32'22"),
        ("114°18'21", "30°33'0"),("114°16'6", "30°36'17"),
        ("114°15'18", "30°34'20"),("114°16'50", "30°34'59"),
        ("114°15'24", "30°32'44"),("114°20'35", "30°31'27"),
        ("114°3'1.83", "30°35'51.99")]
places =["武汉工程","华中科技","武汉城市学院","武汉科技","武汉轻工","江汉大学",
         "华中农业","武汉船舶学院","湖北工商学院","武汉音乐学院","武汉中学",
         "北湖区小学","义烈巷小学","第十九中学","第三初级中学","武汉理工大学","武汉气象站"]


points_pub=[(114.335,30.3428),(114.39,30.87),(114.84 ,30.84),(114.01,30.52)]
places_pubStation=["江夏","黄陂","新洲","蔡甸"]
# 用来验证的观测点,索引: 6,16,3,9,5


# 输入的地理坐标字符串
# 使用正则表达式来分割字符串

# 存放经纬度
deci_list=[]
for lon,lat in points:

    lon_deci = ToDecimalism(lon)
    lat_deci = ToDecimalism(lat)
    deci_list.append([lon_deci,lat_deci])
for lon,lat in deci_list:
    print(lon,lat)