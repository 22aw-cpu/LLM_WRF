'''
目的：可视化一个情景的平均值
'''
import matplotlib
matplotlib.use('Agg')  # 强制使用无头(headless)后台渲染后端
import matplotlib.pyplot as plt
import os
from WRF_Python.CommanFunction import Average
from WRF_Python.CommanFunction import Vision
from config import config
config = config.Config()

def vison_avg(var_name: str, unit: str, scenario_ind: int,day_or_night='Daily'):
    # Nocturnal,Diurnal
    file_scenario = config.wrf_scenarios[scenario_ind]
    dir_output=os.path.join(config.pic_put_path, f'map_t/{var_name}')
    os.makedirs(dir_output, exist_ok=True)

    title = f'{day_or_night} Average {var_name} in {config.name_scenario[scenario_ind]}'
    output_path = fr'{dir_output}\{day_or_night}_avg{var_name}_{file_scenario}'
    t2_avg_array = Average.avg_nc(file_scenario, day_or_night, var_name)
    #只要是2D数组，都可以用这个函数去绘制，不同变量，不同时间处理范围，因为数据的形式一致
    Vision.vision_Grid_avg(file_scenario, t2_avg_array, title, var_name, unit, output_path)

if __name__ == '__main__':
    vison_avg('T2', '°C', 0, 'Daily')

