"""Write the one-line office microwave entry to /output/entry.txt."""

# One-line office microwave entry (150 chars, limit 160).
from pathlib import Path

ENTRY = "A microwave is a humming little box that heats your bowl to the temperature of the sun while leaving the center of your lasagna firmly in the Ice Age."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
