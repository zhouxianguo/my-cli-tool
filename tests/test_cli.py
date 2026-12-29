"""Basic tests for the CLI."""

from click.testing import CliRunner

from my_cli_tool.cli import main


def test_hello() -> None:
    runner = CliRunner()
    result = runner.invoke(main, ["hello"])
    assert result.exit_code == 0
    assert "Hello from my-cli-tool!" in result.output
