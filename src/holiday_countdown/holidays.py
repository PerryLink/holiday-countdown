"""节假日数据管理模块"""

import json
from datetime import date, datetime
from pathlib import Path
from typing import List, Dict, Optional


class HolidayManager:
    """节假日管理器"""

    def __init__(self, region: str = "cn"):
        self.region = region
        self.holidays = self._load_holidays()

    def _load_holidays(self) -> List[Dict]:
        """加载节假日数据"""
        data_dir = Path(__file__).parent.parent.parent / "data" / "holidays"
        file_path = data_dir / f"{self.region}.json"

        if not file_path.exists():
            raise FileNotFoundError(f"Holiday data not found for region: {self.region}")

        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        return data["holidays"]

    def get_holidays(self) -> List[Dict]:
        """获取所有节假日"""
        return self.holidays

    def get_next_holiday(self, current_date: date) -> Optional[Dict]:
        """获取下一个节假日"""
        for holiday in self.holidays:
            holiday_date = datetime.strptime(holiday["date"], "%Y-%m-%d").date()
            if holiday_date >= current_date:
                return holiday
        return None
