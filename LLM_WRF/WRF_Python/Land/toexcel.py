import pickle
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd


time_scenario= ["2024_History",'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast']
name_scenario=['CTL','EP','SD','ED']
index=3
time_scenario_before='2024_History'
time_scenario_after=time_scenario[index]


with open(f'transition_matrix_{time_scenario_after}.pkl', 'rb') as f:
   matrix = pickle.load(f)
   print( matrix)

# topd=[]
# #
# print(matrix[0])
# # 转置
# matrix = matrix.T
# for i in range(len(matrix)):
#     topd.extend(matrix[i])
#
# print(topd)
# # 将这个数组写入excel中，一列
# df = pd.DataFrame(topd, columns=['LCZ'])
# df.to_excel('LCZ_transfer.xlsx', index=False)