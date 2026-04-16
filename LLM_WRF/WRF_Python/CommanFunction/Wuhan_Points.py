import os

import numpy as np
from netCDF4 import Dataset
import geopandas as gpd
from shapely.geometry import Point
import matplotlib.pyplot as plt
from config.config import Config
conf = Config()

# 找到武汉市内所有点，并且按LCZ分类，start_ind,end_ind，是提取类别的范围，start_ind=31,end_ind=40就是只提取LCZ，0-40就是所有类别都要
def points_LCZ_landuse(time_scenario, start_ind, end_ind):
    base_path = conf.wrf_data_path  # 从配置读取
    scenario_path = fr"{base_path}\{time_scenario}"
    files = [f for f in os.listdir(scenario_path) if f.startswith(f"wrfout_d0{conf.domain_index}_")]
    filename = files[0]  # 自动选择第一个
    fullpath= os.path.join(scenario_path, filename)
    ncfile = Dataset(fullpath, 'r')

    var_urban = ncfile.variables['LU_INDEX'][:]
    var_urban = var_urban[0, :, :]

    lat = ncfile.variables['XLAT'][0, :, :]
    lon = ncfile.variables['XLONG'][0, :, :]

    rows, cols = np.where(np.logical_and(var_urban >= start_ind, var_urban <= end_ind))

    if len(rows) == 0:
        print(f"在 {start_ind} 到 {end_ind} 之间的点为空")
        return {}

    value_to_coords = {}
    for row, col in zip(rows, cols):
        value = var_urban[row, col]
        if value not in value_to_coords:
            value_to_coords[value] = []
        value_to_coords[value].append((row, col))

    return value_to_coords

