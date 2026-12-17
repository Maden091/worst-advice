import os

ENTRY = "My dad said always buy the cheapest parachute; anyway, I'm typing this from a full-body cast."


def validate_entry(text: str) -> str:
    """Ensure the entry is a single clean line within 140 chars and free of URLs."""
    cleaned = text.strip()
    if not cleaned or "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Entry must be a single non-empty line.")
    if len(cleaned) > 140:
        raise ValueError(f"Entry exceeds 140 characters ({len(cleaned)}).")
    if "http://" in cleaned.lower() or "https://" in cleaned.lower():
        raise ValueError("Entry must not contain URLs.")
    return cleaned


def main() -> int:
    entry = validate_entry(ENTRY)
    print(entry)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(output_dir):
        try:
            with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(entry + "\n")
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
