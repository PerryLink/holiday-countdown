"""终端显示模块"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from typing import List, Dict
from datetime import date


console = Console()


def display_next_holiday(holiday: Dict, days: int, color: str, message: str):
    """显示下一个节假日信息"""
    console.print("\n🎉 距离下一个假期还有...\n", style="bold")

    content = f"[bold]{holiday['name']}[/bold] ({holiday['date']})\n\n"
    content += f"[{color}]还有 {days} 天![/{color}]"

    panel = Panel(content, border_style=color, expand=False)
    console.print(panel)

    console.print(f"\n{message}\n", style=f"bold {color}")


def display_holiday_list(holidays: List[Dict], current_date: date):
    """显示节假日列表"""
    console.print("\n📅 接下来的假期:\n", style="bold")

    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("节日名称", style="cyan")
    table.add_column("日期", style="green")
    table.add_column("天数", justify="right", style="yellow")
    table.add_column("距离", justify="right", style="blue")

    for holiday in holidays:
        from datetime import datetime
        holiday_date = datetime.strptime(holiday["date"], "%Y-%m-%d").date()
        if holiday_date >= current_date:
            days_until = (holiday_date - current_date).days
            table.add_row(
                holiday["name"],
                holiday["date"],
                str(holiday["duration"]),
                f"{days_until}天后"
            )

    console.print(table)
    console.print()
