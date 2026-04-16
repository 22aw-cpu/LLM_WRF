import netCDF4 as nc
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial.distance import cdist
from scipy.interpolate import RegularGridInterpolator


def extract_cross_section(filepath, lon_start, lat_start, lon_end, lat_end, var_name='U', level_range=None):
    """
    从 WRF NetCDF 文件中提取沿两点连线的垂直剖面数据
    """
    ds = nc.Dataset(filepath)

    # 获取经纬度（转为 numpy array！）
    lons = np.array(ds.variables['XLONG'][0, :, :])  # [ny, nx]
    lats = np.array(ds.variables['XLAT'][0, :, :])

    # 读取风场和高度
    u = np.array(ds.variables['U'][0, :, :, :])      # [level, ny, nx_stag]
    v = np.array(ds.variables['V'][0, :, :, :])      # [level, ny_stag, nx]
    w = np.array(ds.variables['W'][0, :, :, :])      # [level_stag, ny, nx]

    # 计算高度 Z（从 PH/PHB）
    ph = np.array(ds.variables['PH'][0, :, :, :])    # [nz+1, ny, nx]
    phb = np.array(ds.variables['PHB'][0, :, :, :])
    z_full = (ph + phb) / 9.81
    z = 0.5 * (z_full[:-1, :, :] + z_full[1:, :, :])  # [nz, ny, nx]

    ds.close()

    # 找起点/终点最近的网格点（使用 numpy 数组！）
    points = np.column_stack([lons.flat, lats.flat])  # shape: (ny*nx, 2)
    start_idx = np.argmin(cdist([[lon_start, lat_start]], points))
    end_idx = np.argmin(cdist([[lon_end, lat_end]], points))

    # 转为二维索引
    ny, nx = lons.shape
    y_start, x_start = np.unravel_index(start_idx, (ny, nx))
    y_end, x_end = np.unravel_index(end_idx, (ny, nx))

    # 生成剖面线上的点
    n_points = 100
    x_line = np.linspace(x_start, x_end, n_points)
    y_line = np.linspace(y_start, y_end, n_points)

    # 插值函数（注意：U/V/W 网格交错，这里简化处理——仅用于演示）
    def interp_var(var_3d, x_line, y_line):
        nz, ny, nx = var_3d.shape
        profile = np.zeros((nz, len(x_line)))
        y_grid = np.arange(ny)
        x_grid = np.arange(nx)
        for k in range(nz):
            interp = RegularGridInterpolator(
                (y_grid, x_grid), var_3d[k, :, :],
                bounds_error=False, fill_value=np.nan
            )
            profile[k, :] = interp(np.column_stack([y_line, x_line]))
        return profile

    # ⚠️ 注意：U/V 是 staggered 的！这里我们强行用 mass 点近似（有误差）
    # 更准确做法：先反交错（destagger），但为简化，假设你接受近似
    u_interp = interp_var(u[:, :, :-1], x_line, y_line)  # 去掉最后一列以匹配 nx
    v_interp = interp_var(v[:, :-1, :], x_line, y_line)  # 去掉最后一行
    w_interp = interp_var(w[:-1, :, :], x_line, y_line)  # 去掉顶层
    z_interp = interp_var(z, x_line, y_line)

    wind_speed = np.sqrt(u_interp**2 + v_interp**2)
    height_km = z_interp / 1000.0

    return {
        'x': x_line,
        'y': y_line,
        'height_km': height_km,
        'u': u_interp,
        'v': v_interp,
        'w': w_interp,
        'wind_speed': wind_speed
    }


def plot_vertical_cross_section(data, title="Vertical Cross Section", save_path=None):
    fig, ax = plt.subplots(figsize=(10, 6))

    # 风速填色
    im = ax.contourf(data['x'], data['height_km'], data['wind_speed'],
                     levels=np.arange(0, 30, 2), cmap='plasma', alpha=0.7)

    # 风矢量（u 水平，w 垂直）
    skip_x = 5
    skip_z = 2
    ax.quiver(
        data['x'][::skip_x],
        data['height_km'][::skip_z, ::skip_x],
        data['u'][::skip_z, ::skip_x],
        data['w'][::skip_z, ::skip_x],
        color='white', scale=200, width=0.002
    )

    ax.set_xlabel('Grid Index Along Section')
    ax.set_ylabel('Height (km)')
    ax.set_title(title)
    ax.set_ylim(0, 15)  # 限制高度范围

    plt.colorbar(im, label='Wind Speed (m/s)')
    if save_path:
        plt.savefig(save_path, dpi=200, bbox_inches='tight')
    plt.show()


# 调用
data = extract_cross_section(
    filepath=r"E:\WRF\WRFOUT\2024_History\wrfout_d03_2024-08-01_08_00_00",
    lon_start=114.0, lat_start=30.0,
    lon_end=115.0, lat_end=30.0,
    var_name='U'
)

plot_vertical_cross_section(data, title="WRF Vertical Wind Field")