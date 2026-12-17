import os

ENTRY_LINE = "I added one dependency to validate emails, and now it replies to my ex."


def validate_entry(line: str) -> str:
    cleaned = line.strip()
    if not cleaned or "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Entry must be a non-empty single line")
    if len(cleaned) > 200:
        raise ValueError("Entry exceeds 200 characters")
    if "http://" in cleaned or "https://" in cleaned:
        raise ValueError("Entry must not contain URLs")
    return cleaned


def main() -> int:
    line = validate_entry(ENTRY_LINE)
    print(line)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target_dir = output_dir if output_dir else "/output"

    if os.path.isdir(target_dir):
        output_path = os.path.join(target_dir, "entry.txt")
        try:
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(line + "\n")
        except OSError:
            pass

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
