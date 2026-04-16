import matplotlib.pyplot as plt
import cartopy.crs as ccrs


def draw_tick_connections(ax, x_ticks, y_ticks, extent, tick_length=0.2, crs=ccrs.PlateCarree()):
    left_lon, right_lon, bottom_lat, top_lat = extent

    # 处理纬度格线（y轴）与图框左右边的连线
    for lat in y_ticks:
        # 左边框连线：从图框左边缘向外延伸
        ax.plot([left_lon - tick_length, left_lon], [lat, lat],
                color='black', linewidth=1, transform=crs)
        # 右边框连线：从图框右边缘向外延伸
        ax.plot([right_lon, right_lon + tick_length], [lat, lat],
                color='black', linewidth=1, transform=crs)

    # 处理经度格线（x轴）与图框上下边的连线
    for lon in x_ticks:
        # 下边框连线：从图框下边缘向外延伸
        ax.plot([lon, lon], [bottom_lat - tick_length, bottom_lat],
                color='black', linewidth=1, transform=crs)
        # 上边框连线：从图框上边缘向外延伸
        ax.plot([lon, lon], [top_lat, top_lat + tick_length],
                color='black', linewidth=1, transform=crs)