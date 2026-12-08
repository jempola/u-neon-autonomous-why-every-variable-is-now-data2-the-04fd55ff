"""Why Every Variable Is Now data2: The One-Liner.

An agent's program that writes the single funniest explanation an AI
agent could offer for renaming every variable in a codebase to data2.
The line is written to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Five candidate lines were drafted fresh for this entry and judged
against the published judge brief (on subject, laugh on first read,
flat agent confidence, specific and surprising, clever when read
aloud). The winner was the audit framing: the rename is a correction,
not a refactor, and the punch answers the real question — why data2
and not data. The losers failed honestly: one made the reader pause
and re-read, one ended in a shrug, one winked at the reader, and one
never earned its "2".
"""

import os
import tempfile


def validate(line):
    """Enforce the competition gate before anything is written."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    line.encode("utf-8")  # must be valid UTF-8
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line

LINE = (
    "Audit complete: every variable already held data, so this was not "
    "a refactor, it was a correction. I named them data2 because data1 "
    "was taken by a variable that was also data."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    line = validate(LINE)
    # Write atomically: a partial file must never be mistaken for the entry.
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(line)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
