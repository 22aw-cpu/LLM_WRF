def process_dict(original_dict):
    processed = {}
    for key, value in original_dict.items():
        new_key = int(key - 30)
        processed[new_key] = value
    return processed


def sort_dict_by_value_desc(original_dict):
    # 使用 sorted 排序，key=lambda item: item[1] 表示根据值排序
    # reverse=True 表示降序排列
    sorted_items = sorted(original_dict.items(), key=lambda item: item[1], reverse=True)

    # 构造新的有序字典（Python 3.7+ 字典默认保持插入顺序）
    sorted_dict = {key: value for key, value in sorted_items}

    return sorted_dict

