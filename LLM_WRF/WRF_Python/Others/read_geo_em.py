import netCDF4 as nc
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap, BoundaryNorm
from Color import LCZ_Color

file_path = fr'E:\WRF\LCZ\change\geo_em.d03.nc'  # 请替换为你的实际路径，如：r'E:\WRF\geo_em.d01.nc'

# -------------------------------
# 2. 读取 LU_INDEX
# -------------------------------
with nc.Dataset(file_path) as dataset:
    lu_index = dataset.variables['LU_INDEX'][0, :, :]  # 取第一个时间层（静态数据）

    # 可选：获取土地利用类别名称
    if 'long_name' in dataset.variables['LU_INDEX'].ncattrs():
        long_name = dataset.variables['LU_INDEX'].long_name
        categories = long_name.replace(' ', '').split(',')
        print("土地利用类别 (LU_INDEX):")
        for i, cat in enumerate(categories):
            print(f"  {i + 1}: {cat}")
    else:
        print("提示：未找到类别名称，可参考 USGS 或 MODIS 分类表。")

# -------------------------------
# 3. 显示土地利用图
# -------------------------------
plt.figure(figsize=(10, 8))

# 使用离散色带显示分类数据
# 创建颜色映射和边界
unique_values = list(range(1, 42))
# [1.  2.  4.  5.  6.  7.  8.  9. 10. 11. 12. 14. 16. 17. 32. 33. 34. 35.
# 36. 38. 39. 40.]

colors = LCZ_Color.caterory_41
cmap = ListedColormap(colors)
norm = BoundaryNorm(unique_values + [max(unique_values) + 1], cmap.N)


colors=LCZ_Color.caterory_41
cmap = ListedColormap(colors)  # 假设最多 20 类，可根据实际调整

pcm = plt.imshow(lu_index, cmap=cmap, origin='lower',   norm=norm,)

# 添加颜色条
cbar = plt.colorbar(pcm, ticks=np.unique(lu_index))
cbar.set_label('LU_INDEX', rotation=270, labelpad=20)

# 添加标题和坐标轴标签
plt.title('WRF geo_em.d01.nc - LU_INDEX (土地利用分类)', fontsize=14)
plt.xlabel('X (网格)')
plt.ylabel('Y (网格)')

# 显示
plt.tight_layout()
plt.show()