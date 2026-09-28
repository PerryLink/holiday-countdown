# 🎄 holiday-countdown

> 打工人倒数神器 — 距离下一个法定假期还有几天？

[![PyPI version](https://badge.fury.io/py/holiday-countdown.svg)](https://pypi.org/project/holiday-countdown/)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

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

内置 2025–2027 年节假日数据，年末自动跨年到下一年。

## 贡献

欢迎提 PR：
- 补充更多年份数据（修改 `src/holiday_countdown/data/*.json`）
- 新增地区支持
- 改进视觉效果

## License

[MIT](LICENSE)
