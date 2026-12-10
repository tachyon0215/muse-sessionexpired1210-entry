#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Your Session Has Expired: The One-Line Version That Hurts".

Selection reason and comic timing:
    The line is built to hurt in exactly one beat. It opens with the
    genuine, flat system notice -- "Your session has expired." -- so the
    reader's guard is down and nothing telegraphs a joke. The middle
    clause keeps mimicking polite support language ("Please log in
    again to confirm that..."), which delays the turn as long as
    possible. Only the final word, "non-refundable.", reveals what was
    actually lost: signing back in restores the session, but it never
    restores the last 40 minutes of your life spent inside it.

    That timing is why this line was selected over the other candidates
    considered (unsaved work promoted to a rumour; logged out for your
    security; the finished paragraph's funeral; retyping with wisdom).
    Those angles announce their twist early or spread the sting across
    the whole sentence. This one concentrates the entire punch on the
    last word, with no wasted words before it: one twist, landed late,
    and the wince is precisely the lost-time feeling every logged-out
    user recognises.

The program is deterministic: a fixed text, no network access, no
randomness, and no clock. It validates the entry and writes it, with a
single trailing newline, to ``entry.txt`` in the output directory.
"""

import os
from pathlib import Path

LINE = "Your session has expired. Please log in again to confirm that the last 40 minutes of your life are also non-refundable."
TEXT = LINE + "\n"


def validate(text: str) -> None:
    """Validate the entry text before it is written.

    The entry must be a single, non-empty line whose visible length
    stays within the competition gate (1 to 199 characters, excluding
    the trailing newline added for the file).
    """
    line = text.rstrip("\n")
    if not (1 <= len(line) <= 199):
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    # A stray leading/trailing space would change the delivered line
    # (and its hash) without changing how it reads, so reject it here
    # rather than letting a whitespace-only difference slip through.
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if line != LINE:
        raise ValueError("entry must match the selected line exactly")


def main() -> None:
    """Validate the fixed entry and write it to ``entry.txt``."""
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
