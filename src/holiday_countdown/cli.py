"""命令行接口模块"""

import sys
from datetime import date, datetime

import click
from rich.console import Console
from rich.markup import escape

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
@click.option("--list", "show_list", is_flag=True, help="显示即将到来的假期列表")
def main(region: str, show_list: bool):
    """🎄 holiday-countdown — 打工人倒数神器，距离下一个法定假期还有几天？"""
    # On Windows the default console encoding may be GBK/CP936 which cannot
    # encode emoji.  Reconfigure stdout to UTF-8 when the stream supports it
    # (real file objects do; Click's CliRunner BytesIO wrapper does not).
    if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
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
        start = prev_end if prev_end else date(today.year, 1, 1)
        progress = calculate_progress(start, holiday_date, today)

        # 上一个假期名称（用于进度条标注）
        prev_holiday_name = _get_prev_holiday_name(manager, today, prev_end)

        display_next_holiday(next_holiday, days, color, message, progress, prev_holiday_name)

    except ValueError as e:
        err_console.print(f"❌ 错误: {escape(str(e))}", style="bold red")
        raise SystemExit(1)
    except Exception as e:
        err_console.print(f"❌ 发生错误: {escape(str(e))}", style="bold red")
        raise SystemExit(1)


def _get_prev_holiday_name(manager: HolidayManager, today: date, prev_end) -> str:
    """找出上一个假期的名称，用于进度条标注"""
    if prev_end is None:
        return "年初"
    year = today.year
    for y in [year - 1, year]:
        year_holidays = manager._data["holidays"].get(str(y), [])
        for h in year_holidays:
            h_start = datetime.strptime(h["date"], "%Y-%m-%d").date()
            h_end = date.fromordinal(h_start.toordinal() + h.get("duration", 1) - 1)
            if h_end == prev_end:
                return h["name"]
    return "年初"


if __name__ == "__main__":
    main()
