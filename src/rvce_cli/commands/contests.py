"""List upcoming programming contests.

Not built yet! This is a placeholder for a future Advanced issue
(for example, using the Codeforces API: https://codeforces.com/apiHelp).
"""

import typer

from rvce_cli.core.formatting import fail

app = typer.Typer()


@app.command()
def contests(
    upcoming: bool = typer.Option(False, "--upcoming", help="Only upcoming contests."),
):
    """List programming contests (not implemented yet)."""
    fail("This command hasn't been built yet. Want to build it? Check the issues tab.")
