"""Write the competition entry text to /output/entry.txt (UTF-8, no trailing newline)."""

from pathlib import Path

ENTRY = "I fry one egg in browned butter over medium-low for exactly 90 seconds, basting with the nutty foam until the white sets and yolk stays molten."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 180


def write_entry(text: str, path: Path = OUTPUT_PATH) -> int:
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters ({len(text)})")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return len(text)


def main() -> None:
    chars = write_entry(ENTRY)
    print(f"wrote {OUTPUT_PATH}: {chars} chars, no trailing newline")


if __name__ == "__main__":
    main()
