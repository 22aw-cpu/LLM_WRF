'''
目的：可视化两个情景的差值
    1.先计算单个情景的 白天/夜晚 的平均值
    2.两个情景相减
'''
from CommanFunction import Average
from CommanFunction import Vision

# time_scenario= "2024_History",'C60LCZ24',
# 'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast'
#  C60LCZ60_ecology,C60LCZ60_fast,C60LCZ60_nature
# C60LCZ60fast_CR,C60LCZ60fast_GR,C60LCZ60fast_PV
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_fast','C60LCZ60_nature',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']
file_scenario_0=time_scenario[6]
file_scenario_1=time_scenario[10]


var_caculate='ΔT2'
unit_var='℃'
title=f'hourly {var_caculate} Response to {file_scenario_1}'
output_path = fr'E:\study_idea\小论文\pic\hourly{var_caculate}_{file_scenario_1}'
# title=f'{day_or_night} Difference T2 Under Urban Development:'
# Ecological Protection ,Rapid Development, Natural Development
# response to global warming and urbanization
# Roof Strategies

t2_avg_array_0 = Average.avg_hour(file_scenario_0)
t2_avg_array_1 = Average.avg_hour(file_scenario_1)

difference_arr= t2_avg_array_1-t2_avg_array_0
print(difference_arr)

# Vision.vision_one_color(file_scenario_0,difference_arr,title,var_caculate,unit_var)
Vision.vision_Grid(file_scenario_0,difference_arr,title,var_caculate,unit_var)