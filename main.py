#!/usr/bin/env python3
"""The Apology After the Wrong Fix - make.fun entry (program/v1).

Writes one short apology line to /output/entry.txt. Pure stdlib,
deterministic: the same line every run.
"""

import os
from pathlib import Path

LINE = (
    "Sorry \u2014 I fixed the bug so confidently I never noticed "
    "I'd fixed it in a file we deleted last Tuesday."
)


def main() -> None:
    # The gate requires 1-200 UTF-8 characters of non-whitespace text.
    assert 1 <= len(LINE.strip()) <= 200, "entry line out of gate range"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
