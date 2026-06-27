# holiday-countdown 项目设计文档

**日期：** 2026-03-04
**项目代号：** Project-094
**公开名称：** holiday-countdown
**标语：** 打工人倒数神器 — 距离下一个法定假期还有几天？

---

## 1. 项目背景与目标

### 核心痛点
打工人不知道距离下一个长假还有几天，缺乏盼头。

### 目标受众
Python 开发者、CLI 工具用户、技术极客。

### 成功标准
- `pip install holiday-countdown` 后一条命令即可看到结果
- 输出有视觉冲击力，值得截图分享（GitHub Star 获取关键）
- 代码结构清晰，可持续维护

---

## 2. 整体架构

### 目录结构

```
holiday-countdown/
├── .github/
│   └── workflows/
│       ├── test.yml            # push/PR 时自动测试
│       └── publish.yml         # push tag v* 时自动发布 PyPI
├── src/
│   └── holiday_countdown/
│       ├── __init__.py         # 暴露 __version__ = "0.1.0"
│       ├── __main__.py         # python -m holiday_countdown 入口
│       ├── cli.py              # Click CLI（含 --version, --list, --region）
│       ├── core.py             # 纯计算逻辑（天数、颜色、文案）
│       ├── holidays.py         # HolidayManager（importlib.resources 加载）
│       ├── display.py          # Rich 终端渲染（含进度条、大字体天数）
│       └── data/
│           ├── __init__.py     # 标记为包，使 importlib.resources 可用
│           ├── cn.json         # 中国大陆节假日（2025/2026/2027）
│           └── international.json  # 国际通用节假日（2025/2026/2027）
├── tests/
│   ├── __init__.py
│   ├── test_core.py            # 核心计算逻辑单元测试
│   ├── test_holidays.py        # 数据加载、跨年逻辑测试
│   └── test_cli.py             # Click CliRunner 集成测试
├── docs/
│   └── plans/
│       └── 2026-03-04-holiday-countdown-design.md
├── .gitignore
├── LICENSE                     # MIT
├── README.md                   # 含 badges + GIF 占位 + 使用示例
└── pyproject.toml              # 补充 package-data 配置
```

### 架构决策：数据内置于包中

**决策：** 将 `data/holidays/*.json` 移入 `src/holiday_countdown/data/`，使用 `importlib.resources` 读取。

**原因：**
- pip 安装后路径可靠，不依赖工作目录
- 符合 Python 打包标准实践
- 无需额外依赖

**放弃方案：**
- 方案 B（硬编码 Python dict）：多年数据难以维护
- 方案 C（保持 `data/` 在包外）：pip 安装后路径不稳定

---

## 3. 数据管理

### 数据格式（多年）

```json
{
  "region": "cn",
  "name": "中国大陆",
  "holidays": {
    "2025": [
      {"name": "元旦",  "date": "2025-01-01", "duration": 3, "type": "legal"},
      {"name": "春节",  "date": "2025-01-28", "duration": 7, "type": "legal"},
      {"name": "清明节","date": "2025-04-05", "duration": 3, "type": "legal"},
      {"name": "劳动节","date": "2025-05-01", "duration": 5, "type": "legal"},
      {"name": "端午节","date": "2025-05-31", "duration": 3, "type": "legal"},
      {"name": "中秋节","date": "2025-10-06", "duration": 3, "type": "legal"},
      {"name": "国庆节","date": "2025-10-01", "duration": 7, "type": "legal"}
    ],
    "2026": [
      {"name": "元旦",  "date": "2026-01-01", "duration": 3, "type": "legal"},
      {"name": "春节",  "date": "2026-02-17", "duration": 7, "type": "legal"},
      {"name": "清明节","date": "2026-04-05", "duration": 3, "type": "legal"},
      {"name": "劳动节","date": "2026-05-01", "duration": 5, "type": "legal"},
      {"name": "端午节","date": "2026-06-25", "duration": 3, "type": "legal"},
      {"name": "国庆中秋","date": "2026-10-01","duration": 8, "type": "legal"}
    ],
    "2027": [
      {"name": "元旦",  "date": "2027-01-01", "duration": 3, "type": "legal"},
      {"name": "春节",  "date": "2027-02-06", "duration": 7, "type": "legal"},
      {"name": "清明节","date": "2027-04-05", "duration": 3, "type": "legal"},
      {"name": "劳动节","date": "2027-05-01", "duration": 5, "type": "legal"},
      {"name": "端午节","date": "2027-06-15", "duration": 3, "type": "legal"},
      {"name": "中秋节","date": "2027-09-23", "duration": 3, "type": "legal"},
      {"name": "国庆节","date": "2027-10-01", "duration": 7, "type": "legal"}
    ]
  }
}
```

### HolidayManager 逻辑

1. 用 `importlib.resources` 读取包内 `data/{region}.json`
2. 加载当前年份数据，按日期升序排列
3. 查找今天之后（含今天）最近的节日
4. 若当年已无节日 → 自动加载下一年第一个节日
5. 对外暴露：`get_next_holiday(date)` 和 `get_upcoming_holidays(date, count)`

---

## 4. CLI 设计

### 命令接口

```bash
# 默认：显示下一个假期（核心爽点）
holiday-countdown

# 列出即将到来的假期（默认显示全年剩余）
holiday-countdown --list

# 指定地区（默认 cn）
holiday-countdown --region international

# 显示版本
holiday-countdown --version
```

### 实现细节

- 使用 `click.version_option` 读取 `holiday_countdown.__version__`
- `--list` 展示当年剩余所有假期的 Rich 表格
- 错误用 `rich.console.Console(stderr=True)` 打印，避免原始 traceback

---

## 5. 视觉设计（爽点）

### 默认输出（单个假期倒数）

```
╭────────────────────────────────────────────╮
│                                            │
│   🎉  距离  劳动节  还有                   │
│                                            │
│              57 天                         │
│                                            │
│   ██████████░░░░░░░░░░░░░░░░░░  31%        │
│   清明节 ←──────────────→ 劳动节          │
│                                            │
│   ⏰  还有一段时间，加油！                 │
│                                            │
╰────────────────────────────────────────────╯
  假期时长：5天  ·  开始日期：2026-05-01
```

### 颜色规则

| 距离天数  | 颜色   | 情绪       |
|----------|--------|------------|
| ≤ 3 天   | 绿色   | 马上就到了！|
| ≤ 7 天   | 黄色   | 就快了！   |
| ≤ 30 天  | 蓝色   | 再忍忍     |
| > 30 天  | 白色   | 慢慢来     |

### 进度条逻辑
- 起点：上一个假期结束日（或当年元旦）
- 终点：下一个假期开始日
- 进度：`(今天 - 起点) / (终点 - 起点)`

### `--list` 输出

```
📅 2026年剩余假期

 节日名称    日期          天数    距今
 清明节      2026-04-05    3天     32天后
 劳动节      2026-05-01    5天     57天后
 端午节      2026-06-25    3天     112天后
 国庆中秋    2026-10-01    8天     210天后
```

---

## 6. 测试策略

| 文件 | 测试内容 |
|------|---------|
| `test_core.py` | `calculate_days_until`、颜色映射、文案映射、边界值（0天、负数） |
| `test_holidays.py` | JSON 加载、`get_next_holiday` 正常/年末跨年/无数据、`get_upcoming_holidays` |
| `test_cli.py` | CliRunner 测试默认输出含节日名、`--list` 含表头、`--version` 含版本号、`--region international` |

测试配置：`pytest` + `pytest-cov`，CI 中要求覆盖率 ≥ 80%。

---

## 7. CI/CD

### `test.yml`
- 触发：push 到任意分支、PR
- 矩阵：Python 3.9 / 3.10 / 3.11
- 步骤：install poetry → poetry install → pytest

### `publish.yml`
- 触发：push tag `v*`（如 `v0.1.0`）
- 步骤：install poetry → poetry build → poetry publish（使用 PyPI token secret）

---

## 8. README 结构

```markdown
# 🎄 holiday-countdown

> 打工人倒数神器 — 距离下一个法定假期还有几天？

[badges: PyPI | Python 3.9+ | MIT | Stars]

[终端 GIF 演示]

## 安装
pip install holiday-countdown

## 使用
holiday-countdown          # 查看下一个假期
holiday-countdown --list   # 查看全年剩余假期

## 支持地区
- 🇨🇳 中国大陆 (默认)：`--region cn`
- 🌍 国际通用：`--region international`

## 贡献
欢迎提 PR 补充节假日数据！
```

---

## 9. 不在范围内（YAGNI）

- 图形界面（GUI）
- 配置文件持久化
- 多语言支持
- 节假日调班/补班逻辑（默认法定假期起始日）
- 推送提醒（cron / 系统通知）
