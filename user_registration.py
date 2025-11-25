# user_registration.py
import requests


def get_adult_age_limit():
    # 调用外部 API 获取年龄限制（实际场景中可能不稳定）
    response = requests.get("https://api.example.com/adult-age")
    return response.json()["limit"]


def validate_age(age_str):
    if not age_str.strip():
        return False, "年龄为必填项"
    try:
        age = int(age_str)
    except ValueError:
        return False, "请输入有效的整数年龄"

    # 依赖外部函数获取年龄限制
    min_age = get_adult_age_limit()
    if age < min_age:
        return False, f"年龄必须大于等于 {min_age} 岁"
    return True, "年龄验证通过"