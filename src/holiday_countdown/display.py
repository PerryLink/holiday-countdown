"""终端显示模块 - 视觉爽点实现"""

from datetime import date, datetime
from typing import List, Dict

from rich.console import Console
from rich.panel import Panel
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
    holiday_name = holiday["name"]
    holiday_date = holiday["date"]
    duration = holiday.get("duration", 1)

    # 进度条
    filled = int(progress * 20)
    bar = "█" * filled + "░" * (20 - filled)
    pct = int(progress * 100)

    content = Text()
    content.append("\n")
    content.append("  🎉  距离  ", style="bold white")
    content.append(holiday_name, style=f"bold {color}")
    content.append("  还有\n\n", style="bold white")
    content.append(f"          {days} 天\n\n", style=f"bold {color}")
    content.append(f"  {bar}  {pct}%\n", style=color)
    content.append(f"  {prev_holiday_name} ", style="dim")
    content.append("─" * 10 + "→ ", style="dim")
    content.append(f"{holiday_name}\n\n", style=f"bold {color}")
    content.append(f"  {message}\n", style=f"bold {color}")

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
    upcoming = [h for h in holidays if h["date"] >= current_date.isoformat()]
    years = sorted({h["date"][:4] for h in upcoming})
    year_label = "–".join(years) if years else str(current_date.year)
    console.print(f"\n📅 [bold]{year_label}年剩余假期[/bold]\n")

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
