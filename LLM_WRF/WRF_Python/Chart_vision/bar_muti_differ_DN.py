from CommanFunction import div_circle
from CommanFunction import hours_temp_circle
from CommanFunction import bar_chart
from CommanFunction import cac_difference

'''
屋顶改造策略   用
绘制柱状图：区分日夜，一个图中多个柱状
'''
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
'C60LCZ60_ecology','C60LCZ60_nature','C60LCZ60_fast',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']

name_scenario= ["CTL",'CC',
     'EP',    'SD',  'ED',
     'CC_EP','CC_SD','CC_ED',
     'CR_ED','GR_ED','PR_ED']

variables=['T2','HFX','LH','SHG','ACHFX','GRDFLX','EP_PV_URB3D']
choose_var=variables[2]

if choose_var=='T2':
   unit='℃'
elif choose_var=='HFX' or 'LH'or 'SHG'or 'ACHFX'or 'GRDFLX'or'EP_PV_URB3D':
   unit=' W/m$^2$'

daynight=['Diurnal','Nocturnal']
dn=daynight[1]

scenario_0=time_scenario[7]
label_sce_0=name_scenario[7]

scenario_1=time_scenario[8]
label_sce_1=name_scenario[8]

scenario_2=time_scenario[9]
label_sce_2=name_scenario[9]

scenario_3=time_scenario[10]
label_sce_3=name_scenario[10]

# 这里要得到的数组：日间或夜间  每个LCZ的    平均蒸腾强度，一个键一个值
temp_lczs_0=bar_chart.dictionaries_Scenario(scenario_0,dn,choose_var)
temp_lczs_1=bar_chart.dictionaries_Scenario(scenario_1,dn,choose_var)
temp_lczs_2=bar_chart.dictionaries_Scenario(scenario_2,dn,choose_var)
temp_lczs_3=bar_chart.dictionaries_Scenario(scenario_3,dn,choose_var)

difference_1=bar_chart.difference_dict(temp_lczs_1, temp_lczs_0)
difference_2=bar_chart.difference_dict(temp_lczs_2, temp_lczs_0)
difference_3=bar_chart.difference_dict(temp_lczs_3, temp_lczs_0)

title_index='f)'
title_line=f'{title_index} {dn} Δ{choose_var} between {label_sce_0} and roof retrofit strategies'
legend_title='Scenarios of roof retrofit strategy'
output_path = fr'E:\study_idea\小论文\pic\{title_line}.svg'
ylabel=fr'Δ{choose_var}  [{unit}]'
bar_chart.draw_mut_bar_chart(difference_1,difference_2,difference_3,label_sce_1,label_sce_2,label_sce_3,legend_title,title_line, ylabel,output_path)