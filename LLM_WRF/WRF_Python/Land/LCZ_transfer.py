from CommanFunction import Wuhan_Points
from CommanFunction import Caculate_LCZ_tran
from CommanFunction import Chord
import pickle
'''
绘制玄图
'''
# 改变字典键，把31变成1

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


def plot_confusion_matrix(matrix, class_labels=None, title='Custom Confusion/Transition Matrix', cmap='viridis'):
    """
    绘制一个美观的混淆矩阵/转移矩阵图。

    参数:
    - matrix (np.ndarray): 待绘制的转移矩阵（二维数组）。
    - class_labels (list, optional): 矩阵的行/列标签。如果为 None，则使用默认的索引。
    - title (str): 图表的标题。
    - cmap (str): Matplotlib/Seaborn 的颜色图名称 (e.g., 'viridis', 'YlGnBu', 'rocket_r')。
    """

    # 将输入转换为 NumPy 数组
    matrix = np.array(matrix)

    # 确定标签（如果未提供，则使用索引）
    if class_labels is None:
        num_classes = matrix.shape[0]
        class_labels = [str(i + 1) for i in range(num_classes)]

    # 确保标签数量与矩阵维度匹配
    if len(class_labels) != matrix.shape[0]:
        raise ValueError("The number of labels must match the matrix dimensions.")

    plt.figure(figsize=(10, 8))

    # --- 1. 使用 seaborn 绘制热力图 ---
    # `annot=True` 在单元格中写入数据值
    # `fmt='d'` 确保数字以整数格式显示
    # `linewidths=.5` 添加单元格边框
    # `linecolor='white'` 设置边框颜色
    # `cbar=True` 显示颜色条
    sns.heatmap(
        matrix,
        annot=True,
        fmt='d',  # 格式化为整数
        cmap=cmap,  # 颜色方案
        cbar=True,  # 显示颜色条
        linewidths=0.5,
        linecolor='lightgray',
        xticklabels=class_labels,
        yticklabels=class_labels,
        cbar_kws={'label': 'Number of Samples'}  # 颜色条标签
    )

    # --- 2. 设置轴标签和标题 ---
    plt.title(title, fontsize=16, pad=20)
    plt.ylabel('Classified LCZ Data (Row)', fontsize=14)
    plt.xlabel('2024 classification', fontsize=14)

    # 优化布局，防止标签被裁剪
    plt.tight_layout()

    # 修复 matplotlib/seaborn 自动调整热力图边缘的问题
    # 这一步对于较新版本的 Matplotlib 尤其重要
    # plt.gca().set_ylim(len(class_labels), 0)

    plt.show()


import numpy as np
import plotly.graph_objects as go


def plot_transition_sankey(matrix, class_labels=None, title='Transition/Confusion Matrix Sankey Diagram'):
    """
    使用 Plotly 绘制转移矩阵（混淆矩阵）的桑基图。

    桑基图表示了从 "来源类别" (矩阵的列/Reference) 到 "目标类别" (矩阵的行/Classified) 的流量转移。

    参数:
    - matrix (list or np.ndarray): 待绘制的转移矩阵（二维数组）。
    - class_labels (list, optional): 类别标签列表。如果为 None，则使用默认的索引标签。
    - title (str): 图表的标题。
    """
    matrix = np.array(matrix)
    num_classes = matrix.shape[0]

    # --- 1. 设置标签 ---
    if class_labels is None:
        class_labels = [f'Class {i + 1}' for i in range(num_classes)]

    if len(class_labels) != num_classes:
        raise ValueError("The number of class_labels must match the matrix dimensions.")

    # 来源节点标签 (Reference Data/列标签)
    source_node_labels = [f'Reference: {label}' for label in class_labels]

    # 目标节点标签 (Classified Data/行标签)
    target_node_labels = [f'Classified: {label}' for label in class_labels]

    # 最终的节点标签列表
    node_labels = source_node_labels + target_node_labels

    # --- 2. 构造 Plotly 所需的 Source, Target, Value 列表 ---
    # Source 节点索引范围: 0 到 num_classes - 1
    # Target 节点索引范围: num_classes 到 2 * num_classes - 1

    source_indices = []
    target_indices = []
    flow_values = []

    for i in range(num_classes):  # i: 行 (Target/Classified) 索引
        for j in range(num_classes):  # j: 列 (Source/Reference) 索引
            value = matrix[i, j]
            if value > 0:
                source = j
                target = i + num_classes

                source_indices.append(source)
                target_indices.append(target)
                flow_values.append(value)

    # --- 3. 绘制桑基图 ---
    fig = go.Figure(data=[go.Sankey(
        # 节点设置
        node=dict(
            pad=15,
            thickness=20,
            line=dict(color="black", width=0.5),
            label=node_labels,
            # 添加悬停信息模板
            hovertemplate='Node: %{label}<br>Total Flow: %{value}<extra></extra>',
        ),
        # 边/流设置
        link=dict(
            source=source_indices,
            target=target_indices,
            value=flow_values,
            hovertemplate='From: %{source.label}<br>To: %{target.label}<br>Flow: %{value} Samples<extra></extra>',
        ))])

    # --- 4. 布局和定制 ---
    fig.update_layout(
        title_text=title,
        font_size=12,
        height=800,
        width=1200
    )

    fig.show()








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



time_scenario= ["2024_History",'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast']
name_scenario=['CTL','EP','SD','ED']
index=3
time_scenario_before='2024_History'
time_scenario_after=time_scenario[index]     #C24LCZ60_ecology,C24LCZ60_fast,C24LCZ60_nature,2024_History
before_class=Wuhan_Points.points_LCZ_landuse(time_scenario_before, 0, 40)
after_class=Wuhan_Points.points_LCZ_landuse(time_scenario_after, 0, 40)

dict_after = LCZ_Nature(before_class)
dict_before = LCZ_Nature(after_class)
# print(dict_after)

for key, value in dict_after.items():
    print(f"Key: {key}, Length: {len(value)}")
print(dict_after)
output_path = fr'E:\study_idea\小论文\pic\tran_{time_scenario_after}'
# Ecological Protection ,Rapid Development, Natural Development,2024
title=f'Land Transfer:Rapid Development'
matrix=Caculate_LCZ_tran.compute_lcz_transition_matrix(dict_before,dict_after)
print(matrix)
with open(f'transition_matrix_{time_scenario_after}.pkl', 'wb') as f:
    pickle.dump(matrix, f)
# 假设您的 LCZ/Reference 类别标签为 1 到 9
labels = ['2','3','4','5','6','8','9','10','natural']

# Chord.chord_LCZ(matrix,title)

