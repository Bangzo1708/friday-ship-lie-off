"""The Friday Ship Lie-Off — entry program.

Writes the chosen one-line entry to /output/entry.txt (UTF-8,
1-140 characters). Python 3.13, standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "I told myself the 3 failing tests were just flaky, marked them "
    "skipped, and deployed at 4:59 PM \u2014 if it breaks, Monday-me "
    "can fix it."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(
            f"entry must be 1-140 characters, got {len(text)}"
        )
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
