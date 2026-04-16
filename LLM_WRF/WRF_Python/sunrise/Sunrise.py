from astral import LocationInfo
from astral.sun import sun
import datetime
import pytz

def get_sunrise_sunset_hours(latitude, longitude, date):
    """
    根据经纬度和日期计算标准时间中的日出日落小时
    
    Args:
        latitude: 纬度
        longitude: 经度
        date: 日期，格式为datetime.date对象
    
    Returns:
        tuple: (日出小时, 日落小时)，均为整数
    """
    # 创建临时地点信息，时区设为UTC以获取标准时间
    temp_city = LocationInfo("Temp", "Temp", "UTC", latitude, longitude)
    
    # 获取某一天的日出日落时间（标准时间）
    s = sun(temp_city.observer, date=date, tzinfo=pytz.UTC)
    
    # 提取小时部分（标准时间）
    sunrise_hour = int(s['sunrise'].strftime('%H'))
    sunset_hour = int(s['sunset'].strftime('%H'))
    
    return sunrise_hour, sunset_hour

# 测试函数
if __name__ == "__main__":
    # 测试武汉的日出日落时间
    latitude = 30.5928
    longitude = 114.3055
    test_date = datetime.date(2024, 8, 4)
    
    sunrise, sunset = get_sunrise_sunset_hours(latitude, longitude, test_date)
    print(f"日期: {test_date.year}年{test_date.month}月{test_date.day}日")
    print(f"标准时间日出小时: {sunrise}")
    print(f"标准时间日落小时: {sunset}")
