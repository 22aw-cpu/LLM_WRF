'''
计算历史LCZ转移到未来LCZ的情况
原本位置上是什么类别——————————现在是什么类别
'''
import numpy as np
def compute_lcz_transition_matrix(dict_before, dict_after):
    """
    计算土地利用类型（LCZ）之间的转移矩阵。

    参数:
        dict_before (dict): 初始状态的土地类型字典，格式 {lcz_class: [(row, col), ...]}
        dict_after (dict): 最终状态的土地类型字典，格式 {lcz_class: [(row, col), ...]}
        lcz_classes (list or range): 所有可能的土地类型编号，默认为 0~10

    返回:
        np.ndarray: 转移矩阵，形状为 (len(lcz_classes), len(lcz_classes))
    """
    # 初始化转移矩阵
    lcz_classes=[2,3,4,5,6,8,9,10,11]
    matrix = np.zeros((len(lcz_classes), len(lcz_classes)), dtype=int)

    # 构建反向映射：从坐标到原始土地类型
    coord_to_class_before = {}
    for lcz_class, coords in dict_before.items():
        for coord in coords:
            coord_tuple = tuple(coord)  # 将列表转为元组
            coord_to_class_before[coord_tuple] = lcz_class

    # 遍历最终状态的所有坐标
    for new_class, coords in dict_after.items():
        for coord in coords:
            coord_tuple = tuple(coord)  # 将列表转为元组
            if coord_tuple in coord_to_class_before:
                old_class = coord_to_class_before[coord_tuple]
                row = list(lcz_classes).index(old_class)
                col = list(lcz_classes).index(new_class)
                matrix[row, col] += 1

    return matrix