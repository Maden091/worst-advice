"""Entry for make.fun: One Line - The Worst Advice You Ever Actually Followed (v3)."""

import os
import re
import sys

ENTRY_LINE = "My roommate swore dish soap works in dishwashers, so my fridge is crowdsurfing."
MIN_WORDS = 12
MAX_WORDS = 14
MAX_CHARS = 140
URL_PATTERN = re.compile(
    r"(?:https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:com|org|net|io|fun|co|ly|me|gg)\b)",
    re.IGNORECASE,
)


def validate_line(line: str) -> str:
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("Entry line must not be empty.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Entry line must be a single line.")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"Entry line exceeds {MAX_CHARS} characters ({len(cleaned)}).")
    word_count = len(cleaned.split())
    if not (MIN_WORDS <= word_count <= MAX_WORDS):
        raise ValueError(
            f"Entry line must be {MIN_WORDS}-{MAX_WORDS} words (got {word_count})."
        )
    if URL_PATTERN.search(cleaned):
        raise ValueError("Entry line must not contain a URL.")
    return cleaned


def write_output(line: str) -> str | None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        return output_path
    except OSError:
        # Keep exit code 0 even if output path is unavailable in restricted environments.
        return None


def main() -> int:
    line = validate_line(ENTRY_LINE)
    write_output(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
