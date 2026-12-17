# Contributing to rvce-cli

This is the short version. The full guide is the [Contributor Handbook](docs/handbook.md).

## Set up (once)

Fork the repository on GitHub, then:

```bash
git clone https://github.com/<your-username>/rvce-cli-opensource.git
cd rvce-cli-opensource
git remote add upstream https://github.com/acmrvce/rvce-cli-opensource.git

python -m venv .venv
source .venv/bin/activate   # see the README for Windows
pip install -e ".[dev]"
```

## For every contribution

1. Find an issue and comment `/claim`. Wait until it is assigned to you.
2. Branch from the latest main:
   ```bash
   git checkout main
   git pull upstream main
   git checkout -b feat/42-short-description
   ```
3. Write your code **and tests**.
4. Run the same checks CI runs:
   ```bash
   ruff format .
   ruff check .
   pytest
   ```
5. Commit using Conventional Commits: `feat: add gpa-to-percentage command (#42)`.
6. Push, open a PR, fill in the template and write `Closes #42`.

## Adding a new command

1. Create `src/rvce_cli/commands/<name>.py`.
2. Put the logic in a plain function, and define `app = typer.Typer()` with an `@app.command()` function that calls it.
3. Add `tests/test_<name>.py`.

That's it. `main.py` discovers the command automatically. Use [`cgpa.py`](src/rvce_cli/commands/cgpa.py) and [`test_cgpa.py`](tests/test_cgpa.py) as your reference.

Changes to `core/` or `main.py` are Core issues and need maintainer discussion first.
