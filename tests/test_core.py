"""测试核心计算逻辑"""

from datetime import date
from holiday_countdown.core import calculate_days_until, get_encouragement_message


def test_calculate_days_until():
    """测试计算天数"""
    current = date(2026, 3, 1)
    target = date(2026, 4, 5)
    days = calculate_days_until(current, target)
    assert days == 35


def test_get_encouragement_message():
    """测试获取鼓励文案"""
    msg = get_encouragement_message(2)
    assert "马上" in msg or "坚持" in msg

    msg = get_encouragement_message(10)
    assert len(msg) > 0
