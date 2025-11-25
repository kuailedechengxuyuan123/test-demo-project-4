# test_user_registration.py
import pytest
from unittest.mock import patch
from user_registration import validate_age


def test_validate_age_with_mock():
    # 使用 patch 模拟 get_adult_age_limit 函数
    with patch("user_registration.get_adult_age_limit") as mock_get_limit:
        # 配置 Mock 的返回值（假设 API 返回 18）
        mock_get_limit.return_value = 18

        # 测试年龄验证逻辑
        is_valid, message = validate_age("20")
        assert is_valid is True
        assert message == "年龄验证通过"

        # 验证 Mock 函数被调用
        mock_get_limit.assert_called_once()


def test_validate_age_below_limit():
    with patch("user_registration.get_adult_age_limit") as mock_get_limit:
        mock_get_limit.return_value = 21  # 模拟 API 返回 21

        is_valid, message = validate_age("20")
        assert is_valid is False
        assert message == "年龄必须大于等于 21 岁"