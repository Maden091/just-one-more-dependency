import os
from pathlib import Path

ENTRY = "I added one dependency to pluralize 'cat', and now my node_modules has its own zip code."


def validate_entry(text: str) -> str:
    """Validate that the entry is a clean, single-line string within 1-160 chars."""
    if not text or text != text.strip():
        raise ValueError("Entry must not be empty or have leading/trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if len(text) > 160:
        raise ValueError("Entry must be at most 160 characters.")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered:
        raise ValueError("Entry must not contain URLs.")
    return text


def write_output(text: str) -> None:
    """Write entry.txt to MAKEFUN_OUTPUT_DIR or /output if the directory exists."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    target_dir = Path(env_dir) if env_dir else Path("/output")
    if not target_dir.is_dir():
        return
    try:
        (target_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> int:
    entry = validate_entry(ENTRY)
    print(entry)
    write_output(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
