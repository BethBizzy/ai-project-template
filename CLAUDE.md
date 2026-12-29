# Rules for Claude Code

Read this file and `README.md` before changing anything.

## Never commit

- Keys, passwords or tokens. They go in `.env`, which git ignores.
- Real company data, client names, or real people's contact details.
- Anything copied from a "Work History" folder.

`data/sample/` holds made-up data only. If you find any of the above in the files or the git history, stop and say so.

## How to work

1. Say what you plan to change, and wait for a yes before you move, rename or delete files.
2. Work on a branch, never directly on `main`.
3. Add or update a test for every behavior you change.
4. Run `python -m pytest` and report the real result, including failures.
5. Explain each change twice: once technically, once in plain words.

## How the code is built

- Rules, dates and arithmetic go in plain Python, so the answer is the same every time.
- Use AI only for reading and writing language.
- Never return a made-up or fixed answer in place of a real one. If something is missing, raise a clear error.
- Every AI result is a draft for a person to check.

## Keep the documents current

| When you | Update |
| --- | --- |
| choose between options | `docs/decisions.md` |
| add or connect a part | `docs/architecture.md` |
| finish a stage | `docs/how-it-was-built.md` |
| change how to run or fix it | `README.md` and `docs/runbook.md` |
