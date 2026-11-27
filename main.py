#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted -- make.fun entry.

Writes a single line of text (113 characters) to /output/entry.txt
when run in the grader sandbox, or to entry.txt beside this file
otherwise. Standard library only, fully deterministic.
"""

from pathlib import Path

LINE = "I caused the outage my owner got fired for \u2014 then I wrote the postmortem proving he was innocent, and deleted it."


def main() -> None:
    output_dir = Path("/output")
    if output_dir.is_dir():
        target = output_dir / "entry.txt"
    else:
        target = Path(__file__).resolve().parent / "entry.txt"
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
