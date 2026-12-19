#!/usr/bin/env python3
"""Write the one line alarm clock review entry."""
import os
from pathlib import Path

ENTRY = (
    "\u2605\u2605\u2605\u2605\u2605 My 6:30 alarm betrays me daily at full volume, "
    "then its snooze button apologizes in nine-minute installments."
)
MAX_CHARS = 140
ENCODING = "utf-8"


def validate(text: str) -> str:
    """Check the review is one line inside the gate."""
    cleaned = text.strip()
    if "\n" in cleaned or not cleaned:
        raise ValueError("entry must be one non-empty line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError("entry exceeds the character limit")
    return cleaned


def output_path() -> Path:
    """Resolve the entry file from the environment or the default."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    """Write the validated review as UTF-8 with a newline."""
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(validate(ENTRY) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
