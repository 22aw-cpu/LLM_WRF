from .line_chart_strategy import LineChartStrategy
from .bar_chart_strategy import BarChartStrategy
from .horizontal_bar_chart_strategy import HorizontalBarChartStrategy

class ChartDrawingStrategyFactory:
    @staticmethod
    def get_strategy(chart_type):
        chart_type_lower = chart_type.lower()
        
        # 根据图表类型选择相应的策略
        if any(keyword in chart_type_lower for keyword in ["line", "timeseries", "point"]):
            return LineChartStrategy()
            
        elif any(keyword in chart_type_lower for keyword in ["bar", "column"]):
            # 检查是否是横向柱状图
            if any(keyword in chart_type_lower for keyword in ["horizontal", "ctl", "difference_daynight"]):
                return HorizontalBarChartStrategy()
            else:
                return BarChartStrategy()
            
        else:
            return None