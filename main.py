"""Keys locked inside: one-sentence excuse entry.

Writes the exact approved sentence to /output/entry.txt as UTF-8
with no trailing newline, so the judged text is the sentence alone.
"""

from pathlib import Path

ENTRY = (
    "We're right here on the hall table, watching you in your towel "
    "beg the locksmith at 7:03—next time, take us out before you "
    "take out the trash: grounded."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Return text unchanged if it passes the entry gate."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def line() -> str:
    """The exact judged sentence, validated."""
    return validate(ENTRY)


def write_entry(path: Path = OUTPUT_PATH) -> Path:
    """Write the sentence to path as UTF-8, no trailing newline."""
    text = line()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
