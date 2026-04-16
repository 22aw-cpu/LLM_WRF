from CommanFunction import div_circle
from CommanFunction import hours_temp_circle
from CommanFunction import Chart
from CommanFunction import cac_difference

'''
绘制武汉市平均气温 24小时 的折线图，不区分LCZ
'''
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_nature','C60LCZ60_fast',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']
scenario_files_0=time_scenario[0]


scenario_files_1=time_scenario[5]
scenario_files_2=time_scenario[6]
scenario_files_3=time_scenario[7]

temp_lczs_0=hours_temp_circle.noLCZ_Hours(scenario_files_0)
# print(temp_lczs_0)

temp_lczs_1=hours_temp_circle.noLCZ_Hours(scenario_files_1)
print(temp_lczs_1)
temp_lczs_2=hours_temp_circle.noLCZ_Hours(scenario_files_2)
print(temp_lczs_2)
temp_lczs_3=hours_temp_circle.noLCZ_Hours(scenario_files_3)
print(temp_lczs_2)

# 字典1-字典2
differ_1=cac_difference.difference_dict_avg(temp_lczs_1,temp_lczs_0)
print(differ_1)
avg_1=cac_difference.average_of_dict_values(differ_1)
print(avg_1)
differ_2=cac_difference.difference_dict_avg(temp_lczs_2,temp_lczs_0)
avg_2=cac_difference.average_of_dict_values(differ_2)
print(avg_2)
differ_3=cac_difference.difference_dict_avg(temp_lczs_3,temp_lczs_0)
avg_3=cac_difference.average_of_dict_values(differ_3)
print(avg_3)
# print(differ_1)

# output_path = fr'E:\study_idea\小论文\pic\{scenario_files}_24hours_LINE.svg'
# # pic_title=f'{scenario_files}'
# # def plot_lcz_hourly_line(data_dict,title,y_label,save_path=None):
# title_line=f'Hourly Average T2 in CTL'
# ylabel='T2  [℃]'
# Chart.plot_dict_line_noLCZ(differ_1,differ_2,differ_3,'   ')