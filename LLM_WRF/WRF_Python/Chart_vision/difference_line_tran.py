from CommanFunction import hours_temp_circle
from CommanFunction import Chart
from CommanFunction import cac_difference
'''
绘制每个LCZ 24小时的折线图
'''
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_fast','C60LCZ60_nature',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']
scenario_files=time_scenario[6]
print(scenario_files)
temp_lcz_0=hours_temp_circle.LCZ_Hours_choose(scenario_files,'TR')

scenario_files=time_scenario[9]
print(scenario_files)
temp_lcz_1=hours_temp_circle.LCZ_Hours_choose(scenario_files,'TR')

gw_24=cac_difference.subtract_dicts(temp_lcz_1,temp_lcz_0)
y_lab='ΔT2  (℃)'
tit=f'Hourly Δ transpiration by LCZ Type {scenario_files}'
output_path = fr'E:\study_idea\小论文\pic\{scenario_files}ΔTR'

Chart.plot_lcz_hourly_line(gw_24,tit,y_lab,output_path)