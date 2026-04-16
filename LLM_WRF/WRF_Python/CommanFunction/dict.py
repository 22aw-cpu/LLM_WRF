def get_lcz_min_max(lcz_dict):
    """
    输入：LCZ 小时平均值字典，格式 {lcz_type: [hour_0_avg, ..., hour_23_avg]}
    输出：返回一个新的字典 {lcz_type: {'min': min_value, 'max': max_value}}
    """
    lcz_min_max = {}

    for lcz_type, values in lcz_dict.items():
        if len(values) == 0:
            # 如果列表为空，跳过此键
            continue
        min_val = min(values)
        max_val = max(values)
        diff_val=max_val-min_val
        lcz_min_max[lcz_type] = {
            # 'min': round(min_val,2),
            # 'max': round(max_val,2),
            'difference':round(diff_val,2)
        }

    return lcz_min_max

