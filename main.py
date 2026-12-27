"""make.fun entry for 'Your Umbrella Broke in the Rain, One Sentence'."""

from pathlib import Path

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")

ENTRY_TEXT = (
    "My $40 umbrella flipped inside out in a mild gust on Elm Street, "
    "becoming a hostile metal jellyfish aimed straight at my face."
)


def write_entry(output_path: Path, text: str) -> None:
    """Write the entry text with a trailing newline to output_path."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text + "\n", encoding="utf-8")


def main() -> None:
    write_entry(DEFAULT_OUTPUT_PATH, ENTRY_TEXT)


if __name__ == "__main__":
    main()
