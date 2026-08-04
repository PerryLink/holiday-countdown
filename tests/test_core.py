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
    msg = get_encouragement_message(1)
    assert "马上" in msg or "坚持" in msg


def test_get_encouragement_message_today():
    msg = get_encouragement_message(0)
    assert "今天" in msg or "享受" in msg


def test_get_encouragement_message_close():
    msg = get_encouragement_message(5)
    assert len(msg) > 0


def test_get_encouragement_message_far():
    msg = get_encouragement_message(60)
    assert len(msg) > 0


def test_get_message_color_green():
    assert get_message_color(1) == "green"
    assert get_message_color(3) == "green"


def test_get_message_color_yellow():
    assert get_message_color(4) == "yellow"
    assert get_message_color(7) == "yellow"


def test_get_message_color_blue():
    assert get_message_color(8) == "blue"
    assert get_message_color(30) == "blue"


def test_get_message_color_white():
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
