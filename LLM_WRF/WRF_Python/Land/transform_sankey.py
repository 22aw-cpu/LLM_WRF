# import pickle
# import numpy as np
# import plotly.graph_objects as go
# import plotly.express as px
#
#
# def plot_transition_sankey(matrix, class_labels=None, colors=None,
#                                        title='Transition/Confusion Matrix Sankey Diagram'):
#     """
#     使用 Plotly 绘制转移矩阵（混淆矩阵）的桑基图，固定节点从上到下的顺序。
#
#     [代码结构与您提供的代码相同，但在 node 字典中添加了 y 坐标来固定顺序]
#     """
#     matrix = np.array(matrix)
#     num_classes = matrix.shape[0]
#
#     # --- 1. 设置标签和颜色 ---
#     if class_labels is None:
#         class_labels = [f'Class {i + 1}' for i in range(num_classes)]
#     if len(class_labels) != num_classes:
#         raise ValueError("The number of class_labels must match the matrix dimensions.")
#
#     # 确定颜色序列
#     if colors is None:
#         color_palette = px.colors.qualitative.D3
#         colors = [color_palette[i % len(color_palette)] for i in range(num_classes)]
#
#     # 构造颜色列表 (Source 和 Target 颜色一致)
#     all_node_colors = colors + colors
#
#     # --- 2. 构造 Plotly 所需的 Source, Target, Value 和 Link Colors 列表 ---
#     source_indices = []
#     target_indices = []
#     flow_values = []
#     link_colors = []
#
#     # 为了保持极简风格，标签依然设为空
#     node_labels = [''] * (2 * num_classes)
#
#     for i in range(num_classes):  # i: 行 (Target/Classified) 索引
#         for j in range(num_classes):  # j: 列 (Source/Reference) 索引
#             value = matrix[i, j]
#             if value > 0:
#                 source = j
#                 target = i + num_classes
#
#                 source_indices.append(source)
#                 target_indices.append(target)
#                 flow_values.append(value)
#
#                 # Link 颜色与来源节点颜色保持一致 (使用您提供的RGBA格式)
#                 # 假设 colors 列表是十六进制格式 e.g., '#RRGGBB'
#                 hex_color = all_node_colors[source]
#                 r = int(hex_color[1:3], 16)
#                 g = int(hex_color[3:5], 16)
#                 b = int(hex_color[5:7], 16)
#                 rgba_color = f"rgba({r}, {g}, {b}, 0.5)"
#                 link_colors.append(rgba_color)
#
#     # --- 关键修改：固定节点顺序 ---
#     # 节点数量：2 * num_classes
#     # 生成一个从 0.0 到 1.0 均匀分布的 y 坐标序列
#     # 确保每个 Source 和 Target 节点都有一个固定的垂直位置
#     # 序列：[0, 1/N, 2/N, ..., (N-1)/N] 对应 Source 节点
#     # 序列：[0, 1/N, 2/N, ..., (N-1)/N] 对应 Target 节点
#     y_coords = np.linspace(0.0, 1.0, num_classes, endpoint=True)
#
#     # 将 Source 节点的 y 坐标和 Target 节点的 y 坐标合并
#     all_node_y = np.concatenate([y_coords, y_coords])
#
#     # --- 3. 绘制桑基图 ---
#     fig = go.Figure(data=[go.Sankey(
#         # 节点设置
#         node=dict(
#             pad=15,
#             thickness=100,
#             line=dict(color="black", width=0.5),
#             label=node_labels,
#             color=all_node_colors,
#             y=all_node_y,  # <--- FIXED ORDER: 使用预定的 y 坐标序列
#             hovertemplate=' ',
#         ),
#         # 边/流设置
#         link=dict(
#             source=source_indices,
#             target=target_indices,
#             value=flow_values,
#             color=link_colors,
#             hovertemplate=' ',
#         ))])
#
#     # --- 4. 布局和定制 ---
#     fig.update_layout(
#         title_text=title,
#         font_size=12,
#         height=800,
#         width=500
#     )
#
#     fig.show()
#
# time_scenario= ["2024_History",'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast']
# name_scenario=['CTL','EP','SD','ED']
# index=2
# time_scenario_before='2024_History'
# time_scenario_after=time_scenario[index]     #C24LCZ60_ecology,C24LCZ60_fast,C24LCZ60_nature,2024_History
#
# with open(f'transition_matrix_{time_scenario_after}.pkl', 'rb') as f:
#    matrix = pickle.load(f)
#    print( matrix)
# # 假设您的 LCZ/Reference 类别标签为 1 到 9
# labels = ['2','3','4','5','6','8','9','10','natural']
# nature_LCZ = [
#     '#cd0000',  # 32  LCZ2
#     '#fb0000',  # 33 LCZ3
#      '#be4b00',  # 34 LCZ4
#     '#f76700',  # 35 LCZ5
#      '#ff9b56',  # 36 LCZ6
#      '#bdbdbd',  # 38 LCZ8
#     '#fecdac',  # 39 LCZ9
#     '#565253',  # 40 LCZ10
#     '#badd75',  # 10 草原
#
# ]
#
# plot_transition_sankey(
#     matrix=matrix,
#     class_labels=labels,
#     colors=nature_LCZ,
#     title='LCZ Classification Transfer from Reference to Classified Categories'
# )
#
#
#
