"""CLI 集成测试"""

from click.testing import CliRunner
from holiday_countdown.cli import main


def test_default_shows_days():
    runner = CliRunner()
    result = runner.invoke(main, [])
    assert result.exit_code == 0
    assert "天" in result.output


def test_list_shows_table_header():
    runner = CliRunner()
    result = runner.invoke(main, ["--list"])
    assert result.exit_code == 0
    assert "节日名称" in result.output


def test_version():
    runner = CliRunner()
    result = runner.invoke(main, ["--version"])
    assert result.exit_code == 0
    assert "0.1.0" in result.output


def test_region_international():
    runner = CliRunner()
    result = runner.invoke(main, ["--region", "international"])
    assert result.exit_code == 0
    assert "天" in result.output


def test_invalid_region_exits_nonzero():
    runner = CliRunner()
    result = runner.invoke(main, ["--region", "mars"])
    assert result.exit_code != 0
