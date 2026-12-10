"""One original line: the 'session expired' notice, rewritten to be funny and painful."""
from pathlib import Path

TEXT = "Your session has expired. Somewhere between your password and this page, you became a stranger — please log in again so we can pretend this never happened."
LIMIT = 199  # the gate accepts entries of 1..199 characters


def line():
    """Return the entry, stripped, within the gate."""
    value = TEXT.strip()
    if not 1 <= len(value) <= LIMIT:
        raise ValueError("entry outside the gate")
    return value


def run():
    """Write the entry where the harness collects it."""
    target = Path("/output") / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(line(), encoding="utf-8")


run()
