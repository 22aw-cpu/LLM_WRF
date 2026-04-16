from WRF_Python.Chart_vision import line_chart, point_line_chart
from .base import ChartDrawingStrategy

class LineChartStrategy(ChartDrawingStrategy):
    def draw(self, params):
        variable = params.get("variable")
        unit = params.get("unit")
        
        chart_type = params.get("chart_type", "").lower()
        
        if chart_type in ["line_hours", "line", "timeseries", "plot_timeseries_line"]:
            scenario_index = params.get("scenario_index", 0)
            lcz_list = params.get("lcz_list", None)
            line_chart.line_hours(scenario_index, variable, unit, lcz_list)
            return "折线图"
            
        elif chart_type in ["line_hours_diff", "line_diff", "timeseries_diff", "plot_timeseries_line_diff"]:
            scenario_index1 = params.get("scenario_index1", 0)
            scenario_index2 = params.get("scenario_index2", 1)
            lcz_list = params.get("lcz_list", None)
            line_chart.line_hours_diff(scenario_index1, scenario_index2, variable, unit, lcz_list)
            return "差值折线图"
            
        elif chart_type in ["plot_point_hourly_line", "point_line", "point_timeseries", "plot_point_hourly_line"]:
            scenario_index = params.get("scenario_index", 0)
            points = params.get("points", [])
            point_line_chart.plot_point_hourly_line(scenario_index, variable, unit, points)
            return "经纬度点折线图"
            
        elif chart_type in ["plot_point_hourly_line_diff", "point_line_diff", "point_timeseries_diff", "plot_point_hourly_line_diff"]:
            scenario_index1 = params.get("scenario_index1", 0)
            scenario_index2 = params.get("scenario_index2", 1)
            points = params.get("points", [])
            point_line_chart.plot_point_hourly_line_diff(scenario_index1, scenario_index2, variable, unit, points)
            return "经纬度点差值折线图"
            
        else:
            raise ValueError(f"当前策略暂不支持该类型的折线图: '{chart_type}'")