from CommanFunction import Wuhan_Points
from CommanFunction import Chart

def LCZ_Nature(all_class):
    # 创建一个新的字典用于存储结果
    merged_dict = {}
    list_less_than_30 = []
    for key, value in all_class.items():
        if key <= 30:
            list_less_than_30.extend(value)
        if key > 30:
            key=int(key-30)
            merged_dict[key] = value

    if list_less_than_30:
        merged_dict[11] = list_less_than_30

    sorted_keys = sorted(merged_dict.keys())
    # 创建一个新的字典，包含按从大到小排序后的键值对
    merged_dict = {key: merged_dict[key] for key in sorted_keys}

    return merged_dict
'''
计算字典每个键的比例
'''
def propor_dict(all_class):
    # 计算总长度
    total_length = sum(len(values) for values in all_class.values())

    if total_length == 0:
        raise ValueError("字典中的所有值长度为0，无法计算比例。")

    # 计算每个键的占比
    proportions = {key: len(values) / total_length for key, values in all_class.items()}

    return proportions

time_scenario='2024_History','C24LCZ60_ecology','C24LCZ60_fast','C24LCZ60_nature'#C24LCZ60_ecology,C24LCZ60_fast,C24LCZ60_nature,2024_History
all_class_h=Wuhan_Points.points_LCZ_landuse(time_scenario[0], 1, 41)
all_class_e=Wuhan_Points.points_LCZ_landuse(time_scenario[2], 1, 41)

dict_class_bef=LCZ_Nature(all_class_h)
dict_class_aft=LCZ_Nature(all_class_e)

propor_class_bef=propor_dict(dict_class_bef)
propor_class_aft=propor_dict(dict_class_aft)

for key, _ in propor_class_bef.items():
    print(key)
    diff=propor_class_aft[key]-propor_class_bef[key]
    print(round(100*propor_class_aft[key],2))
    # print(round(diff*100,2))
    print(' ')





