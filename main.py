#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes a single line — the review a cat would write about its human's
life choices, in the cat's own voice — to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "He traded his twenties for a job, his money for a mortgage, his "
    "evenings for a screen \u2014 then wonders why I sleep on the laptop, "
    "not him."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
