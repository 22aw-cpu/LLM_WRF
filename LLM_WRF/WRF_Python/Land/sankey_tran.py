import pickle
import plotly.graph_objects as go
import numpy as np

def percent_area(matrix):
    percent_before = matrix.sum(axis=0) / matrix.sum() * 100
    percent_after = matrix.sum(axis=1) / matrix.sum() * 100
    # Convert to list and round each element individually
    percent_before_rounded = [round(x, 2) for x in percent_before]
    percent_after_rounded = [round(x, 2) for x in percent_after]
    return percent_before_rounded, percent_after_rounded

# 配置参数（你只需要改这里！）
time_scenario = ["2024_History", 'C24LCZ60_ecology', 'C24LCZ60_nature', 'C24LCZ60_fast']
name_scenario = ['CTL', 'EP', 'SD', 'ED']
index = 1  # 选你想要的场景：0=历史,1=生态,2=自然,3=快速
time_scenario_before = "2024_History"
time_scenario_after = time_scenario[index]

# 加载转换矩阵（自动处理格式）
with open(f'transition_matrix_{time_scenario_after}.pkl', 'rb') as f:
    matrix = np.array(pickle.load(f))  # 确保是numpy数组
    print( matrix)

# 类别标签和颜色（和你的一样，保持一致性）
labels = ['LCZ2','LCZ3','LCZ4','LCZ5','LCZ6','LCZ8','LCZ9','LCZ10','Natural']
nature_LCZ = [
    '#cd0000', '#fb0000', '#be4b00', '#f76700', '#ff9b56',
    '#bdbdbd', '#fecdac', '#565253', '#badd75'
]
percent_before, percent_after = percent_area(matrix)

# === 关键修复点：固定节点顺序 + 修正转换逻辑 ===
num_classes = len(labels)

# 1️⃣ 构建带时间标签的节点（左=历史，右=当前）
# 构建标签
left_labels = [f"{l} ({p}%)" for l, p in zip(labels, percent_before)]
right_labels = [f"{l} ({p}%)" for l, p in zip(labels, percent_after)]
node_labels = left_labels + right_labels

# 2️⃣ 固定节点垂直顺序（y坐标从上到下均匀分布）
y_coords = np.linspace(0.0, 1.0, num_classes, endpoint=True)
all_node_y = np.concatenate([y_coords, y_coords])  # 左右节点对齐

# 3️⃣ 正确构建转换关系（重点！source=j, target=i+num_classes）
sources, targets, values = [], [], []
for i in range(num_classes):  # i: 目标类别（右边）
    for j in range(num_classes):  # j: 源类别（左边）
        if matrix[i, j] > 0:  # 从j->i的转换
            sources.append(j)        # 源节点在左边（索引0~8）
            targets.append(i + num_classes)  # 目标节点在右边（索引9~17）
            values.append(matrix[i, j])

# 4️⃣ 为边设置半透明颜色（用源节点颜色）
link_colors = [
    f"rgba({int(nature_LCZ[j][1:3],16)}, {int(nature_LCZ[j][3:5],16)}, {int(nature_LCZ[j][5:7],16)}, 0.5)"
    for j in sources
]

# === 绘制桑基图 ===
fig = go.Figure(go.Sankey(
    node=dict(
        pad=15,
        thickness=100,
        line=dict(color="white", width=0.5),  # 白色边框更清晰
        label=node_labels,
        color=nature_LCZ * 2,  # 左右颜色一致
        y=all_node_y,  # 关键！固定节点顺序
        hovertemplate='%{label}<extra></extra>'
    ),
    link=dict(
        source=sources,
        target=targets,
        value=values,
        color=link_colors,
        hovertemplate='%{value} transitions<extra></extra>'
    )
))

# 布局优化（加了标题居中和更友好的字体）
fig.update_layout(
    title_text=f"LCZ分类转移：{time_scenario_before} → {time_scenario_after}",
    title_font_size=16,
    font_size=16,
    height=950,
    width=600,
    title_x=0.5,
    margin=dict(l=50, r=50, t=80, b=50)
)

fig.show()