from WRF_Python.Chart_vision import bar_CTL_divia, bar_difference_daynight
from .base import ChartDrawingStrategy

class HorizontalBarChartStrategy(ChartDrawingStrategy):
    def draw(self, params):
        variable = params.get("variable")
        unit = params.get("unit")
        
        chart_type = params.get("chart_type", "").lower()
        #可能需要修改chart_type
        if chart_type in ["plot_ctl_bar_chart", "bar_ctl_divia", "ctl_divia_bar", "horizontal_bar_ctl"]:
            # 绘制CTL情景的日夜差值横向柱状图
            scenario_index = params.get("scenario_index", 0)
            bar_CTL_divia.plot_ctl_bar_chart(scenario_index, variable, unit)
            return "CTL情景日夜差值横向柱状图"
        elif chart_type in ["plot_scenario_difference_bar_chart", "bar_difference_daynight", "difference_daynight_bar", "horizontal_bar_difference"]:
            # 绘制两个情景之间的日夜差值横向柱状图
            baseline_index = params.get("baseline_index", 0)
            scenario_index = params.get("scenario_index", 1)
            bar_difference_daynight.plot_scenario_difference_bar_chart(baseline_index, scenario_index, variable, unit)
            return "情景差值横向柱状图"
            
        else:
            raise ValueError(f"当前策略暂不支持该类型的横向柱状图: '{chart_type}'")