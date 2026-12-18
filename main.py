"""Entry for One Line: The Worst Advice You Ever Actually Followed (v2)."""

import os

LINE = "My uncle said WD-40 fixes squeaky brakes, so I'm dictating this from a ditch."


def validate(text: str) -> str:
    """Validate that the entry is a single trimmed line <= 140 chars with no URL."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Entry must not be empty.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Entry must be a single line.")
    if len(cleaned) > 140:
        raise ValueError(f"Entry exceeds 140 characters ({len(cleaned)}).")
    lowered = cleaned.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("Entry must not contain a URL.")
    return cleaned


def main() -> None:
    line = validate(LINE)
    print(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        try:
            with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(line + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
