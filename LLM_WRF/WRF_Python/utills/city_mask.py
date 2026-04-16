
import numpy as np
import cartopy.crs as ccrs
import geopandas as gpd
from shapely.geometry import Point


def city_mask_boundary(ax,lat,lon,array_var):
    '''

    :param ax: 图幅
    :param lat:
    :param lon:
    :param array_var: 需要掩码的数组，
    :return:
    '''
    shapefile_path = 'E:\卫星数据\SHP\City\city.shp'
    gdf = gpd.read_file(shapefile_path)
    gdf_filtered = gdf[gdf['ct_name'] == '武汉市']
    gdf_filtered.boundary.plot(ax=ax, edgecolor='black', linewidth=1.5, linestyle='-.', transform=ccrs.PlateCarree())


    # 创建掩膜：判断每个格点是否在武汉市内
    # ：使用 vectorized 操作（更快）
    # 注意：如果 array_var 形状是 (ny, nx)，lon/lat 也应是 (ny, nx)
    #geoseries的作用：创建一个包含多个点的GeoSeries对象，其中每个点都对应一个坐标，ravel()将数组变为一维
    points = gpd.GeoSeries([Point(x, y) for x, y in zip(lon.ravel(), lat.ravel())], crs="EPSG:4326")
    # 创建一个GeoDataFrame对象,geodataframe对象，geodataframe对象是一个包含多个点的数据结构，每个点都对应一个坐标
    points_gdf = gpd.GeoDataFrame(geometry=points)
    # 空间连接：判断每个点是否在武汉市多边形内
    points_in_wuhan = gpd.sjoin(points_gdf, gdf_filtered, how='left', predicate='within')
    mask = ~points_in_wuhan['index_right'].isna().values.reshape(lat.shape)
    # 应用掩膜：武汉市外设为 np.nan（或 0）
    array_var_masked = np.where(mask, array_var, 0)  # 或者用 0：np.where(mask, array_var, 0)

    return array_var_masked


