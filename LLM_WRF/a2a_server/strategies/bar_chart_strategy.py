from WRF_Python.Chart_vision import bar_vertical_lcz, bar_vertical_scenario
from .base import ChartDrawingStrategy

class BarChartStrategy(ChartDrawingStrategy):
    def draw(self, params):
        variable = params.get("variable")
        unit = params.get("unit")
        
        chart_type = params.get("chart_type", "").lower()
        
        if chart_type in ["draw_scenario_daynight_bar_lcz", "bar_lcz", "bar_vertical_lcz", "lcz_bar"]:
            # 绘制LCZ类型的柱状图
            scenario_index = params.get("scenario_index", 0)
            periods = params.get("periods", ["Diurnal", "Nocturnal", "Daily"])
            ymin = params.get("ymin", None)
            ymax = params.get("ymax", None)
            bar_vertical_lcz.draw_scenario_daynight_bar_lcz(scenario_index, variable, unit, periods, ymin, ymax)
            return "LCZ柱状图"
            
        elif chart_type in ["draw_multi_scenario_bar", "bar_multi_scenario", "multi_scenario_bar"]:
            # 绘制多个情景的柱状图
            scenario_indices = params.get("scenario_indices", [0, 1, 2])
            period = params.get("period", "Daily")
            ymin = params.get("ymin", None)
            ymax = params.get("ymax", None)
            bar_vertical_lcz.draw_multi_scenario_bar(scenario_indices, variable, unit, period, ymin, ymax)
            return "多情景柱状图"
        
        elif chart_type in ["draw_multi_difference_bar", "bar_multi_difference", "multi_difference_bar"]:
            # 绘制多个情景间差值的柱状图
            scenario_pairs = params.get("scenario_pairs", [(1, 0)])
            dn = params.get("dn", "Diurnal")
            ymin = params.get("ymin", None)
            ymax = params.get("ymax", None)
            bar_vertical_lcz.draw_multi_difference_bar(scenario_pairs, variable, unit, dn, ymin, ymax)
            return "多情景差值柱状图"
            
        elif chart_type in ["draw_scenario_daynight_bars", "bar_scenario_daynight", "scenario_daynight_bar"]:
            # 绘制情景的日夜对比柱状图
            scenario_indices = params.get("scenario_indices", [0])
            ymin = params.get("ymin", None)
            ymax = params.get("ymax", None)
            bar_vertical_scenario.draw_scenario_daynight_bars(scenario_indices, variable, unit, ymin, ymax)
            return "情景日夜对比柱状图"
            
        elif chart_type in ["draw_scenario_difference_bars", "bar_scenario_difference", "scenario_difference_bar"]:
            # 绘制情景差值柱状图
            scenario_pairs = params.get("scenario_pairs", [(1, 0)])
            ymin = params.get("ymin", None)
            ymax = params.get("ymax", None)
            bar_vertical_scenario.draw_scenario_difference_bars(scenario_pairs, variable, unit, ymin, ymax)
            return "情景差值柱状图"
            
        else:
            raise ValueError(f"当前策略暂不支持该类型的柱状图: '{chart_type}'")