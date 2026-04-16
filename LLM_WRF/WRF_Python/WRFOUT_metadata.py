from netCDF4 import Dataset
import os
import json
from config.config import Config

def get_wrf_metadata(scenario_index=0, save_to_json=False):
    """
    读取 WRF 输出文件的变量元数据，并以 JSON 格式返回。
    :param scenario_index: 情景索引，从配置的wrf_scenarios列表中选择对应情景
    :param save_to_json: 是否将结果保存为 JSON 文件，默认为 False
    :return: 包含变量信息的字典列表
    """
    # 1. 从配置中获取基础路径和情景列表
    conf = Config()
    base_path = conf.wrf_data_path
    scenarios = conf.wrf_scenarios

    # 2. 根据情景索引获取情景名称
    if scenario_index < 0 or scenario_index >= len(scenarios):
        return {
            "status": "error",
            "message": f"情景索引 {scenario_index} 超出范围 (0-{len(scenarios)-1})"
        }

    scenario_name = scenarios[scenario_index]
    scenario_path = os.path.join(base_path, scenario_name)

    # 3. 自动选择文件夹下的第一个文件
    files = [f for f in os.listdir(scenario_path) if f.startswith("wrfout_")]
    if not files:
        return {
            "status": "error",
            "message": f"情景文件夹 {scenario_path} 下没有找到 wrfout 文件"
        }
    filename = files[0]

    file_path = os.path.join(scenario_path, filename)

    try:
        # 4. 打开 NetCDF 文件
        dataset = Dataset(file_path, 'r')

        variables_info = []
        variables_info_detail = []

        # 5. 提取每个变量的关键信息
        for variable_name in dataset.variables.keys():
            var = dataset.variables[variable_name]

            # 获取维度信息
            dimensions = list(var.dimensions)
            num_dims = len(dimensions)
            # 完整模式：提取所有信息
            info_detail = {
                "name": variable_name,
                "units": getattr(var, 'units', 'N/A'),
                "description": getattr(var, 'description', 'N/A'),
                "memory_order": getattr(var, 'MemoryOrder', 'N/A'),
                "dimensions": list(var.dimensions),
                "shape": list(var.shape)
            }
            variables_info_detail.append(info_detail)

            # 轻量模式：只提取变量名和简要描述
            if num_dims>=3:
                info_abstract = {
                    "变量": variable_name,
                    "说明": getattr(var, 'description', 'N/A')[:100]  # 限制描述长度
                }

                variables_info.append(info_abstract)

        dataset.close()

        # 6. 构建返回的结构化数据
        result = {
            "status": "success",
            "file": filename,
            "scenario": scenario_name,
            "total_variables": len(variables_info),
            "variables": variables_info
        }

        # 7. 如果需要，保存为 JSON 文件
        if save_to_json:
            json_filename = f"{scenario_name}_metadata.json"
            json_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "output", json_filename)
            os.makedirs(os.path.dirname(json_path), exist_ok=True)
            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
            print(f"✓ 元数据已保存到: {json_path}")

        return result, variables_info_detail

    except Exception as e:
        return {
            "status": "error",
            "message": f"无法读取文件 {file_path}: {str(e)}"
        }

# 用于本地测试
if __name__ == "__main__":
    result, variables_info_detail = get_wrf_metadata(scenario_index=0)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    # print(json.dumps(variables_info_detail, indent=2, ensure_ascii=False))

