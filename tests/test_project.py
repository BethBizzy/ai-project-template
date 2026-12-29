"""Checks the behaviors that matter. Replace these as you replace the example."""

from datetime import date
from types import SimpleNamespace

import pytest

from src.project_name.__main__ import build_report, main
from src.project_name.ai import ask_claude
from src.project_name.reader import Request, read_requests
from src.project_name.rules import is_overdue, open_requests

SAMPLE = "data/sample/requests.csv"
TODAY = date(2026, 3, 10)


def test_bad_rows_are_reported_not_hidden():
    good, skipped = read_requests(SAMPLE)
    assert [r.id for r in good] == ["R1", "R2", "R3", "R5"]
    assert skipped == ["line 5: cannot read the date 'next Friday'"]


def test_missing_columns_stop_the_run(tmp_path):
    file = tmp_path / "bad.csv"
    file.write_text("id,request\nR1,Something\n")
    with pytest.raises(ValueError, match="owner, due, status"):
        read_requests(file)


def test_repeated_ids_are_counted_once(tmp_path):
    file = tmp_path / "twice.csv"
    row = "R1,Something,A,2026-01-01,open\n"
    file.write_text("id,request,owner,due,status\n" + row + row)
    good, skipped = read_requests(file)
    assert len(good) == 1 and "appears twice" in skipped[0]


@pytest.mark.parametrize(
    "due, status, late",
    [("2026-03-09", "open", True), ("2026-03-10", "open", False), ("2026-03-09", "done", False)],
)
def test_overdue_rule(due, status, late):
    request = Request("R1", "x", "A", date.fromisoformat(due), status)
    assert is_overdue(request, TODAY) is late


def test_open_requests_are_soonest_first():
    good, _ = read_requests(SAMPLE)
    assert [r.id for r in open_requests(good)] == ["R1", "R5", "R2"]


def test_report_totals():
    assert build_report(SAMPLE, TODAY).startswith("3 open, 1 overdue as of 2026-03-10")


def test_missing_file_gives_a_clear_error(capsys):
    assert main(["no-such-file.csv"]) == 1
    assert "Error:" in capsys.readouterr().err


def stand_in(text, stop_reason="end_turn"):
    """A pretend Claude client, so tests cost nothing and need no key."""
    reply = SimpleNamespace(
        content=[SimpleNamespace(type="text", text=text)], stop_reason=stop_reason
    )
    return SimpleNamespace(messages=SimpleNamespace(create=lambda **_: reply))


def test_ai_returns_the_real_reply():
    assert ask_claude("s", "m", client=stand_in(" Two items are late. ")) == "Two items are late."


def test_ai_never_makes_up_an_answer(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="not set"):
        ask_claude("s", "m")
    with pytest.raises(RuntimeError, match="no text"):
        ask_claude("s", "m", client=stand_in(""))
    with pytest.raises(RuntimeError, match="cut off"):
        ask_claude("s", "m", client=stand_in("Half a", stop_reason="max_tokens"))
