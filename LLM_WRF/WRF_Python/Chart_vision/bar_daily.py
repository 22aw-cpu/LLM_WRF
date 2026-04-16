from WRF_Python.CommanFunction import hours_temp_circle
from WRF_Python.CommanFunction import bar_chart

'''
绘制每个LCZ平均的温度的柱状图,每天的，不是分夜间日间
'''
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_fast','C60LCZ60_nature',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']
scenario_files=time_scenario[6]

temp_lczs,_,_=hours_temp_circle.LCZ_Hours(scenario_files,'T2')
print(temp_lczs)
for key,tem in temp_lczs.items():
    avg=sum(temp_lczs[key])/len(temp_lczs[key])
    temp_lczs[key]=round(avg,2)
print(temp_lczs)
output_path = fr'E:\study_idea\小论文\pic\{scenario_files}_daily_avg'

title_line=f'{scenario_files}'
ylabel='T2  (℃)'
bar_chart.draw_bar_chart(temp_lczs,title_line,ylabel,output_path)
