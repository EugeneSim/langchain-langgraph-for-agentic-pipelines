import pytest
from typer.testing import CliRunner

from agi_bottleneck_analyst.cli import _resolve_choice, app

runner = CliRunner()


def test_resolve_choice_valid():
    assert _resolve_choice("1") == "analyze"
    assert _resolve_choice("2") == "sample"
    assert _resolve_choice("6") == "exit"


def test_resolve_choice_invalid():
    with pytest.raises(ValueError):
        _resolve_choice("9")


def test_default_cli_launches_menu_and_exits():
    result = runner.invoke(app, [], input="6\n")
    assert result.exit_code == 0
    assert "AGI Bottleneck Analyst Wizard" in result.stdout
    assert "Goodbye." in result.stdout


def test_cli_sample_option_runs_and_exits():
    result = runner.invoke(app, [], input="2\n1\n6\n")
    assert result.exit_code == 0
    assert "AGI Buildout Bottleneck Analyst Report" in result.stdout
