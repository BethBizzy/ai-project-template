"""Reads the data file and sets aside rows that cannot be trusted."""

import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path

REQUIRED = ("id", "request", "owner", "due", "status")
STATUSES = ("open", "done")


@dataclass(frozen=True)
class Request:
    id: str
    request: str
    owner: str
    due: date
    status: str


def read_requests(path: str | Path) -> tuple[list[Request], list[str]]:
    """Return the good rows, plus a plain-English note for each skipped row."""
    good: list[Request] = []
    skipped: list[str] = []
    seen: set[str] = set()

    with open(path, newline="", encoding="utf-8-sig") as file:
        rows = csv.DictReader(file)
        missing = [name for name in REQUIRED if name not in (rows.fieldnames or [])]
        if missing:
            raise ValueError(f"Missing columns: {', '.join(missing)}")

        for row in rows:
            values = {name: (row[name] or "").strip() for name in REQUIRED}
            where = f"line {rows.line_num}"
            status = values["status"].lower()

            if not values["id"]:
                skipped.append(f"{where}: no id")
                continue
            if values["id"] in seen:
                skipped.append(f"{where}: id {values['id']} appears twice")
                continue
            if status not in STATUSES:
                skipped.append(f"{where}: unknown status '{values['status']}'")
                continue
            try:
                due = date.fromisoformat(values["due"])
            except ValueError:
                skipped.append(f"{where}: cannot read the date '{values['due']}'")
                continue

            seen.add(values["id"])
            good.append(Request(values["id"], values["request"], values["owner"], due, status))

    return good, skipped
