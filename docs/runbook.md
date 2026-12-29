# Runbook

For whoever runs this next, including you in six months.

## Use it

1. Turn on the environment: `source .venv/bin/activate`
2. Run it: `python -m src.project_name path/to/file.csv`
3. Read the skipped rows at the bottom of the report before you trust the totals.

## Fix it

| What you see | What it means | What to do |
| --- | --- | --- |
| `Missing columns` | The file's headings changed | Rename the headings, or update `REQUIRED` in `reader.py` |
| Skipped rows in the report | A date or an ID could not be read | Correct those rows in the source file |
| `ANTHROPIC_API_KEY is not set` | `--ai` needs a key | Copy `.env.example` to `.env` and add the key |
| `test_no_keys_in_files` fails | A key is in a file that would upload | Delete the key where it was made, then remove it from the file |

## Hand it over

- Who owns it now:
- Who to ask about the data:
- Which keys it needs, and who can create them:
- What to check every month:
