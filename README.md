# holiday-countdown

> Your countdown companion to the next public holiday — never lose track of how many days until your next break.

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Tests](https://github.com/PerryLink/holiday-countdown/actions/workflows/test.yml/badge.svg)](https://github.com/PerryLink/holiday-countdown/actions/workflows/test.yml)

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

## Features

- **Real-time countdown** — shows the exact number of days until the next public holiday
- **Visual progress bar** — see how far you've come since the last holiday
- **Holiday list** — view upcoming holidays at a glance
- **Multi-region support** — China Mainland (`cn`) and international holidays
- **Motivational messages** — dynamic encouragement that changes based on how close the holiday is
- **Built-in data** — covers 2025–2027 with automatic year rollover

## Quick Start

Install via pip:

```bash
pip install git+https://github.com/PerryLink/holiday-countdown.git
```

Or via pipx (recommended for CLI tools):

```bash
pipx install git+https://github.com/PerryLink/holiday-countdown.git
```

## Usage

```bash
# Show days until the next public holiday (default: China)
holiday-countdown

# List upcoming holidays
holiday-countdown --list

# Use international holidays
holiday-countdown --region international

# Show version
holiday-countdown --version
```

## Supported Regions

| Region Code | Description |
|-------------|-------------|
| `cn` (default) | 🇨🇳 China Mainland — statutory public holidays |
| `international` | 🌍 International — New Year, Christmas, and more |

## Project Structure

```
holiday-countdown/
├── src/
│   └── holiday_countdown/
│       ├── __init__.py          # Package metadata & version
│       ├── __main__.py          # Entry point
│       ├── cli.py               # CLI interface (Click)
│       ├── core.py              # Core calculation logic
│       ├── display.py           # Rich terminal display
│       ├── holidays.py          # Holiday data manager
│       └── data/
│           ├── cn.json          # China public holidays (2025–2027)
│           └── international.json
├── tests/
├── .github/workflows/           # CI/CD pipelines
├── pyproject.toml
└── README.md
```

## Tech Stack

- **[Click](https://click.palletsprojects.com/)** — CLI framework
- **[Rich](https://github.com/Textualize/rich)** — terminal formatting and display
- **[Poetry](https://python-poetry.org/)** — dependency management and packaging
- **[pytest](https://pytest.org/)** — testing framework

## License

Copyright 2026 PerryLink (novelnexusai@outlook.com)

Licensed under the [Apache License 2.0](LICENSE).

---

# holiday-countdown（中文说明）

> 打工人倒数神器 — 距离下一个法定假期还有几天？

## 功能特性

- **实时倒计时** — 精确显示距离下一个法定节假日的天数
- **可视化进度条** — 直观展示距上次假期以来的进度
- **假期列表** — 一览今年剩余的所有假期
- **多地区支持** — 支持中国大陆（`cn`）和国际通用假期
- **激励语录** — 根据剩余天数动态生成鼓励语
- **内置数据** — 覆盖 2025–2027 年，年末自动跨年

## 快速开始

使用 pip 安装：

```bash
pip install git+https://github.com/PerryLink/holiday-countdown.git
```

推荐使用 pipx（适合 CLI 工具）：

```bash
pipx install git+https://github.com/PerryLink/holiday-countdown.git
```

## 使用方法

```bash
# 查看距离下一个假期还有多少天（默认：中国）
holiday-countdown

# 查看即将到来的假期列表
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
| `international` | 🌍 国际通用节假日（元旦、圣诞等） |

## 项目结构

```
holiday-countdown/
├── src/
│   └── holiday_countdown/
│       ├── __init__.py          # 包元数据与版本号
│       ├── __main__.py          # 入口点
│       ├── cli.py               # CLI 接口（Click）
│       ├── core.py              # 核心计算逻辑
│       ├── display.py           # Rich 终端展示
│       ├── holidays.py          # 假期数据管理器
│       └── data/
│           ├── cn.json          # 中国法定节假日（2025–2027）
│           └── international.json
├── tests/
├── .github/workflows/           # CI/CD 流水线
├── pyproject.toml
└── README.md
```

## 技术栈

- **[Click](https://click.palletsprojects.com/)** — CLI 框架
- **[Rich](https://github.com/Textualize/rich)** — 终端格式化与展示
- **[Poetry](https://python-poetry.org/)** — 依赖管理与打包
- **[pytest](https://pytest.org/)** — 测试框架

## 许可证

Copyright 2026 PerryLink (novelnexusai@outlook.com)

基于 [Apache License 2.0](LICENSE) 开源授权。
