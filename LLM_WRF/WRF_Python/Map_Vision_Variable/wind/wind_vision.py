'''
目的：可视化一个情景的平均值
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


# time_scenario= "2024_History",'C60LCZ24','C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast'
# handle_index=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]

handle_index=[0,5,6,7]
pic_idx=['(a)','(b)','(c)','(d)','(e)','(f)','(g)','(h)','(i)','(j)','(k)','(l)','(m)','(n)','(o)','(p)','(q)']
n=0
for index in handle_index:
    file_scenario = time_scenario[index]
    var_caculate = 'wind speed'
    unit_var = 'm/s'
    output_path = fr'E:\study_idea\小论文\pic\wind\{var_caculate}_{file_scenario}'
    title = f'{pic_idx[n]}  {name_scenario[index]}'
    n+=1
    v_avg_array = Average.avg_hour_wind(file_scenario)

    u10, v10 = Average.load_u10_v10_from_wrf(file_scenario)

    Vision.vision_wind_avg(file_scenario, v_avg_array, u10, v10, title, var_caculate, unit_var, output_path)


