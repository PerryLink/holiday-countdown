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
