from pycirclize import Circos
import pandas as pd
import matplotlib.pyplot as plt
from Color import LCZ_Color

def chord_LCZ(matrix_data,pic_title,save_path=None):

    # 矩阵数据的含义：S1转移到 E1,E2,E3 的数量，以此类推
    # 所以这里应该填历史LCZ转移到各LCZ类别的数量
    matrix_df = pd.DataFrame(matrix_data, index=[ "H-LCZ2", "H-LCZ3",'H-LCZ4','H-LCZ5','H-LCZ6','H-LCZ8','H-LCZ9','H-LCZ10',"H-Nature"], columns=["F-LCZ2", "F-LCZ3",'F-LCZ4','F-LCZ5','F-LCZ6','F-LCZ8','F-LCZ9','F-LCZ10',"F-Nature"])

    nature_LCZ = {
         'H-LCZ2': '#cd0000', 'H-LCZ3': '#fb0000',  'H-LCZ4':'#b24057',   'H-LCZ5':'#8e5951', 'H-LCZ6': '#ff9b56',  'H-LCZ8':'#484f58',  'H-LCZ9':'#e9bda0',   'H-LCZ10':'#565253','H-Nature': '#509c82',

         'F-LCZ2': '#cd0000', 'F-LCZ3': '#fb0000', 'F-LCZ4': '#cc7888', 'F-LCZ5': '#b6826d', 'F-LCZ6': '#ff9b56', 'F-LCZ8': '#85898e','F-LCZ9': '#e9ccb9', 'F-LCZ10': '#565253','F-Nature': '#c1e6d9',
    }


    # 绘制弦图
    circos = Circos.initialize_from_matrix(
        matrix_df,
        space=1,
        start=0,
        end=360,
        # 节点间距
        r_lim=(80, 100),  # 半径范围
        cmap=nature_LCZ,
        label_kws=dict(size=5),  # 控制字的大小
        link_kws=dict(ec="black", lw=0.5) ,# 弦边框

    )
    fig = circos.plotfig()
    plt.title(f"{pic_title}")
    if save_path:
        plt.savefig(save_path, dpi=200, bbox_inches='tight')
    plt.show()  # 显示图形但不保存


