# 先将WRF每个栅格确定LCZ的分类，导入到excel中

import xarray as xr
from netCDF4 import Dataset
import numpy as np
import rasterio
from rasterio.transform import rowcol
from pyproj import Transformer


def get_lcz_category(dataset, longitude, latitude):
    """
    根据经纬度查询 LCZ 类别。

    参数:
        dataset (rasterio.DatasetReader): 打开的栅格数据集。
        longitude (float): 经度。
        latitude (float): 纬度。

    返回:
        int/float: 对应位置的 LCZ 类别值。
    """
    # 获取栅格的地理变换信息和 CRS
    transform = dataset.transform
    crs = dataset.crs

    # 创建坐标转换器
    transformer_to_utm = Transformer.from_crs("EPSG:4326", crs, always_xy=True)

    print(longitude)
    print(latitude)

    # 将输入的经纬度（WGS84）转换为栅格数据的 CRS（UTM）
    x, y = transformer_to_utm.transform(longitude, latitude)
    print(x)
    print(y)

    # 将 UTM 坐标转换为像素行列号
    row, col = rowcol(transform, x, y)

    # 检查行列号是否在有效范围内
    if 0 <= row < dataset.height and 0 <= col < dataset.width:
        # 读取对应像素的值
        lcz_value = dataset.read(1)[row, col]
        return lcz_value
    else:
        raise ValueError("经纬度超出栅格范围！")

filename = r'E:\WRF\WRFOUT\2024_history\wrfout_d03_2024-07-28_00_00_00'
dataset = Dataset(filename)

# 获取经度和纬度变量
lons = dataset.variables['XLONG'][0]  # 假设我们只关注第一个时间步长
lats = dataset.variables['XLAT'][0]

# 获取行数和列数
num_rows, num_cols = lons.shape
print(num_rows)
print(num_cols)
i=0
# 主程序逻辑
tif_file = r'E:\study_idea\小论文\LCZ\wuhandomain.tif'
with rasterio.open(tif_file) as dataset:
    for row in range(num_rows):

        for col in range(num_cols):
            category = get_lcz_category(dataset, lons[row, col], lats[row, col])
            print(category)

            # print(f"Row: {row}, Col: {col}, Lon: {lons[row, col]}, Lat: {lats[row, col]}")
            # 查到每个经纬度的LCZ
            i = i + 1


print(i)
# 关闭数据集
dataset.close()