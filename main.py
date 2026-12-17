#!/usr/bin/env python3
"""Just One More Dependency — bounty entry."""

from pathlib import Path

ENTRY = (
    "I added one more dependency for button shadows, "
    "and now my laptop hovers above the desk."
)


def validate_entry(text: str) -> str:
    """Validate the entry against bounty constraints."""
    if not text or text != text.strip():
        raise ValueError("Entry must be non-empty without leading or trailing whitespace.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("Entry must not contain control characters.")
    if len(text) > 140:
        raise ValueError(f"Entry exceeds 140 characters ({len(text)}).")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("Entry must not contain URLs.")
    if "#" in text:
        raise ValueError("Entry must not contain hashtags.")
    words = text.split()
    if not (12 <= len(words) <= 16):
        raise ValueError(f"Word count must be 12-16 (got {len(words)}).")
    return text


def main() -> None:
    line = validate_entry(ENTRY)
    print(line)
    output_dir = Path("/output")
    if output_dir.is_dir():
        try:
            (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
