import netCDF4 as nc
import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
from matplotlib.colors import ListedColormap


def Set_Color():
    colors_hex = [
        "#5a285b", "#533293", "#0562af", "#008fd2",
        "#00a6e6", "#00b8ee", "#00bef1", "#00beef",
        "#00b8bf", "#31b44e", "#8ac756", "#c8dc5c",
        "#fdec5e","#f9da60","#f2aa61","#ef7e5f",
        "#ea425d","#ee7eb2","#eeafcf","#f9d8e8"
    ]

# 打开两个.nc文件
file1 = nc.Dataset('E:\WRF\WRFOUT\\2035_RCP85\wrfout_d03_2035-08-08_08_00_00')
file2 = nc.Dataset('E:\WRF\WRFOUT\\2024_history\wrfout_d03_2024-08-03_08_00_00')

# 获取T2变量数据
fur_data = file1.variables['T2'][:]
his_story = file2.variables['T2'][:]

# 计算差异
diff_t2 = fur_data - his_story

# 选择一个时间步长进行可视化（例如第一个）
time_step = 0
diff_t2_slice = diff_t2[time_step]

# 创建自定义颜色映射
colors = ['blue', 'red']
cmap = ListedColormap(colors)

# 可视化
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(1, 1, 1, projection=ccrs.PlateCarree())

# 绘制差异图
# 使用自定义边界和颜色映射
bounds = [-1e3, 0, 1e3] # 这里设置-1e3到0为负区间，0到1e3为正区间
norm = plt.Normalize(bounds[0], bounds[-1])
c = ax.contourf(file1.variables['XLONG'][time_step], file1.variables['XLAT'][time_step], diff_t2_slice,
                levels=bounds, cmap=cmap, norm=norm, extend='both', transform=ccrs.PlateCarree())
plt.colorbar(c, ax=ax, ticks=bounds[1:-1]) # 调整颜色条刻度

# 添加地理信息
ax.coastlines()

# 显示图像
plt.show()

# 关闭文件
file1.close()
file2.close()