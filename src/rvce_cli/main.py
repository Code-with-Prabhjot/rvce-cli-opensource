"""Entry point for the `rvce` command.

Every module in `rvce_cli/commands/` that defines a Typer object called `app`
is loaded automatically. To add a command, add a file there. You do not need
to edit this file.
"""

import importlib
import pkgutil

import typer

from rvce_cli import commands

app = typer.Typer(
    help="Small, useful utilities for RVCE students.",
    no_args_is_help=True,
    add_completion=False,
)


@app.callback()
def root() -> None:
    # Having a callback keeps `rvce <command>` working even if only one
    # command is registered.
    pass


for info in sorted(pkgutil.iter_modules(commands.__path__), key=lambda m: m.name):
    module = importlib.import_module(f"{commands.__name__}.{info.name}")
    command_app = getattr(module, "app", None)
    if isinstance(command_app, typer.Typer):
        app.add_typer(command_app)


if __name__ == "__main__":
    app()
