"""Last Words at 1 Percent - entry program.

Writes the phone's last words, a single line under 200 characters,
to /output/entry.txt as required by the competition harness.
"""

import os
from pathlib import Path

ENTRY = "I held 1% for three hours just to spite you. You're welcome. Goodbye."


def main() -> None:
    # Gate self-check: the entry must be 1-200 chars, non-blank, one line.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
