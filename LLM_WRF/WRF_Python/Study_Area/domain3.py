#1. 先使用WRFOUT的边界
# 2.LCZ tif
# 3.根据shp绘制城市边界
import numpy as np
import rasterio
from rasterio.transform import rowcol
from pyproj import Transformer
import geopandas as gpd
import matplotlib.pyplot as plt
from rasterio.plot import show
from rasterio.warp import calculate_default_transform, reproject, Resampling



shp_file = r'E:\卫星数据\SHP\City\city.shp'
gdf = gpd.read_file(shp_file)
gdf_filtered = gdf[gdf['ct_name'] == '武汉市']


tif_file = r'E:\study_idea\小论文\LCZ\wuhandomain.tif'
with rasterio.open(tif_file) as src_dataset:

    dst_crs = "EPSG:4326"

    # 步骤2：计算目标坐标系下的变换参数和新尺寸
    transform, width, height = calculate_default_transform(
        src_dataset.crs, dst_crs,
        src_dataset.width, src_dataset.height,
        *src_dataset.bounds
    )

    # 步骤3：创建重投影后的数据数组
    dst_data = np.empty((height, width), dtype=src_dataset.dtypes[0])

    # 步骤4：执行重投影
    reproject(
        source=rasterio.band(src_dataset, 1),
        destination=dst_data,
        src_transform=src_dataset.transform,
        src_crs=src_dataset.crs,
        dst_transform=transform,
        dst_crs=dst_crs,
        resampling=Resampling.nearest
    )

    # 步骤5：更新元数据
    dst_meta = src_dataset.meta.copy()
    dst_meta.update({
        "crs": dst_crs,
        "transform": transform,
        "width": width,
        "height": height
    })

# 步骤6：绘制转换后的栅格数据
fig, ax = plt.subplots(figsize=(10, 10))
show(dst_data, ax=ax, transform=transform, cmap='viridis')  # 关键修改点

# 步骤7：叠加武汉市轮廓（已转换为EPSG:4326）
gdf_filtered.plot(ax=ax, color='red', alpha=0.5)

# 设置标题和坐标轴
ax.set_title('武汉市轮廓叠加（EPSG:4326坐标系）')
ax.set_xlabel('经度')
ax.set_ylabel('纬度')
plt.show()
