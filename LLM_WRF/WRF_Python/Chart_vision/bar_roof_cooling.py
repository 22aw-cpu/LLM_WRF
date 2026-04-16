from matplotlib import pyplot as plt

from CommanFunction import div_circle
from CommanFunction import hours_temp_circle
from CommanFunction import bar_chart
from CommanFunction import cac_difference

'''
用于：屋顶策略冷却效果
绘制柱状图：区分日夜，一个图中多个柱状
'''
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_nature','C60LCZ60_fast',

'C60LCZ60ecology_CR','C60LCZ60ecology_GR','C60LCZ60ecology_PV',
'C60LCZ60nature_CR','C60LCZ60nature_GR','C60LCZ60nature_PV',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']

name_scenario= ["CTL",'CC',
     'EP',    'SD',  'ED',
     'GW_EP','GW_SD','GW_ED',        #5 6 7

     'CR_GW_EP','GR_GW_EP','PV_GW_EP',  # 8，9，10 生态保护
     'CR_GW_SD', 'GR_GW_SD', 'PV_GW_SD',# 11，12，13 自然
     'CR_GW_ED','GR_GW_ED','PV_GW_ED']# 14，15，16 经济

roof_add=['2024_CR','2024_GR_28','2024_PV']
roof_add_abb=['CR_CTL', 'GR_CTL', 'PV_CTL']
variables=['T2','HFX','LH','SHG','ACHFX','GRDFLX','EP_PV_URB3D']
choose_var=variables[0]

if choose_var=='T2':
   unit='℃'
elif choose_var=='HFX':
   unit=' W/m$^2$'
elif choose_var=='LH':
    unit = 'W/m$^2$'

if choose_var=='T2':
    ymin = -1
    ymax = 0.1
elif choose_var=='HFX' :
    ymin = -120
    ymax = 20
elif choose_var=='LH':
    ymin = -10
    ymax = 70

daynight=['Diurnal','Nocturnal']
# 5，6，7

def bar_roof_cooling_future():
    baseline_idx = [5, 6, 7]
    compare_idx = [[8, 9, 10], [11, 12, 13], [14, 15, 16]]
    title_index = ['(b)', '(c)', '(d)', '(f)', '(g)', '(h)', '(i)', '(j)', '(k)', '(l)', '(m)', '(n)', '(o)', '(p)',
                   '(q)']
    t_idx = 0
    # 创建2行3列的子图布局
    # fig, axes = plt.subplots(nrows=2, ncols=3, figsize=(15, 10))
    for dn in daynight:
        for i, b_idx in enumerate(baseline_idx):
            scenario_0 = time_scenario[b_idx]
            label_sce_0 = name_scenario[b_idx]

            scenario_1 = time_scenario[compare_idx[i][0]]
            label_sce_1 = name_scenario[compare_idx[i][0]]

            scenario_2 = time_scenario[compare_idx[i][1]]
            label_sce_2 = name_scenario[compare_idx[i][1]]

            scenario_3 = time_scenario[compare_idx[i][2]]
            label_sce_3 = name_scenario[compare_idx[i][2]]
            label_sce_1 = 'CR'
            label_sce_2 = 'GR'
            label_sce_3 = 'PV'

            # 这里要得到的数组：日间或夜间  每个LCZ的    平均蒸腾强度，一个键一个值
            temp_lczs_0 = bar_chart.dictionaries_Scenario(scenario_0, dn, choose_var)
            temp_lczs_1 = bar_chart.dictionaries_Scenario(scenario_1, dn, choose_var)
            temp_lczs_2 = bar_chart.dictionaries_Scenario(scenario_2, dn, choose_var)
            temp_lczs_3 = bar_chart.dictionaries_Scenario(scenario_3, dn, choose_var)

            difference_1 = bar_chart.difference_dict(temp_lczs_1, temp_lczs_0)
            difference_2 = bar_chart.difference_dict(temp_lczs_2, temp_lczs_0)
            difference_3 = bar_chart.difference_dict(temp_lczs_3, temp_lczs_0)

            title_line = f'{title_index[t_idx]} {dn} Δ{choose_var}(Retrofit-{label_sce_0})'
            t_idx += 1
            # legend_title='Scenarios under global warming and urban development'
            output_path = fr'E:\study_idea\小论文\pic\roof\{choose_var}\{title_line}roof_cooling.svg'
            ylabel = fr'Δ{choose_var} [{unit}]'

            bar_chart.draw_mut_bar_chart(difference_1, difference_2, difference_3, label_sce_1, label_sce_2,
                                         label_sce_3,
                                         title_line, ylabel, ymax, ymin, output_path)

def bar_roof_cooling_CTL():
    compare_idx = [0,1,2]
    title_index = ['(a)', '(e)']
    t_idx = 0
    # 创建2行3列的子图布局
    for dn in daynight:
        #情景文件夹名字
        scenario_0 = time_scenario[0]
        #情景简称
        label_sce_0 = name_scenario[0]

        scenario_1 = roof_add[compare_idx[0]]
        # label_sce_1 = roof_add_abb[compare_idx[0]]
        scenario_2 = roof_add[compare_idx[1]]
        # label_sce_2 = roof_add_abb[compare_idx[1]]
        scenario_3 = roof_add[compare_idx[2]]
        # label_sce_3 = roof_add_abb[compare_idx[2]]

        label_sce_1 ='CR'
        label_sce_2 ='GR'
        label_sce_3 ='PV'

        # 这里要得到的数组：日间或夜间  每个LCZ的    平均蒸腾强度，一个键一个值
        temp_lczs_0 = bar_chart.dictionaries_Scenario(scenario_0, dn, choose_var)
        temp_lczs_1 = bar_chart.dictionaries_Scenario(scenario_1, dn, choose_var)
        temp_lczs_2 = bar_chart.dictionaries_Scenario(scenario_2, dn, choose_var)
        temp_lczs_3 = bar_chart.dictionaries_Scenario(scenario_3, dn, choose_var)

        difference_1 = bar_chart.difference_dict(temp_lczs_1, temp_lczs_0)
        difference_2 = bar_chart.difference_dict(temp_lczs_2, temp_lczs_0)
        difference_3 = bar_chart.difference_dict(temp_lczs_3, temp_lczs_0)

        title_line = f'{title_index[t_idx]} {dn} Δ{choose_var}(Retrofit-{label_sce_0})'
        t_idx += 1
        # legend_title='Scenarios under global warming and urban development'
        output_path = fr'E:\study_idea\小论文\pic\roof\{choose_var}\{title_line}roof_cooling.svg'
        ylabel = fr'Δ{choose_var} [{unit}]'

        bar_chart.draw_mut_bar_chart(difference_1, difference_2, difference_3, label_sce_1, label_sce_2,
                                     label_sce_3,
                                     title_line, ylabel, ymax, ymin, output_path)
if __name__ == '__main__':
    # bar_roof_cooling_future()
    bar_roof_cooling_CTL()






