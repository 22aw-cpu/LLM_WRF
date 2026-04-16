from CommanFunction import div_circle
from CommanFunction import hours_temp_circle
from CommanFunction import bar_chart
from CommanFunction import cac_difference
'''
绘制每个LCZ平均的温度的柱状图
'''
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_fast','C60LCZ60_nature',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']

scenario_0=time_scenario[6]
scenario_1=time_scenario[8]

temp_lczs_0=hours_temp_circle.LCZ_Hours(scenario_0)
temp_lczs_1=hours_temp_circle.LCZ_Hours(scenario_1)

print(temp_lczs_0)
temp_lczs_0 = {key: round(sum(values) / len(values), 2) for key, values in temp_lczs_0.items()}
temp_lczs_1 = {key: round(sum(values) / len(values), 2) for key, values in temp_lczs_1.items()}
print(temp_lczs_0)
difference=cac_difference.difference_dict_avg(temp_lczs_0 ,temp_lczs_1)
output_path = fr'E:\study_idea\小论文\pic\{scenario_1}_daily_cooling'
# pic_title=f'{scenario_files}'
# plot_lcz_hourly_line(data_dict,title,y_label,save_path=None):
title_line=f'{scenario_0}-{scenario_1}'
ylabel='ΔT2  (℃)'
bar_chart.draw_bar_chart(difference,title_line,ylabel,output_path)
