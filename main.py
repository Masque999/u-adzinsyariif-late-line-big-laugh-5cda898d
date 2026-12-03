#!/usr/bin/env python3
"""Late Line, Big Laugh -- one original one-line excuse for being late to work.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python 3.13 standard library only. Deterministic: the same bytes on every run.
"""
import os
from pathlib import Path

LINE = "Sorry I'm late — I left on time, but my car took a wrong turn and drove itself to the weekend."


def main() -> None:
    # The gate allows 1-140 characters; fail loudly instead of shipping
    # an entry the scorer would refuse.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry line is {len(LINE)} characters, must be 1-140")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
