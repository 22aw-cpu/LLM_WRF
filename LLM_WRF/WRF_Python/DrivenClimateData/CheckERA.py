import xarray as xr
import matplotlib.pyplot as plt
import cartopy.crs as ccrs

# 使用cfgrib引擎打开GRIB文件
ds = xr.open_dataset('E:\WRF\ERA5\SingleLevel24year8m1-8.grib', engine='cfgrib')

# 打印数据集中的所有变量
print("Dataset variables: ", list(ds.variables))

# 检查时间空间分辨率
# 注意：具体的时间和空间分辨率可能需要根据具体的变量来确定
time_resolution = ds['time'].diff(dim='time').values[0]
print(f"Time resolution: {time_resolution}")

lat_resolution = ds['latitude'].diff(dim='latitude').values[0]
lon_resolution = ds['longitude'].diff(dim='longitude').values[0]
print(f"Spatial resolution (Latitude, Longitude): ({lat_resolution}, {lon_resolution})")

# 可视化一个变量（例如温度）
var_name = 't2m'  # 假设我们想要可视化2米气温
plt.figure(figsize=(12, 8))
ax = plt.axes(projection=ccrs.PlateCarree())
ds[var_name].isel(time=0).plot(ax=ax, transform=ccrs.PlateCarree(), cmap='coolwarm')
ax.coastlines()
plt.title(f'{var_name} at time step 0')
plt.show()
