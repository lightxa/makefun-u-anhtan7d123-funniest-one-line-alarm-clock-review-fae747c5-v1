"""Write a one-line alarm clock review to the make.fun output directory.

The entry is fixed authored text. This program validates that it stays a
single line within the character limit, then writes it deterministically
as UTF-8 followed by exactly one newline.
"""

import os
from pathlib import Path


ENTRY = (
    "★★★★★ My 6:30 alarm betrays me daily at full volume, "
    "then its snooze button apologizes in nine-minute installments."
)
MAX_ENTRY_LENGTH = 140
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def validate_entry(entry: str) -> None:
    """Raise ValueError unless the entry is one line of allowed length."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters; "
            f"the limit is {MAX_ENTRY_LENGTH}"
        )


def output_path() -> Path:
    """Return the entry file path inside the configured output directory."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    directory = Path(configured) if configured else Path(DEFAULT_OUTPUT_DIR)
    return directory / OUTPUT_FILENAME


def write_entry(entry: str, destination: Path) -> None:
    """Write the entry plus one newline as UTF-8, creating parents."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    payload = (entry + "\n").encode("utf-8")
    destination.write_bytes(payload)


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY, output_path())


if __name__ == "__main__":
    main()
