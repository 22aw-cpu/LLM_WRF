from CommanFunction import div_circle
from CommanFunction import hours_temp_circle
from CommanFunction import Chart
from CommanFunction import cac_difference
import numpy as np

'''
绘制屋顶措施冷却效果  每个LCZ 24小时的折线图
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

def line_mitigation_future():
     no_roof = np.array([5, 6, 7])
     roof = np.array([[8, 9, 10], [11, 12, 13], [14, 15, 16]])
     pic_index = [ 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't']
     n = 0
     for i in range(len(no_roof)):
          i_no_roof = no_roof[i]
          print(i_no_roof)
          i_roof = roof[i]
          for j in i_roof:
               # 无屋顶情景
               scenario_files = time_scenario[i_no_roof]
               abb_sce_0 = name_scenario[i_no_roof]
               print(scenario_files)
               temp_lcz_0 = hours_temp_circle.LCZ_Hours(scenario_files)

               # 有屋顶情景
               scenario_files = time_scenario[j]
               abb_sce_1 = name_scenario[j]
               print(scenario_files)
               temp_lcz_1 = hours_temp_circle.LCZ_Hours(scenario_files)

               # 形参1-形参2
               gw_24 = cac_difference.subtract_dicts(temp_lcz_1, temp_lcz_0)
               y_lab = 'ΔT2  [℃]'
               title_index = f'({pic_index[n]})'
               n = n + 1
               tit = f'{title_index} ΔT2  between {abb_sce_0} and {abb_sce_1}'
               output_path = fr'E:\study_idea\小论文\pic\tempera\{scenario_files}ΔT2_24hours_cooling.svg'
               # (data_dict,title,y_label,ymin=None,ymax=None,save_path=None): max=0.4,min=-1.7
               Chart.plot_lcz_hourly_line(gw_24, tit, y_lab, ymin=-1.7, ymax=0.4, save_path=output_path)

def line_mitigation_CTL():
     pic_index = ['a', 'b', 'c']
     n = 0
     # 无屋顶情景
     scenario_files = time_scenario[0]
     abb_sce_0 = name_scenario[0]
     print(scenario_files)
     temp_lcz_0 = hours_temp_circle.LCZ_Hours(scenario_files)

     for j in range(3):
          # 有屋顶情景
          scenario_files = roof_add[j]
          abb_sce_1 = roof_add_abb[j]
          print(scenario_files)
          temp_lcz_1 = hours_temp_circle.LCZ_Hours(scenario_files)

          # 形参1-形参2
          gw_24 = cac_difference.subtract_dicts(temp_lcz_1, temp_lcz_0)
          y_lab = 'ΔT2  [℃]'
          title_index = f'({pic_index[n]})'
          n = n + 1
          tit = f'{title_index} ΔT2  between {abb_sce_0} and {abb_sce_1}'
          output_path = fr'E:\study_idea\小论文\pic\tempera\{scenario_files}ΔT2_24hours_cooling.svg'
          # (data_dict,title,y_label,ymin=None,ymax=None,save_path=None): max=0.4,min=-1.7
          Chart.plot_lcz_hourly_line(gw_24, tit, y_lab,  ymin=-1.7, ymax=0.4, save_path=output_path)

if __name__ == '__main__':
     line_mitigation_CTL()
     # line_mitigation_future()
