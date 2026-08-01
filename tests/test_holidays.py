"""测试节假日数据管理"""

from datetime import date
import pytest
from holiday_countdown.holidays import HolidayManager


def test_load_cn_holidays():
    manager = HolidayManager("cn")
    holidays = manager.get_holidays()
    assert len(holidays) > 0
    assert all("name" in h and "date" in h for h in holidays)


def test_get_next_holiday_normal():
    """正常情况：年中查询"""
    manager = HolidayManager("cn")
    next_h = manager.get_next_holiday(date(2026, 3, 1))
    assert next_h["name"] == "清明节"
    assert next_h["date"] == "2026-04-05"


def test_get_next_holiday_year_end_crossover():
    """年末自动跨年到下一年第一个假期"""
    manager = HolidayManager("cn")
    next_h = manager.get_next_holiday(date(2026, 12, 1))
    assert next_h["date"].startswith("2027")
    assert next_h["name"] == "元旦"


def test_get_next_holiday_today_is_holiday():
    """今天就是假期，返回今天"""
    manager = HolidayManager("cn")
    next_h = manager.get_next_holiday(date(2026, 4, 5))
    assert next_h["date"] == "2026-04-05"


def test_get_upcoming_holidays():
    """获取未来 N 个假期"""
    manager = HolidayManager("cn")
    upcoming = manager.get_upcoming_holidays(date(2026, 3, 1), count=3)
    assert len(upcoming) == 3
    assert upcoming[0]["name"] == "清明节"
    assert upcoming[1]["name"] == "劳动节"
    assert upcoming[2]["name"] == "端午节"


def test_invalid_region():
    """不支持的地区抛出 ValueError"""
    with pytest.raises(ValueError, match="不支持的地区"):
        HolidayManager("mars")


def test_get_previous_holiday_end_normal():
    """正常情况：返回距今最近的假期结束日"""
    manager = HolidayManager("cn")
    # 2026-04-05 清明节 duration=3, 结束日 2026-04-07
    # 查询 2026-05-01 劳动节当天，上一个结束日应为清明节 2026-04-07
    result = manager.get_previous_holiday_end(date(2026, 5, 1))
    assert result == date(2026, 4, 7)


def test_get_previous_holiday_end_uses_prev_year():
    """年初查询时，应找到上一年最后一个假期的结束日"""
    manager = HolidayManager("cn")
    # 2026-01-02，上一年最后一个假期是 2025 春节 duration=7，date=2025-01-28，结束日=2025-02-03
    # 但 2026-01-01 元旦 duration=3，结束日=2026-01-03
    # 2026-01-02 在元旦期间内，h_end < current_date 不成立（2026-01-03 >= 2026-01-02）
    # 所以应往上一年找，2025 最后假期: 国庆中秋 date=2025-10-01 duration=8 结束日=2025-10-08
    result = manager.get_previous_holiday_end(date(2026, 1, 2))
    assert result == date(2025, 10, 8)


def test_get_previous_holiday_end_is_day_after_holiday():
    """假期最后一天当天不算"已结束"（严格小于）"""
    manager = HolidayManager("cn")
    # 清明节 2026-04-05 duration=3, 结束日 2026-04-07
    # 查询 2026-04-07（假期最后一天），该天 h_end == current_date，不满足 h_end < current_date
    # 所以不应返回清明节结束日，而是返回上一个假期（春节 2026-02-17 duration=7 结束日=2026-02-23）
    result = manager.get_previous_holiday_end(date(2026, 4, 7))
    assert result == date(2026, 2, 23)
