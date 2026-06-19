"""命令行接口模块"""

import click
from datetime import date
from holiday_countdown.holidays import HolidayManager
from holiday_countdown.core import calculate_days_until, get_encouragement_message, get_message_color
from holiday_countdown.display import display_next_holiday, display_holiday_list


@click.command()
@click.option("--region", default="cn", help="地区代码 (cn, international)")
@click.option("--list", "show_list", is_flag=True, help="显示所有即将到来的节假日")
def main(region: str, show_list: bool):
    """Holiday Countdown - 帮助打工人计算距离下一个法定节假日还有多少天"""
    try:
        manager = HolidayManager(region)
        current_date = date.today()

        if show_list:
            holidays = manager.get_holidays()
            display_holiday_list(holidays, current_date)
        else:
            next_holiday = manager.get_next_holiday(current_date)

            if next_holiday is None:
                click.echo("😢 今年已经没有假期了...")
                return

            from datetime import datetime
            holiday_date = datetime.strptime(next_holiday["date"], "%Y-%m-%d").date()
            days = calculate_days_until(current_date, holiday_date)
            message = get_encouragement_message(days)
            color = get_message_color(days)

            display_next_holiday(next_holiday, days, color, message)

    except FileNotFoundError as e:
        click.echo(f"❌ 错误: {e}", err=True)
    except Exception as e:
        click.echo(f"❌ 发生错误: {e}", err=True)


if __name__ == "__main__":
    main()
