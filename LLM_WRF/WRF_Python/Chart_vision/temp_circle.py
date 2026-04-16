from CommanFunction import div_circle
from CommanFunction import hours_temp_circle


# time_scenario= "2024_History",'C60LCZ24',
# 'C24LCZ60_ecology','C24LCZ60_nature','C24LCZ60_fast'
#  C60LCZ60_ecology,C60LCZ60_fast,C60LCZ60_nature
# C60LCZ60fast_CR,C60LCZ60fast_GR,C60LCZ60fast_PV
scenario_files='C60LCZ60fast_GR'
temp_lczs=hours_temp_circle.LCZ_Hours(scenario_files)
output_path = fr'E:\study_idea\小论文\pic\{scenario_files}_24hours_temp'
pic_title=f'{scenario_files}'
ax = div_circle.draw_segmented_ring(
    temp_lczs,
    center=(0.5, 0.5),
    title=pic_title,
    outer_radius=0.7,
    ring_width=0.1,
    start_angle=0,
    end_angle=330,
    output_path=output_path,
    num_segments=24,
    gap_angle=1.0,
    alpha=1 # 设置透明度
)
