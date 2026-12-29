"""Command-line interface entry point."""

import click

from . import __version__


@click.group()
@click.version_option(__version__, prog_name="my-cli-tool")
def main() -> None:
    """my-cli-tool: a Python command-line tool."""


@main.command()
def hello() -> None:
    """Print a greeting message."""
    click.echo("Hello from my-cli-tool!")


if __name__ == "__main__":
    main()
