'''
todo：可视化两个情景的差值 map
    1.先计算单个情景的 白天/夜晚 的平均值
    2.两个情景相减
'''
from CommanFunction import Average
from CommanFunction import Vision


time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_nature','C60LCZ60_fast',

'C60LCZ60ecology_CR','C60LCZ60ecology_GR','C60LCZ60ecology_PV',
'C60LCZ60nature_CR','C60LCZ60nature_GR','C60LCZ60nature_PV',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']

name_scenario= ["CTL",'CC',
     'EP',    'SD',  'ED',
     'CC_EP','CC_SD','CC_ED',  #5,6,7

     'CR_EP','GR_EP','PR_EP',  #8,9,10
     'CR_SD', 'GR_SD', 'PR_SD',#11,12,13
     'CR_ED','GR_ED','PR_ED']  #14,15,16



def indivsion():

# todo:绘制单独的影响
#     文件夹不同
#     循环：
#     日夜
#        不同情景

 cases_index=[1,2,3,4]
 file_scenario_0=time_scenario[0]
 pic_index=['a','b','c','d','e','f','g','h','i']

 var_caculate = 'ΔT2'
 unit_var = '℃'

 DN='Diurnal','Nocturnal'
 num_pic=0
 for i in DN:
  for case in cases_index:
   file_scenario_1 = time_scenario[case]
   output_path = fr'E:\study_idea\小论文\pic\Δt_map\{i}_{file_scenario_1}.png'
   # title=f'{i} Difference T2 Under Urban Development:'
   # Ecological Protection ,Rapid Development, Natural Development
   # response to global warming and urbanization
   # Roof Strategies
   # title=f'{i} ΔT2 Response to {file_scenario_1}'
   title = f'({pic_index[num_pic]}) {i} ΔT2 from {name_scenario[case]}'
   t2_avg_array_0 = Average.avg_nc(file_scenario_0, i)
   t2_avg_array_1 = Average.avg_nc(file_scenario_1, i)

   difference_arr = t2_avg_array_1 - t2_avg_array_0
   print(difference_arr)

   # Vision.vision_one_color(file_scenario_0,difference_arr,title,var_caculate,unit_var)
   Vision.vision_Grid(file_scenario_0, difference_arr, title, var_caculate, unit_var, output_path)
   num_pic+=1

def synergis():
    # todo:绘制单独的影响
    #     文件夹不同
    #     循环：
    #     日夜
    #        不同情景

    cases_index = [5, 6, 7]
    file_scenario_0 = time_scenario[0]
    pic_index = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']

    var_caculate = 'ΔT2'
    unit_var = '℃'

    DN = 'Diurnal', 'Nocturnal'
    num_pic = 0
    for i in DN:
        for case in cases_index:
            file_scenario_1 = time_scenario[case]
            output_path = fr'E:\study_idea\小论文\pic\Δt_map_syner\{i}_{file_scenario_1}.png'
            # title=f'{i} Difference T2 Under Urban Development:'
            # Ecological Protection ,Rapid Development, Natural Development
            # response to global warming and urbanization
            # Roof Strategies
            # title=f'{i} ΔT2 Response to {file_scenario_1}'
            title = f'({pic_index[num_pic]}) {i} ΔT2 from {name_scenario[case]}'
            t2_avg_array_0 = Average.avg_nc(file_scenario_0, i)
            t2_avg_array_1 = Average.avg_nc(file_scenario_1, i)

            difference_arr = t2_avg_array_1 - t2_avg_array_0
            print(difference_arr)

            # Vision.vision_one_color(file_scenario_0,difference_arr,title,var_caculate,unit_var)
            Vision.vision_Grid(file_scenario_0, difference_arr, title, var_caculate, unit_var, output_path)
            num_pic += 1

def roof_mitigation():
    cases_index = [5, 6, 7]
    file_scenario_0 = time_scenario[0]
    pic_index = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']

    var_caculate = 'ΔT2'
    unit_var = '℃'

    DN = 'Diurnal', 'Nocturnal'
    num_pic = 0
    for i in DN:
        for case in cases_index:
            file_scenario_1 = time_scenario[case]
            output_path = fr'E:\study_idea\小论文\pic\Δt_map_syner\{i}_{file_scenario_1}.png'
            # title=f'{i} Difference T2 Under Urban Development:'
            # Ecological Protection ,Rapid Development, Natural Development
            # response to global warming and urbanization
            # Roof Strategies
            # title=f'{i} ΔT2 Response to {file_scenario_1}'
            title = f'({pic_index[num_pic]}) {i} ΔT2 from {name_scenario[case]}'
            t2_avg_array_0 = Average.avg_nc(file_scenario_0, i)
            t2_avg_array_1 = Average.avg_nc(file_scenario_1, i)

            difference_arr = t2_avg_array_1 - t2_avg_array_0
            print(difference_arr)

            # Vision.vision_one_color(file_scenario_0,difference_arr,title,var_caculate,unit_var)
            Vision.vision_Grid(file_scenario_0, difference_arr, title, var_caculate, unit_var, output_path)
            num_pic += 1


if __name__=='__main__':
 # indivsion()
    synergis()