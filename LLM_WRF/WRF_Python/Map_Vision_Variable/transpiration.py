'''
目的：可视化太阳能光伏板情景的产生电的平均值
'''
from CommanFunction import Average
from CommanFunction import Vision

# time_scenario= "2024_History",'C60LCZ24','C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',C60LCZ60fast_PV
file_scenario='C60LCZ60fast_GR'
day_or_night='Diurnal'#Nocturnal,Diurnal
var_caculate='VEGFRA'
unit_var='W*m-2'
output_path = fr'E:\study_idea\小论文\pic\{day_or_night}_avg{var_caculate}_{file_scenario}'
title=f'{day_or_night} Average transpiration {file_scenario}'
tr_avg_array=Average.avg_choose_var(file_scenario,day_or_night,var_caculate)

Vision.vision_Grid_avg(file_scenario,tr_avg_array,title,var_caculate,unit_var,output_path)

