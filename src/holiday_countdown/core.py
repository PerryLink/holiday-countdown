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
