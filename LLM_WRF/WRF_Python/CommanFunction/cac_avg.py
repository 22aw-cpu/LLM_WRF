# 计算一个字典每个键的平均值
def avg_dict(diction_1):
    # 创建一个空字典来存储差值结果
    avg_dict = {}

    # 遍历每个 LCZ 类别
    for key in diction_1:
        # 计算 scenario_4 和 scenario_2 中对应键的平均值差值
        avg_1 = sum(diction_1[key]) / len(diction_1[key])
        avg_1=round(avg_1,2)
        # 将差值存入新的字典
        avg_dict[key] = avg_1

    return avg_dict