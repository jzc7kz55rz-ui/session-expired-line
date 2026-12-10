"""Write one original line: the 'session expired' notice, made funny and painful."""
import os

ENTRY = 'Your session has expired. Somewhere between your password and this page, you became a stranger — please log in again so we can pretend this never happened.'
MAX_CHARS = 199  # the gate accepts 1..199 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
