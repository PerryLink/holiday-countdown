"""节假日数据管理模块"""

import json
from datetime import date, datetime
from importlib import resources
from typing import List, Dict, Optional


SUPPORTED_REGIONS = {"cn", "international"}


class HolidayManager:
    """节假日管理器，支持多年数据和年末自动跨年"""

    def __init__(self, region: str = "cn"):
        if region not in SUPPORTED_REGIONS:
            raise ValueError(f"不支持的地区: {region}。支持的地区: {', '.join(SUPPORTED_REGIONS)}")
        self.region = region
        self._data = self._load_data()

    def _load_data(self) -> Dict:
        """用 importlib.resources 加载包内 JSON 数据"""
        package = resources.files("holiday_countdown.data")
        file_ref = package.joinpath(f"{self.region}.json")
        text = file_ref.read_text(encoding="utf-8")
        return json.loads(text)

    def get_holidays(self) -> List[Dict]:
        """获取当前年份所有节假日（按日期升序）"""
        year = str(date.today().year)
        holidays = self._data["holidays"].get(year, [])
        return sorted(holidays, key=lambda h: h["date"])

    def get_next_holiday(self, current_date: date) -> Optional[Dict]:
        """
        获取下一个节假日。
        若当年已无节日，自动返回下一年第一个节日。
        """
        year = current_date.year
        for y in [year, year + 1]:
            year_holidays = self._data["holidays"].get(str(y), [])
            sorted_holidays = sorted(year_holidays, key=lambda h: h["date"])
            for holiday in sorted_holidays:
                holiday_date = datetime.strptime(holiday["date"], "%Y-%m-%d").date()
                if holiday_date >= current_date:
                    return holiday
        return None

    def get_upcoming_holidays(self, current_date: date, count: int = 5) -> List[Dict]:
        """获取未来 count 个节假日（跨年支持）"""
        results = []
        year = current_date.year
        for y in [year, year + 1]:
            year_holidays = self._data["holidays"].get(str(y), [])
            sorted_holidays = sorted(year_holidays, key=lambda h: h["date"])
            for holiday in sorted_holidays:
                holiday_date = datetime.strptime(holiday["date"], "%Y-%m-%d").date()
                if holiday_date >= current_date:
                    results.append(holiday)
                    if len(results) >= count:
                        return results
        return results

    def get_previous_holiday_end(self, current_date: date) -> Optional[date]:
        """获取上一个假期的结束日（用于进度条计算）"""
        candidates = []
        year = current_date.year
        for y in [year - 1, year]:
            year_holidays = self._data["holidays"].get(str(y), [])
            for h in year_holidays:
                h_start = datetime.strptime(h["date"], "%Y-%m-%d").date()
                h_end = date.fromordinal(h_start.toordinal() + h["duration"] - 1)
                if h_end < current_date:
                    candidates.append(h_end)
        return max(candidates) if candidates else None
