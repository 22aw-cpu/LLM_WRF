from CommanFunction import div_circle
from CommanFunction import hours_temp_circle
from CommanFunction import Chart

from CommanFunction import cac_difference
'''
绘制每个LCZ 24小时的折线图
'''
time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_nature','C60LCZ60_fast',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']

name_scenario= ["CTL",'GW',
     'U_EP',   'U_SD', 'U_ED',
     'GW_EP','GW_SD','GW_ED',
     'CR_GW_ED','GR_GW_ED','PV_GW_ED']


# 8-10是屋顶策略
scenario_files=time_scenario[0]
# print(scenario_files)
temp_lcz_0=hours_temp_circle.LCZ_Hours(scenario_files)

# 1234，5-7
def plcz_hourly_line_solo():
    index_s=[1,2,3,4]
    pic_index=['(a)','(b)','(c)','(d)']
    j=0
    for i in index_s:
        scenario_files = time_scenario[i]
        print(scenario_files)
        temp_lcz_1 = hours_temp_circle.LCZ_Hours(scenario_files)

        gw_24 = cac_difference.subtract_dicts(temp_lcz_1, temp_lcz_0)
        y_lab = 'ΔT2 [℃]'

        title_index = pic_index[j]
        j+=1
        tit = fr'{title_index} Hourly ΔT2 under {name_scenario[i]}'
        output_path = fr'E:\study_idea\小论文\pic\line_hour\{title_index}{name_scenario[i]}ΔT2_solo.svg'
        # 绘制单独影响，min=-0.6,max=1.4
        # 绘制协同影响，min=0.3,max=2.0
        ymin = -0.6
        ymax = 1.4
        Chart.plot_lcz_hourly_line_legend(gw_24, tit, y_lab, ymin, ymax, output_path)

def plcz_hourly_line_syner():
    index_s = [5, 6, 7]
    pic_index = ['(a)', '(b)', '(c)', '(d)']
    j = 0
    for i in index_s:
        scenario_files = time_scenario[i]
        print(scenario_files)
        temp_lcz_1 = hours_temp_circle.LCZ_Hours(scenario_files)

        gw_24 = cac_difference.subtract_dicts(temp_lcz_1, temp_lcz_0)
        y_lab = 'ΔT2 [℃]'

        title_index = pic_index[j]
        j += 1
        tit = fr'{title_index} Hourly ΔT2 under {name_scenario[i]}'
        output_path = fr'E:\study_idea\小论文\pic\line_hour\{title_index}{name_scenario[i]}ΔT2_solo.svg'
        # 绘制单独影响，min=-0.6,max=1.4
        # 绘制协同影响，min=0.3,max=2.0
        ymin = 0.3
        ymax = 2
        Chart.plot_lcz_hourly_line_legend(gw_24, tit, y_lab, ymin, ymax, output_path)

if __name__ == '__main__':
    plcz_hourly_line_solo()
    plcz_hourly_line_syner()