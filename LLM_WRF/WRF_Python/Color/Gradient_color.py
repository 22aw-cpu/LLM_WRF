import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.cm import ScalarMappable
import numpy as np

# 这个颜色是蓝色白色暖色，负值 0 和 正值
def color_coolwarm():
    # 创建从蓝 -> 白 -> 红的渐变 colormap
    colors = [
        (0.0, 0.0, 1.0),   # 深蓝（负值）
        (0.7, 0.7, 1.0),   # 浅蓝

        (1.0, 1.0, 1.0),   # 白色（零点）

        '#e67e22',   # 浅红
        '#784212'    # 深红（正值）
    ]
    cmap_name = 'custom_div_cmap'
    return mcolors.LinearSegmentedColormap.from_list(cmap_name, colors, N=256)

def dark_coolwarm():
    # 创建从蓝 -> 白 -> 红的渐变 colormap
    colors = ['#0024ff', '#475cd9', '#9ebeff', '#ffffff', '#ff9f6e','#fe6438','#ff002d']
    cmap_name = 'custom_div_cmap'
    return mcolors.LinearSegmentedColormap.from_list(cmap_name, colors, N=256)

def color_onlywarm():
    # 创建从蓝 -> 白 -> 红的渐变 colormap
    colors = [
        (1.0, 1.0, 1.0),   # 白色（零点）

         '#ff9f6e','#fe6438','#ff002d'
    ]
    cmap_name = 'custom_div_cmap'
    return mcolors.LinearSegmentedColormap.from_list(cmap_name, colors, N=256)

def Color_multi():
    colors = [
        "#5a285b", "#533293", "#0562af", "#008fd2",
        "#00a6e6", "#00b8ee", "#00bef1", "#00beef",
        "#00b8bf", "#31b44e", "#8ac756", "#c8dc5c",
        "#fdec5e","#f9da60","#f2aa61","#ef7e5f",
        "#ea425d","#ee7eb2","#eeafcf","#f9d8e8"
    ]
    cmap_name = 'custom_div_cmap'
    return mcolors.LinearSegmentedColormap.from_list(cmap_name, colors, N=256)

def Color_pur():

    # '#2e2141','#624772', '#90779d','#a5a371','#a58a71','#72394c','#c16785','#f1aec4'bfd061
    colors = [
        '#FFFFFF', '#9F0097','#40003E'
    ]
    cmap_name = 'custom_div_cmap'
    return mcolors.LinearSegmentedColormap.from_list(cmap_name, colors, N=6)