"""测试节假日数据管理"""

from datetime import date
from holiday_countdown.holidays import HolidayManager


def test_load_holidays():
    """测试加载节假日数据"""
    manager = HolidayManager("cn")
    holidays = manager.get_holidays()
    assert len(holidays) > 0
    assert holidays[0]["name"] == "元旦"


def test_get_next_holiday():
    """测试获取下一个节假日"""
    manager = HolidayManager("cn")
    next_holiday = manager.get_next_holiday(date(2026, 3, 1))
    assert next_holiday["name"] == "清明节"
