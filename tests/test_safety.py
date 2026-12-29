"""Fails if a key is about to be uploaded. Keep this file in every project."""

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

KEY_PATTERNS = {
    "Google": r"AIza[0-9A-Za-z_-]{35}",
    "Anthropic or OpenAI": r"sk-[A-Za-z0-9_-]{20,}",
    "GitHub": r"(gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{50,})",
    "AWS": r"AKIA[0-9A-Z]{16}",
    "Stripe": r"[sr]k_live_[A-Za-z0-9]{20,}",
    "Slack": r"xox[abprs]-[A-Za-z0-9-]{10,}",
    "Private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
}


def find_keys(text: str) -> list[str]:
    return [name for name, pattern in KEY_PATTERNS.items() if re.search(pattern, text)]


def uploadable_files() -> list[Path]:
    """Every file git tracks or would add; ignored files are left out."""
    listed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    return [ROOT / name for name in listed.split("\0") if name and (ROOT / name).is_file()]


def test_no_keys_in_files():
    files = uploadable_files()
    assert files, "Found no files to check"
    found = {
        str(path.relative_to(ROOT)): keys
        for path in files
        if (keys := find_keys(path.read_text(encoding="utf-8", errors="ignore")))
    }
    # Names the file and the kind of key, never the key itself.
    assert not found, f"Possible keys found: {found}"


def test_the_check_can_find_a_key():
    pretend = "AIza" + "x" * 35
    assert find_keys(f"const KEY = '{pretend}'") == ["Google"]


def test_env_file_is_ignored():
    result = subprocess.run(["git", "check-ignore", "-q", ".env"], cwd=ROOT)
    assert result.returncode == 0, ".env must be listed in .gitignore"
