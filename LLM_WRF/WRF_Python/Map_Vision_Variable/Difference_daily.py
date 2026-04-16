'''
todo：可视化两个情景的差值 map
    1.先计算单个情景的 每日 的平均值（不区分日夜）
    2.两个情景相减
'''
from CommanFunction import Average
from CommanFunction import Vision
import numpy as np
from CommanFunction.Wuhan_Points import Wuhan_point_LCZ

time_scenario= ["2024_History",'C60LCZ24',
'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast',
 'C60LCZ60_ecology','C60LCZ60_nature','C60LCZ60_fast',

'C60LCZ60ecology_CR','C60LCZ60ecology_GR','C60LCZ60ecology_PV',
'C60LCZ60nature_CR','C60LCZ60nature_GR','C60LCZ60nature_PV',
'C60LCZ60fast_CR','C60LCZ60fast_GR','C60LCZ60fast_PV']
roof_add=['2024_CR','2024_GR_28','2024_PV']

name_scenario= ["CTL",'GW',
     'U_EP',    'U_SD',  'U_ED',
     'GW_EP','GW_SD','GW_ED',  #5,6,7

     'CR_GW_EP','GR_GW_EP','PV_GW_EP',  #8,9,10
     'CR_GW_SD', 'GR_GW_SD', 'PV_GW_SD',#11,12,13
     'CR_GW_ED','GR_GW_ED','PV_GW_ED']  #14,15,16
roof_add_abb=['CR_CTL', 'GR_CTL', 'PV_CTL']
ind = ['a', 'b', 'c', 'd',
        'e', 'f', 'g', 'h',
        'i', 'j', 'k', 'l',
        'm', 'n', 'o', 'p']

def extract_built(scenario):
    value_to_coords = Wuhan_point_LCZ(scenario, 31, 40)
    value_to_coords = {int(k - 30): v for k, v in value_to_coords.items()}
    value_to_coords = dict(sorted(value_to_coords.items()))
    return value_to_coords
def roof_mitigation_CTL():
    var_caculate = 'ΔT2'
    unit_var = '℃'
    num_pic = 0
    pic_index = ['a', 'e', 'i']

    # 无屋顶措施
    scenario_files = time_scenario[0]
    t2_avg_array_0 = Average.avg_hour(scenario_files)

    for j in range(len(roof_add)):
        # 有屋顶情景
        scenario_files = roof_add[j]
        abb_sce_1 = roof_add_abb[j]
        print(scenario_files)
        t2_avg_array_1 = Average.avg_hour(scenario_files)

        difference_arr = t2_avg_array_1 - t2_avg_array_0
        mean_diff_built=mean_var_built(difference_arr, scenario_files)
        print(mean_diff_built)

        output_path = fr'E:\study_idea\小论文\pic\Δt_map_roof\({pic_index[num_pic]})_{abb_sce_1}.png'
        title = f'({pic_index[num_pic]}) ΔT2 from {abb_sce_1}'

        # def vision_roof_disperse(time_scenario, array_var, pic_title, process_var, units, mean_built, out_path=None):
        Vision.vision_roof_disperse(scenario_files, difference_arr, title, var_caculate, unit_var, mean_diff_built, output_path)
        num_pic += 1
def roof_mitigation():
    cases_index = [5, 6, 7]
    file_scenario_0 = time_scenario[0]
    ind = ['a', 'b', 'c', 'd',
           'e', 'f', 'g', 'h',
           'i', 'j', 'k', 'l']
    pic_index = ['b','f','j','c','g','k','d','h','l']

    var_caculate = 'ΔT2'
    unit_var = '℃'

    num_pic = 0
    # 要写一个循环
    no_roof = np.array([5, 6, 7])
    roof = np.array([[8, 9, 10], [11, 12, 13], [14, 15, 16]])

    n = 0
    for i in range(len(no_roof)):
        i_no_roof = no_roof[i]
        print(i_no_roof)
        i_roof = roof[i]
        for j in i_roof:
            # 无屋顶措施
            scenario_files = time_scenario[i_no_roof]
            abb_sce_0 = name_scenario[i_no_roof]
            print(scenario_files)
            t2_avg_array_0 = Average.avg_hour(scenario_files)

            # 有屋顶情景
            scenario_files = time_scenario[j]
            abb_sce_1 = name_scenario[j]
            print(scenario_files)
            t2_avg_array_1 = Average.avg_hour(scenario_files)

            difference_arr = t2_avg_array_1 - t2_avg_array_0
            mean_diff_built=mean_var_built(difference_arr, scenario_files)

            output_path = fr'E:\study_idea\小论文\pic\Δt_map_roof\({pic_index[num_pic]})_{abb_sce_1}.png'

            title = f'({pic_index[num_pic]}) ΔT2 from {name_scenario[j]}'

            # Vision.vision_one_color(file_scenario_0,difference_arr,title,var_caculate,unit_var)
            Vision.vision_roof_disperse(file_scenario_0, difference_arr, title, var_caculate, unit_var, mean_diff_built, output_path)
            num_pic += 1
# todo:计算未来和现在的差值
def mean_difference_syner():
    cases_index = [5, 6, 7]
    file_scenario_0 = time_scenario[0]
    pic_index = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']

    var_caculate = 'ΔT2'
    unit_var = '℃'

    num_pic = 0
    # 要写一个循环

    future_scena = np.array([5, 6, 7])
    pic_index = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']
    n = 0

    for j in future_scena:
        # 当前情景
        scenario_files = file_scenario_0
        abb_sce_0 = name_scenario[0]
        print(scenario_files)
        t2_avg_array_0 = Average.avg_hour(scenario_files)

        # 未来情景
        scenario_files = time_scenario[j]
        abb_sce_1 = name_scenario[j]
        print(scenario_files)
        t2_avg_array_1 = Average.avg_hour(scenario_files)

        difference_arr = t2_avg_array_1 - t2_avg_array_0

        output_path = fr'E:\study_idea\小论文\pic\Δt_map_syner\({pic_index[num_pic]})_{abb_sce_1}.png'
        # title=f'{i} Difference T2 Under Urban Development:'
        # Ecological Protection ,Rapid Development, Natural Development
        # response to global warming and urbanization
        # Roof Strategies
        # title=f'{i} ΔT2 Response to {file_scenario_1}'
        title = f'({pic_index[num_pic]}) ΔT2 from {name_scenario[j]}'

        # Vision.vision_one_color(file_scenario_0,difference_arr,title,var_caculate,unit_var)
        # def vision_Grid(time_scenario, array_var, pic_title, process_var, units, mean_built, out_path=None):
        mean_diff_built=mean_var_built(difference_arr, scenario_files)
        Vision.vision_Grid_syner(file_scenario_0, difference_arr, title, var_caculate, unit_var, mean_diff_built,output_path)
        num_pic += 1

def mean_difference_divsion():
    file_scenario_0 = time_scenario[0]
    var_caculate = 'ΔT2'
    unit_var = '℃'
    num_pic = 0
    # 要写一个循环
    future_scena = np.array([2, 3, 4])
    pic_index = ['b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']
    n = 0

    for j in future_scena:
        # 当前情景
        scenario_files = file_scenario_0
        print(scenario_files)
        t2_avg_array_0 = Average.avg_hour(scenario_files)
        # 未来情景
        scenario_files = time_scenario[j]
        abb_sce_1 = name_scenario[j]
        print(scenario_files)
        t2_avg_array_1 = Average.avg_hour(scenario_files)

        difference_arr = t2_avg_array_1 - t2_avg_array_0

        mean_diff_built=mean_var_built(difference_arr, scenario_files)

        output_path = fr'E:\study_idea\小论文\pic\Δt_map\({pic_index[num_pic]})_{abb_sce_1}.png'

        title = f'({pic_index[num_pic]}) ΔT2 from {name_scenario[j]}'

        # Vision.vision_one_color(file_scenario_0,difference_arr,title,var_caculate,unit_var)
        Vision.vision_Grid_individ(file_scenario_0, difference_arr, title, var_caculate, unit_var,mean_diff_built,output_path)
        num_pic += 1
def mean_difference_GW():
    file_scenario_0 = time_scenario[0]
    var_caculate = 'ΔT2'
    unit_var = '℃'
    num_pic = 0
    # 要写一个循环

    future_scena = np.array([1])
    pic_index = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']
    n = 0

    for j in future_scena:
        # 当前情景
        scenario_files = file_scenario_0
        print(scenario_files)
        t2_avg_array_0 = Average.avg_hour(scenario_files)
        # 未来情景
        scenario_files = time_scenario[j]
        abb_sce_1 = name_scenario[j]
        print(scenario_files)
        t2_avg_array_1 = Average.avg_hour(scenario_files)

        difference_arr = t2_avg_array_1 - t2_avg_array_0

        mean_diff_built=mean_var_built(difference_arr, scenario_files)

        output_path = fr'E:\study_idea\小论文\pic\Δt_map\({pic_index[num_pic]})_{abb_sce_1}.png'

        title = f'({pic_index[num_pic]}) ΔT2 from {name_scenario[j]}'

        # Vision.vision_one_color(file_scenario_0,difference_arr,title,var_caculate,unit_var)
        Vision.vision_Grid_individ(file_scenario_0, difference_arr, title, var_caculate, unit_var,mean_diff_built,output_path)
        num_pic += 1
def mean_var_built(difference_arr, scenario_files):
    built_points = extract_built(scenario_files)
    point_values = {}
    for point_id, coords in built_points.items():
        try:
            # 处理嵌套元组的情况
            if isinstance(coords, (list, tuple)):
                # 如果第一个元素还是元组
                if isinstance(coords[0], (list, tuple)):
                    lat_idx, lon_idx = int(coords[0][0]), int(coords[0][1])
                else:
                    lat_idx, lon_idx = int(coords[0]), int(coords[1])

                # 确保索引在数组范围内
                if 0 <= lat_idx < difference_arr.shape[0] and 0 <= lon_idx < difference_arr.shape[1]:
                    point_values[point_id] = difference_arr[lat_idx, lon_idx]
        except (IndexError, TypeError, ValueError) as e:
            print(f"Warning: Could not process coordinates for point {point_id}: {coords}")
            continue
    # 计算均值
    mean_value = sum(point_values.values()) / len(point_values)
    print(f'{scenario_files} mean value: {mean_value}')
    return mean_value


if __name__=='__main__':
 # indivsion()
 #    roof_mitigation()
 # mean_difference()
 # mean_difference_divsion()
 # mean_difference_GW()
 # extract_built(time_scenario[0])
    roof_mitigation_CTL()
 # mean_difference_syner()