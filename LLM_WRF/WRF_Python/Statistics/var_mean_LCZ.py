
'''
目的：
    1.先计算单个情景的 白天/夜晚 的平均值
    2.两个情景相减
    3.一些值小于0的位置是什么类别LCZ
'''
from CommanFunction import Average, Wuhan_Points
from CommanFunction import Vision

# time_scenario= "2024_History",'C60LCZ24',
# 'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast'
#  C60LCZ60_ecology,C60LCZ60_fast,C60LCZ60_nature
# C60LCZ60fast_CR,C60LCZ60fast_GR,C60LCZ60fast_PV
file_scenario_0='2024_History'
# file_scenario_1='C60LCZ60_ecology'

day_or_night='Nocturnal'#Nocturnal,Diurnal
var_caculate='ΔT2'
unit_var='℃'
# output_path = fr'E:\study_idea\小论文\pic\{day_or_night}_{file_scenario_0}_{file_scenario_1}'
# title=f'{day_or_night} Difference T2 Under Urban Development:'
# Ecological Protection ,Rapid Development, Natural Development
# response to global warming and urbanization
# Roof Strategies
title=f'{day_or_night} ΔT2 Response to Roof Strategies'

t2_avg_array_0 = Average.avg_nc(file_scenario_0,day_or_night)
# t2_avg_array_1 = Average.avg_nc(file_scenario_1,day_or_night)

# difference_arr= t2_avg_array_1-t2_avg_array_0


value_to_coords = Wuhan_Points.points_LCZ_landuse(file_scenario_0, 31, 40)
# value_to_coords 是一个字典，键是数字类型（如整数或浮点数）
value_to_coords = {int(k - 30): v for k, v in value_to_coords.items()}

value_to_coords = dict(sorted(value_to_coords.items()))

# 筛选出武汉市内的数据，且按LCZ类别分类
result = {}
for key, coords in value_to_coords.items():
    temperatures = [t2_avg_array_0[row, col] for coord in coords for row, col in [coord]]
    result[key] = temperatures
print(result)

# 新字典：只保留小于 0 的值
filtered_result = {
    # 列表推导式
    key: [val for val in values if val < 28]
    for key, values in result.items()
}

print(filtered_result)

# Vision.vision_one_color(file_scenario_0,difference_arr,title,var_caculate,unit_var)
# Vision.vision_Grid(file_scenario_0,difference_arr,title,var_caculate,unit_var,output_path)