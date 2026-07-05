# holiday-countdown Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 将半成品 CLI 项目补全为可发布到 PyPI 的完整工具，含数据迁移、视觉升级、CI/CD 和 README。

**Architecture:** 数据从项目根目录的 `data/holidays/` 迁移至包内 `src/holiday_countdown/data/`，用 `importlib.resources` 读取，支持多年数据和年末自动跨年。Rich 终端渲染升级为含进度条的视觉面板。

**Tech Stack:** Python 3.9+, click 8.x, rich 13.x, pytest, poetry, GitHub Actions

---

## Task 1: 迁移节假日数据至包内，升级为多年格式

**Files:**
- Create: `src/holiday_countdown/data/__init__.py`
- Create: `src/holiday_countdown/data/cn.json`
- Create: `src/holiday_countdown/data/international.json`
- Delete (手动): `data/holidays/cn.json` 和 `data/holidays/international.json`（任务末尾）

**Step 1: 创建 data 子包标记文件**

```bash
touch src/holiday_countdown/data/__init__.py
```

内容为空文件即可（让 importlib.resources 能找到该目录）。

**Step 2: 创建新版 cn.json（多年格式）**

写入 `src/holiday_countdown/data/cn.json`：

```json
{
  "region": "cn",
  "name": "中国大陆",
  "holidays": {
    "2025": [
      {"name": "元旦",   "date": "2025-01-01", "duration": 3, "type": "legal"},
      {"name": "春节",   "date": "2025-01-28", "duration": 7, "type": "legal"},
      {"name": "清明节", "date": "2025-04-05", "duration": 3, "type": "legal"},
      {"name": "劳动节", "date": "2025-05-01", "duration": 5, "type": "legal"},
      {"name": "端午节", "date": "2025-05-31", "duration": 3, "type": "legal"},
      {"name": "国庆节", "date": "2025-10-01", "duration": 7, "type": "legal"},
      {"name": "中秋节", "date": "2025-10-06", "duration": 3, "type": "legal"}
    ],
    "2026": [
      {"name": "元旦",     "date": "2026-01-01", "duration": 3, "type": "legal"},
      {"name": "春节",     "date": "2026-02-17", "duration": 7, "type": "legal"},
      {"name": "清明节",   "date": "2026-04-05", "duration": 3, "type": "legal"},
      {"name": "劳动节",   "date": "2026-05-01", "duration": 5, "type": "legal"},
      {"name": "端午节",   "date": "2026-06-25", "duration": 3, "type": "legal"},
      {"name": "国庆中秋", "date": "2026-10-01", "duration": 8, "type": "legal"}
    ],
    "2027": [
      {"name": "元旦",   "date": "2027-01-01", "duration": 3, "type": "legal"},
      {"name": "春节",   "date": "2027-02-06", "duration": 7, "type": "legal"},
      {"name": "清明节", "date": "2027-04-05", "duration": 3, "type": "legal"},
      {"name": "劳动节", "date": "2027-05-01", "duration": 5, "type": "legal"},
      {"name": "端午节", "date": "2027-06-15", "duration": 3, "type": "legal"},
      {"name": "中秋节", "date": "2027-09-23", "duration": 3, "type": "legal"},
      {"name": "国庆节", "date": "2027-10-01", "duration": 7, "type": "legal"}
    ]
  }
}
```

**Step 3: 创建新版 international.json（多年格式）**

写入 `src/holiday_countdown/data/international.json`：

```json
{
  "region": "international",
  "name": "国际通用",
  "holidays": {
    "2025": [
      {"name": "New Year",  "date": "2025-01-01", "duration": 1, "type": "legal"},
      {"name": "Christmas", "date": "2025-12-25", "duration": 1, "type": "legal"}
    ],
    "2026": [
      {"name": "New Year",  "date": "2026-01-01", "duration": 1, "type": "legal"},
      {"name": "Christmas", "date": "2026-12-25", "duration": 1, "type": "legal"}
    ],
    "2027": [
      {"name": "New Year",  "date": "2027-01-01", "duration": 1, "type": "legal"},
      {"name": "Christmas", "date": "2027-12-25", "duration": 1, "type": "legal"}
    ]
  }
}
```

**Step 4: 删除旧数据目录**

```bash
git rm -r data/
```

**Step 5: 更新 pyproject.toml，声明 package-data**

打开 `pyproject.toml`，在 `[tool.poetry]` 部分修改 packages 配置，并添加 `include` 字段：

将原来的：
```toml
packages = [{include = "holiday_countdown", from = "src"}]
```

替换为：
```toml
packages = [{include = "holiday_countdown", from = "src"}]

[tool.poetry.dev-dependencies]

[tool.poetry.group.dev.dependencies]
pytest = "^8.0.0"
pytest-cov = "^5.0.0"
```

同时在 `[tool.poetry]` 下添加：
```toml
include = [
    {path = "src/holiday_countdown/data/*.json", format = ["sdist", "wheel"]}
]
```

**Step 6: 验证文件结构**

```bash
ls src/holiday_countdown/data/
```
预期输出：`__init__.py  cn.json  international.json`

**Step 7: Commit**

```bash
git add src/holiday_countdown/data/ pyproject.toml
git commit -m "feat: migrate holiday data into package with multi-year support"
```

---

## Task 2: 重写 HolidayManager 使用 importlib.resources

**Files:**
- Modify: `src/holiday_countdown/holidays.py`
- Modify: `tests/test_holidays.py`

**Step 1: 写失败测试**

替换 `tests/test_holidays.py` 为：

```python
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
```

**Step 2: 运行测试确认失败**

```bash
cd D:\100project\94-holiday-countdown
poetry run pytest tests/test_holidays.py -v
```

预期：大部分 FAIL，因为 HolidayManager 还不支持新格式。

**Step 3: 重写 holidays.py**

完整替换 `src/holiday_countdown/holidays.py`：

```python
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
        year = current_date.year
        candidates = []
        for y in [year - 1, year]:
            year_holidays = self._data["holidays"].get(str(y), [])
            for h in year_holidays:
                h_start = datetime.strptime(h["date"], "%Y-%m-%d").date()
                h_end_days = h_start.toordinal() + h["duration"] - 1
                from datetime import date as dt
                h_end = dt.fromordinal(h_end_days)
                if h_end < current_date:
                    candidates.append(h_end)
        return max(candidates) if candidates else None
```

**Step 4: 运行测试确认通过**

```bash
poetry run pytest tests/test_holidays.py -v
```

预期：全部 PASS。

**Step 5: Commit**

```bash
git add src/holiday_countdown/holidays.py tests/test_holidays.py
git commit -m "feat: rewrite HolidayManager with importlib.resources and multi-year support"
```

---

## Task 3: 升级 core.py，添加进度条计算

**Files:**
- Modify: `src/holiday_countdown/core.py`
- Modify: `tests/test_core.py`

**Step 1: 补充失败测试**

替换 `tests/test_core.py`：

```python
"""测试核心计算逻辑"""

from datetime import date
from holiday_countdown.core import (
    calculate_days_until,
    get_encouragement_message,
    get_message_color,
    calculate_progress,
)


def test_calculate_days_until_normal():
    current = date(2026, 3, 1)
    target = date(2026, 4, 5)
    assert calculate_days_until(current, target) == 35


def test_calculate_days_until_same_day():
    d = date(2026, 4, 5)
    assert calculate_days_until(d, d) == 0


def test_calculate_days_until_past():
    """目标在过去返回负数"""
    current = date(2026, 4, 6)
    target = date(2026, 4, 5)
    assert calculate_days_until(current, target) == -1


def test_get_encouragement_message_imminent():
    assert "马上" in get_encouragement_message(1) or "坚持" in get_encouragement_message(1)


def test_get_encouragement_message_close():
    msg = get_encouragement_message(5)
    assert len(msg) > 0


def test_get_encouragement_message_far():
    msg = get_encouragement_message(60)
    assert len(msg) > 0


def test_get_message_color():
    assert get_message_color(1) == "green"
    assert get_message_color(3) == "green"
    assert get_message_color(4) == "yellow"
    assert get_message_color(7) == "yellow"
    assert get_message_color(8) == "blue"
    assert get_message_color(30) == "blue"
    assert get_message_color(31) == "white"


def test_calculate_progress_midway():
    start = date(2026, 1, 1)
    end = date(2026, 4, 1)
    today = date(2026, 2, 14)
    progress = calculate_progress(start, end, today)
    assert 0.0 < progress < 1.0


def test_calculate_progress_at_start():
    d = date(2026, 1, 1)
    assert calculate_progress(d, date(2026, 4, 1), d) == 0.0


def test_calculate_progress_at_end():
    end = date(2026, 4, 1)
    assert calculate_progress(date(2026, 1, 1), end, end) == 1.0


def test_calculate_progress_no_span():
    """起止日相同时返回 0.0，不崩溃"""
    d = date(2026, 1, 1)
    assert calculate_progress(d, d, d) == 0.0
```

**Step 2: 运行测试确认失败**

```bash
poetry run pytest tests/test_core.py -v
```

预期：`calculate_progress` 相关测试 FAIL（函数不存在）。

**Step 3: 更新 core.py**

完整替换 `src/holiday_countdown/core.py`：

```python
"""核心计算逻辑模块"""

from datetime import date


def calculate_days_until(current_date: date, target_date: date) -> int:
    """计算距离目标日期的天数（正数=未来，0=今天，负数=已过）"""
    return (target_date - current_date).days


def get_encouragement_message(days: int) -> str:
    """根据天数返回鼓励文案"""
    if days <= 0:
        return "🎉 就是今天！好好享受！"
    elif days <= 3:
        return "💪 马上就到了！坚持住！"
    elif days <= 7:
        return "🎯 就快了！再忍忍！"
    elif days <= 30:
        return "⏰ 还有一段时间，加油！"
    else:
        return "🌟 路还很长，慢慢来..."


def get_message_color(days: int) -> str:
    """根据天数返回 Rich 颜色名称"""
    if days <= 3:
        return "green"
    elif days <= 7:
        return "yellow"
    elif days <= 30:
        return "blue"
    else:
        return "white"


def calculate_progress(start: date, end: date, today: date) -> float:
    """
    计算从 start 到 end 的进度（0.0~1.0）。
    用于渲染进度条：前一个假期结束 → 下一个假期开始。
    """
    total = (end - start).days
    if total <= 0:
        return 0.0
    elapsed = (today - start).days
    return max(0.0, min(1.0, elapsed / total))
```

**Step 4: 运行测试确认全部通过**

```bash
poetry run pytest tests/test_core.py -v
```

预期：全部 PASS。

**Step 5: Commit**

```bash
git add src/holiday_countdown/core.py tests/test_core.py
git commit -m "feat: add calculate_progress to core, improve color and message thresholds"
```

---

## Task 4: 升级 display.py（视觉爽点）

**Files:**
- Modify: `src/holiday_countdown/display.py`

> 注意：display.py 的渲染效果靠肉眼验证，不写单元测试（Rich 渲染不适合断言）。

**Step 1: 完整替换 display.py**

```python
"""终端显示模块 - 视觉爽点实现"""

from datetime import date, datetime
from typing import List, Dict, Optional

from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, BarColumn, TextColumn
from rich.table import Table
from rich.text import Text
from rich import box

console = Console()


def display_next_holiday(
    holiday: Dict,
    days: int,
    color: str,
    message: str,
    progress: float = 0.0,
    prev_holiday_name: str = "年初",
):
    """展示下一个假期的倒数面板（核心爽点）"""
    holiday_date = holiday["date"]
    holiday_name = holiday["name"]
    duration = holiday.get("duration", 1)

    # 主标题行
    title_text = Text()
    title_text.append("🎉  距离  ", style="bold white")
    title_text.append(holiday_name, style=f"bold {color}")
    title_text.append("  还有", style="bold white")

    # 天数大字
    days_text = Text(f"  {days} 天  ", style=f"bold {color} on default", justify="center")

    # 进度条文字
    filled = int(progress * 20)
    bar = "█" * filled + "░" * (20 - filled)
    pct = int(progress * 100)
    progress_line = Text()
    progress_line.append(f"   {bar}  {pct}%\n", style=color)
    progress_line.append(f"   {prev_holiday_name} ", style="dim")
    progress_line.append("──────────────────→ ", style="dim")
    progress_line.append(holiday_name, style=f"bold {color}")

    content = Text()
    content.append("\n")
    content.append_text(title_text)
    content.append("\n\n")
    content.append_text(days_text)
    content.append("\n\n")
    content.append_text(progress_line)
    content.append(f"\n\n   {message}\n", style=f"bold {color}")

    panel = Panel(
        content,
        border_style=color,
        expand=False,
        padding=(0, 2),
    )
    console.print(panel)
    console.print(
        f"  假期时长：[bold]{duration}天[/bold]  ·  开始日期：[bold]{holiday_date}[/bold]\n",
        style="dim",
    )


def display_holiday_list(holidays: List[Dict], current_date: date):
    """展示即将到来的假期列表"""
    year = current_date.year
    console.print(f"\n📅 [bold]{year}年剩余假期[/bold]\n")

    table = Table(
        show_header=True,
        header_style="bold magenta",
        box=box.ROUNDED,
        border_style="dim",
    )
    table.add_column("节日名称", style="cyan", min_width=10)
    table.add_column("日期", style="green", min_width=12)
    table.add_column("假期时长", justify="right", style="yellow", min_width=8)
    table.add_column("距今", justify="right", style="blue", min_width=8)

    for holiday in holidays:
        holiday_date = datetime.strptime(holiday["date"], "%Y-%m-%d").date()
        if holiday_date >= current_date:
            days_until = (holiday_date - current_date).days
            label = "今天！" if days_until == 0 else f"{days_until}天后"
            table.add_row(
                holiday["name"],
                holiday["date"],
                f"{holiday['duration']}天",
                label,
            )

    console.print(table)
    console.print()
```

**Step 2: 手动验证输出**

临时运行（需要先完成 Task 1-3）：
```bash
poetry run holiday-countdown
```

预期看到带进度条的彩色面板。

**Step 3: Commit**

```bash
git add src/holiday_countdown/display.py
git commit -m "feat: upgrade display with progress bar and visual panel"
```

---

## Task 5: 升级 cli.py（接入新接口）

**Files:**
- Modify: `src/holiday_countdown/cli.py`
- Create: `tests/test_cli.py`

**Step 1: 写 CLI 集成测试**

创建 `tests/test_cli.py`：

```python
"""CLI 集成测试"""

from click.testing import CliRunner
from holiday_countdown.cli import main


def test_default_shows_next_holiday():
    runner = CliRunner()
    result = runner.invoke(main, [])
    assert result.exit_code == 0
    assert "天" in result.output


def test_list_shows_table():
    runner = CliRunner()
    result = runner.invoke(main, ["--list"])
    assert result.exit_code == 0
    assert "节日名称" in result.output or "假期" in result.output


def test_version():
    runner = CliRunner()
    result = runner.invoke(main, ["--version"])
    assert result.exit_code == 0
    assert "0.1.0" in result.output


def test_region_international():
    runner = CliRunner()
    result = runner.invoke(main, ["--region", "international"])
    assert result.exit_code == 0
    assert "天" in result.output


def test_invalid_region_shows_error():
    runner = CliRunner()
    result = runner.invoke(main, ["--region", "mars"])
    assert result.exit_code != 0 or "错误" in result.output
```

**Step 2: 运行测试确认失败**

```bash
poetry run pytest tests/test_cli.py -v
```

预期：`test_version` FAIL（因为 cli 还没有 `--version`），其他可能通过或失败。

**Step 3: 更新 cli.py**

完整替换 `src/holiday_countdown/cli.py`：

```python
"""命令行接口模块"""

from datetime import date, datetime

import click
from rich.console import Console

from holiday_countdown import __version__
from holiday_countdown.core import (
    calculate_days_until,
    calculate_progress,
    get_encouragement_message,
    get_message_color,
)
from holiday_countdown.display import display_next_holiday, display_holiday_list
from holiday_countdown.holidays import HolidayManager

err_console = Console(stderr=True)


@click.command()
@click.version_option(version=__version__, prog_name="holiday-countdown")
@click.option("--region", default="cn", show_default=True, help="地区代码 (cn, international)")
@click.option("--list", "show_list", is_flag=True, help="显示本年剩余所有假期")
def main(region: str, show_list: bool):
    """🎄 holiday-countdown — 打工人倒数神器，距离下一个法定假期还有几天？"""
    try:
        manager = HolidayManager(region)
        today = date.today()

        if show_list:
            holidays = manager.get_upcoming_holidays(today, count=20)
            display_holiday_list(holidays, today)
            return

        next_holiday = manager.get_next_holiday(today)
        if next_holiday is None:
            click.echo("😢 暂无假期数据，请等待更新...")
            return

        holiday_date = datetime.strptime(next_holiday["date"], "%Y-%m-%d").date()
        days = calculate_days_until(today, holiday_date)
        color = get_message_color(days)
        message = get_encouragement_message(days)

        # 进度条：上一个假期结束日 → 下一个假期开始日
        prev_end = manager.get_previous_holiday_end(today)
        progress = calculate_progress(prev_end or date(today.year, 1, 1), holiday_date, today)

        # 上一个假期名称（用于进度条标注）
        prev_holiday_name = "年初"
        if prev_end:
            prev_hols = manager.get_upcoming_holidays(date(today.year - 1, 1, 1), count=50)
            for h in reversed(prev_hols):
                h_date = datetime.strptime(h["date"], "%Y-%m-%d").date()
                h_end = date.fromordinal(h_date.toordinal() + h.get("duration", 1) - 1)
                if h_end == prev_end:
                    prev_holiday_name = h["name"]
                    break

        display_next_holiday(next_holiday, days, color, message, progress, prev_holiday_name)

    except ValueError as e:
        err_console.print(f"❌ 错误: {e}", style="bold red")
        raise SystemExit(1)
    except Exception as e:
        err_console.print(f"❌ 发生错误: {e}", style="bold red")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
```

**Step 4: 运行测试确认通过**

```bash
poetry run pytest tests/test_cli.py -v
```

预期：全部 PASS。

**Step 5: 运行所有测试**

```bash
poetry run pytest -v
```

预期：全部 PASS。

**Step 6: Commit**

```bash
git add src/holiday_countdown/cli.py tests/test_cli.py
git commit -m "feat: upgrade CLI with --version, progress bar, and improved error handling"
```

---

## Task 6: 添加 .gitignore 和 LICENSE

**Files:**
- Create: `.gitignore`
- Create: `LICENSE`

**Step 1: 创建 .gitignore**

写入 `.gitignore`：

```
# Python
__pycache__/
*.py[cod]
*.pyo
*.pyd
.Python
*.egg
*.egg-info/
dist/
build/
eggs/
wheels/
.eggs/
lib/
lib64/
parts/
sdist/
var/
*.manifest
*.spec
pip-log.txt
pip-delete-this-directory.txt

# Virtual environments
.env
.venv
env/
venv/
ENV/

# Poetry
.poetry/

# pytest
.pytest_cache/
.coverage
htmlcov/
.tox/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db
```

**Step 2: 创建 LICENSE（MIT）**

写入 `LICENSE`：

```
MIT License

Copyright (c) 2026 holiday-countdown contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

**Step 3: Commit**

```bash
git add .gitignore LICENSE
git commit -m "chore: add .gitignore and MIT license"
```

---

## Task 7: 编写 README.md

**Files:**
- Create: `README.md`

**Step 1: 写入 README.md**

```markdown
# 🎄 holiday-countdown

> 打工人倒数神器 — 距离下一个法定假期还有几天？

[![PyPI version](https://badge.fury.io/py/holiday-countdown.svg)](https://pypi.org/project/holiday-countdown/)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

<!-- TODO: 录制终端 GIF 后替换下方链接 -->
<!-- ![Demo](docs/demo.gif) -->

```
╭─────────────────────────────────────────────────────╮
│                                                     │
│   🎉  距离  劳动节  还有                            │
│                                                     │
│               57 天                                 │
│                                                     │
│   ██████████░░░░░░░░░░░░░░░░░░  31%                 │
│   清明节 ──────────────────→ 劳动节                 │
│                                                     │
│   ⏰  还有一段时间，加油！                          │
│                                                     │
╰─────────────────────────────────────────────────────╯
  假期时长：5天  ·  开始日期：2026-05-01
```

## 安装

```bash
pip install holiday-countdown
```

## 使用

```bash
# 查看距离下一个假期还有多少天
holiday-countdown

# 查看本年剩余所有假期
holiday-countdown --list

# 国际通用假期
holiday-countdown --region international

# 查看版本
holiday-countdown --version
```

## 支持地区

| 地区代码 | 说明 |
|---------|------|
| `cn`（默认）| 🇨🇳 中国大陆法定节假日 |
| `international` | 🌍 国际通用节假日（元旦、圣诞） |

## 数据范围

当前内置 2025-2027 年节假日数据，年末自动跨年到下一年。

## 贡献

欢迎提 PR：
- 补充更多年份数据（修改 `src/holiday_countdown/data/*.json`）
- 新增地区支持
- 改进视觉效果

## License

[MIT](LICENSE)
```

**Step 2: Commit**

```bash
git add README.md
git commit -m "docs: add README with usage examples and feature showcase"
```

---

## Task 8: 添加 GitHub Actions CI/CD

**Files:**
- Create: `.github/workflows/test.yml`
- Create: `.github/workflows/publish.yml`

**Step 1: 创建 .github/workflows/ 目录**

```bash
mkdir -p .github/workflows
```

**Step 2: 写入 test.yml**

```yaml
name: Tests

on:
  push:
    branches: ["**"]
  pull_request:
    branches: ["**"]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.9", "3.10", "3.11"]

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}

      - name: Install Poetry
        uses: snok/install-poetry@v1
        with:
          version: latest
          virtualenvs-create: true
          virtualenvs-in-project: true

      - name: Install dependencies
        run: poetry install --no-interaction

      - name: Run tests with coverage
        run: poetry run pytest --cov=holiday_countdown --cov-report=term-missing -v

      - name: Check coverage >= 80%
        run: poetry run pytest --cov=holiday_countdown --cov-fail-under=80
```

**Step 3: 写入 publish.yml**

```yaml
name: Publish to PyPI

on:
  push:
    tags:
      - "v*"

jobs:
  publish:
    runs-on: ubuntu-latest
    environment: pypi

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install Poetry
        uses: snok/install-poetry@v1
        with:
          version: latest

      - name: Build package
        run: poetry build

      - name: Publish to PyPI
        env:
          POETRY_PYPI_TOKEN_PYPI: ${{ secrets.PYPI_TOKEN }}
        run: poetry publish
```

**Step 4: Commit**

```bash
git add .github/
git commit -m "ci: add GitHub Actions for testing and PyPI publishing"
```

---

## Task 9: 最终验证

**Step 1: 运行全量测试**

```bash
poetry run pytest -v --tb=short
```

预期：全部 PASS，无 FAIL 或 ERROR。

**Step 2: 手动运行 CLI 验证视觉效果**

```bash
poetry run holiday-countdown
poetry run holiday-countdown --list
poetry run holiday-countdown --version
poetry run holiday-countdown --region international
```

逐一检查输出是否符合预期。

**Step 3: 验证包结构**

```bash
poetry build
tar tzf dist/holiday_countdown-0.1.0.tar.gz | grep ".json"
```

预期：输出中包含 `src/holiday_countdown/data/cn.json` 和 `international.json`，确认数据被打入包内。

**Step 4: 最终 Commit**

```bash
git add -A
git status  # 确认没有遗漏文件
git commit -m "chore: final cleanup and verification"
```

---

## 完成标准

- [ ] `poetry run pytest` 全部通过，覆盖率 ≥ 80%
- [ ] `poetry run holiday-countdown` 输出彩色进度条面板
- [ ] `poetry run holiday-countdown --list` 输出 Rich 表格
- [ ] `poetry run holiday-countdown --version` 显示 `0.1.0`
- [ ] `poetry build` 后包内含 JSON 数据文件
- [ ] README.md 包含安装和使用说明
- [ ] `.github/workflows/` 含 `test.yml` 和 `publish.yml`
