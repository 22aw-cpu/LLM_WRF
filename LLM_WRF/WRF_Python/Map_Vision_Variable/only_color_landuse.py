from CommanFunction import Average
from CommanFunction import overlay_only_color
'''
    绘制图像：
      1.两个图层
      2.一个图层是温度，一个图层是用地
      3.只有指定类型的LCZ有颜色
'''
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_fast','C60LCZ60_nature',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']
file_scenario_0=time_scenario[0]
file_scenario_1=time_scenario[4]

day_or_night='Diurnal'#Nocturnal,Diurnal
var_caculate='ΔT2'
unit_var='℃'
output_path = fr'E:\study_idea\小论文\pic\{day_or_night}_{file_scenario_0}_{file_scenario_1}'
# title=f'{day_or_night} Difference T2 Under Urban Development:'
# Ecological Protection ,Rapid Development, Natural Development
# response to global warming and urbanization
# Roof Strategies
title=f'{day_or_night} ΔT2 Response to global warming and urbanization'
t2_avg_array_0 = Average.avg_nc(file_scenario_0,day_or_night)
t2_avg_array_1 = Average.avg_nc(file_scenario_1,day_or_night)

difference_arr= t2_avg_array_1-t2_avg_array_0
print(difference_arr)

# 控制显示哪个情景下的土地
filepath =fr"E:\WRF\WRFOUT\{file_scenario_1}\wrfout_d03_2024-07-26_00_00_00"
# 第二个参数是LCZ的类别
overlay_only_color.overlay_SpecialColor(filepath,5,difference_arr,title)