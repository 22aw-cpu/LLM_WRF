from CommanFunction import div_circle
from CommanFunction import hours_temp_circle
from CommanFunction import dict

'''
统计 每个LCZ 24小时的最大温差
'''
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast'
 'C60LCZ60_ecology','C60LCZ60_fast','C60LCZ60_nature'
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PVW']
scenario_files=time_scenario[0]
temp_lczs=hours_temp_circle.LCZ_Hours(scenario_files)
max_mi=dict.get_lcz_min_max(temp_lczs)
print(max_mi)

