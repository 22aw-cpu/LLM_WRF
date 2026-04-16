from WRF_Python.Caculate import caculate_WBGT

def extract_var_domain3(ncfile,choose_var):
    """
    根据给定的坐标字典和T2温度数组，提取对应坐标的温度值。

    参数:
    - value_to_coords: dict, 键为特定值，值为包含(row, col)元组的列表。
    - T2: 2D numpy array, 包含不同位置的温度值。

    返回:
    - 一个新的字典，键为原始值，值为对应的T2温度组成的列表。
    """
    if choose_var=='WBGT':
        var_caculate = caculate_WBGT.WBGT(ncfile)
    elif choose_var=='wind_speed':
        var_caculate = caculate_WBGT.wind_speed(ncfile)
    elif choose_var=='solar_rad':
        solar_rad = ncfile.variables['SWDOWN'][:]
        var_caculate= solar_rad[0, :, :]
    elif choose_var == 'T2':
        T_Air = ncfile.variables['T2'][:]
        var_caculate = T_Air[0, :, :]-273.15
    elif choose_var == 'EP_PV_URB3D':
        T_Air = ncfile.variables['EP_PV_URB3D'][:]
        var_caculate = T_Air[0, :, :]
    elif choose_var == 'TR':
        T_Air = ncfile.variables['TR'][:]
        var_caculate = T_Air[0, :, :]
    elif choose_var == 'RH':
        _, var_caculate = caculate_WBGT.wet_globe(ncfile)
    else:
        T_Air = ncfile.variables[choose_var][:]
        var_caculate = T_Air[0, :, :]

    return var_caculate


# 提取温度，剔除不在武汉市类的，且按照LCZ类别存入字典
def extract_T2_byLCZs(ncfile,value_to_coords,choose_var):
    """
    根据给定的坐标字典和T2温度数组，提取对应坐标的温度值。

    参数:
    - value_to_coords: dict, 键为特定值，值为包含(row, col)元组的列表。
    - T2: 2D numpy array, 包含不同位置的温度值。

    返回:
    - 一个新的字典，键为原始值，值为对应的T2温度组成的列表。
    """
    if choose_var=='WBGT':
        var_caculate = caculate_WBGT.WBGT(ncfile)
    elif choose_var=='wind_speed':
        var_caculate = caculate_WBGT.wind_speed(ncfile)
    elif choose_var=='solar_rad':
        solar_rad = ncfile.variables['SWDOWN'][:]
        var_caculate= solar_rad[0, :, :]
    elif choose_var == 'T2':
        T_Air = ncfile.variables['T2'][:]
        var_caculate = T_Air[0, :, :]-273.15
    elif choose_var == 'RH':
        _, var_caculate = caculate_WBGT.wet_globe(ncfile)
    else:
        T_Air = ncfile.variables[choose_var][:]
        var_caculate = T_Air[0, :, :]

    result = {}

# 筛选出武汉市内的数据，且按LCZ类别分类
    for key, coords in value_to_coords.items():
        temperatures = [var_caculate[row, col] for coord in coords for row, col in [coord]]
        result[key] = temperatures
    return result