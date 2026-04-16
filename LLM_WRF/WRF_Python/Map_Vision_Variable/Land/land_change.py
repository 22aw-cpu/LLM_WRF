import numpy as np

from CommanFunction import Average
from CommanFunction import Vision
from netCDF4 import Dataset
'''

统计发生变化的区域
不发生变化的是0，
城市-自然
是+，1.自然变成了城市，var_caculate_0的值<31，var_caculate_1>30,差值赋值为1 ;2.或者一个类型城市变成了一个城市类别,即var_caculate_0的值>30，var_caculate_1>30差值赋值为2
是-，1.城市变成了自然，var_caculate_0的值>30，var_caculate_1<31,差值赋值为-1;或者一个类型城市变成了一个城市类别,即var_caculate_0的值>30，var_caculate_1>30差值赋值为2

'''
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_fast','C60LCZ60_nature',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']

file_scenario_0=time_scenario[0]
file_scenario_1=time_scenario[4]

filepath_0 =fr"E:\WRF\WRFOUT\{file_scenario_0}\wrfout_d03_2024-07-26_00_00_00"
filepath_1 =fr"E:\WRF\WRFOUT\{file_scenario_1}\wrfout_d03_2024-07-26_00_00_00"
choose_var='LU_INDEX'
ncfile_0 = Dataset(filepath_0, 'r')
ncfile_1 = Dataset(filepath_1, 'r')
land_0 = ncfile_0.variables[choose_var][:]
land_1 = ncfile_1.variables[choose_var][:]


var_caculate_0 = land_0[0, :, :]
var_caculate_1 = land_1[0, :, :]
# 初始化结果数组
difference_arr = np.zeros_like(var_caculate_0, dtype=int)

# 计算差值
diff = var_caculate_1 - var_caculate_0

# --------------------------
# 情况1: 无变化 (差值 == 0)
# --------------------------
mask_zero = (diff == 0)
difference_arr[mask_zero] = 0

# --------------------------
# 情况2: 正向变化 (差值 > 0)
# --------------------------

# 自然 -> 城市
mask_nature_to_urban = (diff > 0) & (var_caculate_0 <= 30) & (var_caculate_1 > 30)
difference_arr[mask_nature_to_urban] = 1

# 城市 -> 城市
mask_city_to_city_pos = (diff > 0) & (var_caculate_0 > 30) & (var_caculate_1 > 30)
difference_arr[mask_city_to_city_pos] = 2

# --------------------------
# 情况3: 负向变化 (差值 < 0)
# --------------------------

# 城市 -> 自然
mask_urban_to_nature = (diff < 0) & (var_caculate_0 > 30) & (var_caculate_1 <= 30)
difference_arr[mask_urban_to_nature] = -1

# 城市 -> 城市
mask_city_to_city_neg = (diff < 0) & (var_caculate_0 > 30) & (var_caculate_1 > 30)
difference_arr[mask_city_to_city_neg] = 2

# 打印结果
print(difference_arr)
print(np.unique(difference_arr))

output_path = fr'E:\study_idea\小论文\pic\{file_scenario_0}_{file_scenario_1}_{choose_var}'
title=f' Δ{choose_var} Response to {file_scenario_1}'
var_caculate=f'Δ{choose_var}'
unit_var='    '
Vision.vision_special_color_val(file_scenario_0,difference_arr,title,choose_var,unit_var,output_path)