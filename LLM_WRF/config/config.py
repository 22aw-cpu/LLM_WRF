import os
import datetime
import pytz
from pathlib import Path
from dotenv import load_dotenv
from WRF_Python.sunrise.Sunrise import get_sunrise_sunset_hours

# 加载环境变量
load_dotenv()

class Config(object):
    def __init__(self):
        #大模型信息（从环境变量中读取）
        self.api_key=os.getenv("API_KEY", "")
        self.api_url=os.getenv("API_URL", "https://dashscope.aliyuncs.com/compatible-mode/v1")
        self.model_name=os.getenv("MODEL_NAME", "qwen-turbo")
        #WRF数据信息
        #WRF数据主路径
        BASE_DIR = Path(__file__).resolve().parent.parent
        self.wrf_data_path=BASE_DIR /'example_data'
        #WRF数据情景路径（分目录），直接看#WRF数据主路径下有哪些文件夹

        self.wrf_scenarios =[str(p.name) for p in Path(self.wrf_data_path).iterdir() if p.is_dir()]

        #设置WRF处理的嵌套域的索引，这里设置为1，一般是处理为最内层的的，这里设置为1是为了example,的体积小一点
        self.domain_index=3

        #WRF情景的简称，用于绘制图片的标题
        self.name_scenario = ["CTL_CR","CTL","CTL_PV"]
        #图片输出路径,放在项目根目录下
        BASE_DIR = Path(__file__).resolve().parent.parent
        self.pic_put_path = str(BASE_DIR / "output")

        #WRF模拟区域的时区，用来判断是否是夜间或日间的时间
        self.WRF_area_latitude = 30.5928
        self.WRF_area_longitude = 114.3055
        #用来判断夜间或日间的时间
        self.simulation_time = "2024-08-04"
        self.sunrise_time, self.sunset_time = get_sunrise_sunset_hours(
    self.WRF_area_latitude,
    self.WRF_area_longitude,
    datetime.date.fromisoformat(self.simulation_time)
)

if __name__ == '__main__':
    config = Config()
    print(config.wrf_scenarios)