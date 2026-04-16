from CommanFunction import Wuhan_Points
from CommanFunction import Chart

# 将所有类别分为自然和建成区
# 绘制环状图
def merge_div_keys(all_class):
    # 创建一个新的字典用于存储结果
    divided_dict = {}

    # 用于存储所有键<=30的值
    values_for_key_30 = []
    values_for_LCZ = []


    for key, value in all_class.items():
        if key <= 30:
            # 将所有键<=30的值添加到列表中
            values_for_key_30.extend(value)
        else:
            # 其他键直接复制到新字典中
            values_for_LCZ.extend(value)


    divided_dict['Natural Area'] = values_for_key_30
    divided_dict['Built-up Area'] = values_for_LCZ

    return divided_dict

# 只保留LCZ的部分
def only_LCZ(all_class):
    # 创建一个新的字典用于存储结果
    merged_dict = {}
    for key, value in all_class.items():
        if key > 30:
            merged_dict[key] = value

    return merged_dict

built_colors=[
    '#cd0000',  # 32  LCZ2
    '#fb0000',  # 33 LCZ3
     '#be4b00',  # 34 LCZ4
    '#f76700',  # 35 LCZ5
     '#ff9b56',  # 36 LCZ6
     '#bdbdbd',  # 38 LCZ8
    '#fecdac',  # 39 LCZ9
    '#565253'  # 40 LCZ10
]
two_colors=[
    '#27ae60',# 1 nature
    '#d2b4de' # 32  LCZ2
]

time_scenario='C24LCZ60_ecology'#C24LCZ60_ecology,C24LCZ60_fast,C24LCZ60_nature,2024_History
all_class=Wuhan_Points.points_LCZ_landuse(time_scenario, 1, 41)

# sorted() 函数返回一个由字典键组成的列表，reverse=True 表示降序排列
sorted_keys = sorted(all_class.keys())

# 创建一个新的字典，包含按从大到小排序后的键值对
sorted_all_class = {key: all_class[key] for key in sorted_keys}

natural_built=merge_div_keys(sorted_all_class)

built_lcz=only_LCZ(sorted_all_class)

title='Proportions of Land Use Types in 2024'#Ecological Protection ,Rapid Development, Natural Development,2024
# out_path=fr'E:\study_idea\小论文\pic\History2024.png'
# 形参1是外环，形参3是外环颜色
Chart.plot_concentric_donut_charts(title,built_lcz,natural_built,built_colors,two_colors)