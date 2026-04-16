
from CommanFunction import Average
from CommanFunction import Vision
'''
目的：可视化两个情景的 感热潜热   差值
    1.先计算单个情景的 白天/夜晚 的平均值
    2.两个情景相减
'''
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_fast','C60LCZ60_nature',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']

file_scenario_0=time_scenario[0]
file_scenario_1=time_scenario[3]

# title=f'{day_or_night} Difference T2 Under Urban Development:'
# Ecological Protection ,Rapid Development, Natural Development
# response to global warming and urbanization
# Roof Strategies
var=['HFX','LH']
choose=var[1]
day_or_night='Diurnal'#Nocturnal,Diurnal

output_path = fr'E:\study_idea\小论文\pic\{day_or_night}_{file_scenario_0}_{file_scenario_1}_{choose}'
title=f'{day_or_night} Δ{choose} Response to {file_scenario_1}'
var_caculate=f'Δ{choose}'
unit_var='W/m2'

t2_avg_array_0 = Average.avg_choose_var(file_scenario_0,day_or_night,choose)
t2_avg_array_1 = Average.avg_choose_var(file_scenario_1,day_or_night,choose)

difference_arr= t2_avg_array_1-t2_avg_array_0
print(difference_arr)

Vision.vision_Grid(file_scenario_0,difference_arr,title,var_caculate,unit_var,output_path)