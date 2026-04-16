import os
import sys
# 将项目根目录添加到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from WRF_Python.CommanFunction import div_circle
from WRF_Python.CommanFunction import hours_temp_circle
from WRF_Python.CommanFunction import Chart
from config import config
config = config.Config()

'''
绘制每个LCZ 24小时的折线图
'''
def line_hours(scenario_index:int, variable, unit, lcz_list=None):
  """
  绘制指定LCZ类别的24小时平均折线图
  
  Args:
      scenario_index: 情景索引
      variable: 变量名（如'T2'）
      unit: 单位（如'°C'）
      lcz_list: 要绘制的LCZ类别列表，默认为None（绘制所有LCZ）
  """
  scenario_files = config.wrf_scenarios[scenario_index]
  temp_lczs, max_y, min_y = hours_temp_circle.LCZ_Hours(scenario_files, variable)
  
  # 过滤指定的LCZ类别
  if lcz_list:
      filtered_lczs = {k: v for k, v in temp_lczs.items() if k in lcz_list}
      # 重新计算最大值和最小值
      if filtered_lczs:
          all_values = []
          for values in filtered_lczs.values():
              all_values.extend(values)
          max_y = max(all_values)
          min_y = min(all_values)
          temp_lczs = filtered_lczs
      else:
          print("警告：指定的LCZ列表中没有数据")
          return

  dir_output = os.path.join(config.pic_put_path, f'line_chart/{variable}')
  os.makedirs(dir_output, exist_ok=True)
  
  # 构建标题
  if lcz_list:
      lcz_str = '-'.join(map(str, sorted(lcz_list)))
      title_line = f'Hourly Average {variable} (LCZ {lcz_str}) in {config.name_scenario[scenario_index]}'
  else:
      title_line = f'Hourly Average {variable} in {config.name_scenario[scenario_index]}'
  
  output_path = fr'{dir_output}\{title_line.replace(' ', '_')}.png'
  ylabel = f'{variable}[{unit}]'
  ymin = min_y - 0.05 * min_y
  ymax = max_y + 0.05 * max_y
  Chart.plot_lcz_hourly_line_legend(temp_lczs, title_line, ylabel, ymin=ymin, ymax=ymax, save_path=output_path)

def line_hours_diff(scenario_index1:int, scenario_index2:int, variable, unit, lcz_list=None):
  """
  绘制两个情景之间的差值折线图（情景2 - 情景1）
  
  Args:
      scenario_index1: 第一个情景索引（基准情景）
      scenario_index2: 第二个情景索引（对比情景）
      variable: 变量名（如'T2'）
      unit: 单位（如'°C'）
      lcz_list: 要绘制的LCZ类别列表，默认为None（绘制所有LCZ）
  """
  # 获取两个情景的数据
  scenario_files1 = config.wrf_scenarios[scenario_index1]
  scenario_files2 = config.wrf_scenarios[scenario_index2]
  
  # 计算两个情景的24小时数据
  temp_lczs1, _, _ = hours_temp_circle.LCZ_Hours(scenario_files1, variable)
  temp_lczs2, _, _ = hours_temp_circle.LCZ_Hours(scenario_files2, variable)
  
  # 计算差值（情景2 - 情景1）
  diff_lczs = {}
  for lcz in temp_lczs1:
      if lcz in temp_lczs2:
          diff_values = [v2 - v1 for v1, v2 in zip(temp_lczs1[lcz], temp_lczs2[lcz])]
          diff_lczs[lcz] = diff_values
  
  # 过滤指定的LCZ类别
  if lcz_list:
      filtered_lczs = {k: v for k, v in diff_lczs.items() if k in lcz_list}
      if filtered_lczs:
          diff_lczs = filtered_lczs
      else:
          print("警告：指定的LCZ列表中没有数据")
          return
  
  # 计算差值的最大值和最小值
  if diff_lczs:
      all_values = []
      for values in diff_lczs.values():
          all_values.extend(values)
      max_y = max(all_values)
      min_y = min(all_values)
  else:
      print("警告：两个情景没有共同的LCZ数据")
      return
  
  dir_output = os.path.join(config.pic_put_path, f'line_chart/{variable}')
  os.makedirs(dir_output, exist_ok=True)
  
  # 构建标题
  scenario1_name = config.name_scenario[scenario_index1]
  scenario2_name = config.name_scenario[scenario_index2]
  
  if lcz_list:
      lcz_str = '-'.join(map(str, sorted(lcz_list)))
      title_line = f'Hourly Difference {variable} (LCZ {lcz_str})\n{scenario2_name} - {scenario1_name}'
  else:
      title_line = f'Hourly Difference {variable}\n{scenario2_name} - {scenario1_name}'
  
  output_path = fr'{dir_output}\{title_line.replace(' ', '_').replace('\n', '_')}.png'
  ylabel = f'Difference in {variable}[{unit}]'
  ymin = min_y - 0.05 * abs(min_y) if min_y != 0 else -1
  ymax = max_y + 0.05 * abs(max_y) if max_y != 0 else 1
  Chart.plot_lcz_hourly_line_legend(diff_lczs, title_line, ylabel, ymin=ymin, ymax=ymax, save_path=output_path)

if __name__ == '__main__':
    # 示例1：绘制所有LCZ的折线图（默认行为）
    print("绘制所有LCZ的折线图...")
    line_hours(1, 'T2', '°C')
    
    # 示例2：绘制特定LCZ的折线图（LCZ 1, 2, 3）
    # print("\n绘制LCZ 1, 2, 3的折线图...")
    # line_hours(1, 'T2', '°C', lcz_list=[1, 2, 3])
    
    # # 示例3：绘制单个LCZ的折线图（LCZ 5）
    # print("\n绘制LCZ 5的折线图...")
    # line_hours(1, 'T2', '°C', lcz_list=[5])
    
    # # 示例4：绘制多个不连续LCZ的折线图（LCZ 4, 7, 10）
    # print("\n绘制LCZ 4, 7, 10的折线图...")
    # line_hours(1, 'T2', '°C', lcz_list=[4, 7, 10])
    
    # # 示例5：绘制两个情景的差值折线图（所有LCZ）
    # print("\n绘制两个情景的差值折线图（所有LCZ）...")
    # line_hours_diff(0, 1, 'T2', '°C')
    
    # # 示例6：绘制两个情景的差值折线图（特定LCZ）
    # print("\n绘制两个情景的差值折线图（LCZ 1, 2, 3）...")
    # line_hours_diff(0, 1, 'T2', '°C', lcz_list=[1, 2, 3])
