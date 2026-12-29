# Project name

One sentence: what this does and who it is for.

> **Using this template?** Follow the steps in [Start a new project](#start-a-new-project), then delete this note and that section.

## The problem

Two sentences: who had the problem, and what it cost them. Details are in [docs/problem.md](docs/problem.md).

## Result

| | Before | After | How it was measured |
| --- | --- | --- | --- |
| Example: time per report | | | |

## Run it

Needs Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python -m src.project_name data/sample/requests.csv
```

This works without any keys. To add an AI summary, copy `.env.example` to `.env`, fill in your key, and add `--ai`:

```bash
python -m src.project_name data/sample/requests.csv --ai
```

## Test it

```bash
python -m pytest
```

The same tests run on GitHub after every change.

## What still fails

List known problems honestly. An empty list means nobody has checked.

## Where things are

```
README.md             what it does, who it is for, how to run it
CLAUDE.md             rules Claude Code reads before it starts
.gitignore            files that must never upload
.env.example          names of the keys needed, never the keys
requirements.txt      libraries, with fixed versions
docs/
  problem.md          who had the problem, and what it cost
  how-it-was-built.md the steps, in technical and plain words
  architecture.md     the parts and how data moves between them
  decisions.md        what was chosen, and why
  runbook.md          how to use it, fix it and hand it over
src/project_name/     the code
tests/                checks that it works
data/sample/          made-up data only
.github/workflows/    runs the tests on every change
```

## Start a new project

1. On GitHub, choose **Use this template**, then **Create a new repository**.
2. Name it for what it does, in lowercase with hyphens, such as `expense-report-agent`. Leave out employers' names.
3. Use the same name for the folder on your computer and the Claude Project.
4. Rename `src/project_name` to match, with underscores: `src/expense_report_agent`. Update the name in this README, `CLAUDE.md` and `tests/`.
5. Replace the example code and sample data with your own.
6. Fill in the five files in `docs/`. Start with `problem.md`.
7. Run the tests. Keep the repository private until they pass and `docs/problem.md` is written.

## License

MIT. See [LICENSE](LICENSE).
