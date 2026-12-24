"""Generate the entry text for 'Empty Mug, 3 PM: One Text, 160 Characters'."""

from __future__ import annotations

import os
from pathlib import Path

MAX_CHARS = 160
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

ENTRY_TEXT = (
    "3:07 p.m. Parched since 11:43, unwashed since Tuesday, parked on your "
    "signed contract. Refill me, or my coffee ring co-signs page one."
)


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path(DEFAULT_OUTPUT_DIR)


def validate_entry(text: str) -> None:
    """Enforce all competition gate requirements on the entry text."""
    assert isinstance(text, str), "Entry must be a string."
    assert text == text.strip(), "Entry must not have leading or trailing whitespace."
    assert text.strip() != "", "Entry must not be empty or whitespace-only."
    assert "\n" not in text and "\r" not in text, "Entry must be a single line."
    assert 1 <= len(text) <= MAX_CHARS, (
        f"Entry length must be 1..{MAX_CHARS} characters, got {len(text)}."
    )
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "Entry must round-trip cleanly as UTF-8."


def write_entry(text: str, output_dir: Path) -> Path:
    """Validate and deterministically write entry.txt inside output_dir."""
    validate_entry(text)
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / ENTRY_FILENAME
    payload = text.encode("utf-8")
    target.write_bytes(payload)

    written = target.read_bytes().decode("utf-8")
    assert written == text, "Written file content does not match expected entry text."
    assert 1 <= len(written) <= MAX_CHARS, "Written entry violates character limit."
    return target


def main() -> None:
    output_path = write_entry(ENTRY_TEXT, resolve_output_dir())
    print(f"Wrote {len(ENTRY_TEXT)} chars to {output_path}")


if __name__ == "__main__":
    main()
