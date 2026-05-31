"""核心计算逻辑模块"""

from datetime import date


def calculate_days_until(current_date: date, target_date: date) -> int:
    """计算距离目标日期的天数"""
    delta = target_date - current_date
    return delta.days


def get_encouragement_message(days: int) -> str:
    """根据天数获取鼓励文案"""
    if days <= 3:
        return "💪 马上就到了!坚持住!"
    elif days <= 7:
        return "🎯 就快了!再忍忍!"
    elif days <= 30:
        return "⏰ 还有一段时间,加油!"
    else:
        return "🌟 路还很长,慢慢来..."


def get_message_color(days: int) -> str:
    """根据天数获取颜色"""
    if days <= 3:
        return "green"
    elif days <= 7:
        return "yellow"
    elif days <= 30:
        return "blue"
    else:
        return "white"
