def average_of_dict_values(data_dict):
    """
    计算并返回字典中所有值的平均值。

    :param data_dict: 包含数值类型值的字典。
    :return: 字典值的平均数作为一个浮点数。
    """
    values = data_dict.values()
    total = sum(values)
    average = total / len(values)

    return average


# 计算两个字典的差值，它们的键是一致的
# 返回一个字典
def difference_dict(diction_1,diction_2):
    # 创建一个空字典来存储差值结果
    difference_dict = {}

    # 遍历每个 LCZ 类别
    for key in diction_1:
        # 计算 scenario_4 和 scenario_2 中对应键的平均值差值
        avg_1 = sum(diction_1[key]) / len(diction_1[key])
        avg_2 = sum(diction_2[key]) / len(diction_2[key])
        difference = round(avg_1 - avg_2, 2)

        # 将差值存入新的字典
        difference_dict[key] = difference

    return difference_dict

# 这个方法是传入和字典，每个键只有一个值
def difference_dict_avg(diction_1,diction_2):
    # 创建一个空字典来存储差值结果
    difference_dict = {}

    # 遍历每个 LCZ 类别
    for key in diction_1:

        difference = round(diction_1[key] - diction_2[key], 2)
        # 将差值存入新的字典
        difference_dict[key] = difference

    return difference_dict

def subtract_dicts(dict1, dict2):
    '''
    现有两个字典，两个字典的键是一致的，每个键的值的数量也是一致的：字典1键1的第一个值-字典2键1的第一个值，字典1键1的第2个值-字典2键1的第2个值，以此类推得到一个新字典
    '''
    result_dict = {}
    for key in dict1:
        if key in dict2:
            # 对应位置的元素相减
            subtracted_list = [a - b for a, b in zip(dict1[key], dict2[key])]
            result_dict[key] = subtracted_list
        else:
            # 如果 dict2 没有对应的 key，可以选择跳过或处理
            result_dict[key] = dict1[key]  # 或者赋值为 None 或其他默认值
    return result_dict