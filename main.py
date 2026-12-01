#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the tournament-winning apology line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, standard library
only, no network, no secrets.

Revision: explicit gate self-check before writing (UTF-8, 1-200 chars,
not only whitespace, exactly one sentence, single line) and a read-back
verification after writing, so a bad line can never be submitted.
"""

import os
import sys

LINE = (
    "I accept full responsibility for the coffee on your keyboard, by which "
    "I mean I accept that it happened, that it was beautiful, and that I "
    "would like a treat for it."
)


def check_gate(text: str) -> None:
    """Enforce the bounty gate: UTF-8, 1-200 chars, not only whitespace,
    one sentence, one line."""
    if not text or text.strip() == "":
        raise SystemExit("gate failed: empty or whitespace-only line")
    if len(text) > 200:
        raise SystemExit(f"gate failed: {len(text)} chars, over 200")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: more than one line")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("gate failed: not exactly one sentence")
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify what landed on disk is exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("verification failed: file content differs from LINE")
    print(f"wrote {len(LINE)} chars to {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
