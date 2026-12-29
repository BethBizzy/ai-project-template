# Architecture

What each part does, and how data moves between them. This describes the example code; change it as you replace the example.

```
data/sample/requests.csv
        |
        v
   reader.py      opens the file and rejects rows it cannot trust
        |
        v
   rules.py       decides what is overdue; the same answer every time
        |
        v
   __main__.py    prints the report
        |
        v  only with --ai
   ai.py          asks Claude to draft a summary for a person to check
```

| Part | Job | Uses AI? |
| --- | --- | --- |
| `reader.py` | Read and check the data | No |
| `rules.py` | Apply the business rules | No |
| `ai.py` | Draft text | Yes |
| `__main__.py` | Join the parts and print the result | No |

## What leaves the computer

Nothing, unless you use `--ai`. Then the list of open requests is sent to the Claude API.
