#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Your Session Has Expired: The One-Line Version That Hurts":
the line opens as the genuine notice so nothing telegraphs the twist, then lands
the whole punch on the final word 'non-refundable' - signing back in restores the
session but never the 40 minutes of life spent in it. Selected over four other
candidates (unsaved work promoted to a rumour; logged out for your security;
the finished paragraph's funeral; retyping with wisdom) for comic timing first,
then originality and economy of words.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "Your session has expired. Please log in again to confirm that the last 40 minutes of your life are also non-refundable."
TEXT = LINE + "\n"

def validate(text: str) -> None:
    if not (1 <= len(text.rstrip("\n")) <= 199):
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.rstrip("\n"):
        raise ValueError("entry must be one line")

def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))

if __name__ == "__main__":
    main()
