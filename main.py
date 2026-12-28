"""Write the validated one-line office microwave entry to /output/entry.txt."""

from pathlib import Path

MAX_LENGTH = 160
OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = "A microwave is a humming little box that heats your bowl to the temperature of the sun while leaving the center of your lasagna firmly in the Ice Age."


def validate(text: str = ENTRY, max_length: int = MAX_LENGTH) -> str:
    """Validate that the entry is non-empty, single-line, and within the length limit."""
    if not text or not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no newline or carriage-return characters.")
    if len(text) > max_length:
        raise ValueError(
            f"Entry length ({len(text)} chars) exceeds maximum allowed length of {max_length} chars."
        )
    return text


def main() -> None:
    """Validate ENTRY and write it to /output/entry.txt."""
    validated = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(validated + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
