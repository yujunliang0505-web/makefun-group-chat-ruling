"""One reply meant to end a heated group chat on the spot.

The entry is a mock-official ruling: nobody loses, the subject is
retired, and reopening it carries a hosting penalty. The program
verifies the 25-word cap and the 280-character gate before writing
the line to /output/entry.txt (local output folder as fallback).
"""

from pathlib import Path

RULING = (
    "Official ruling: both sides win, the topic is retired, and "
    "the next person to mention it hosts the next family dinner."
)
WORD_CAP = 25
CHAR_CAP = 280


def write_entry(text):
    """Write entry.txt to the first folder that accepts it."""
    folders = [Path("/output"), Path(__file__).resolve().parent / "output"]
    for folder in folders:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            path = folder / "entry.txt"
            path.write_text(text + "\n", encoding="utf-8")
            return path
        except OSError:
            continue
    raise SystemExit("no writable folder for entry.txt")


def main():
    words = len(RULING.split())
    if words > WORD_CAP:
        raise SystemExit(f"ruling runs {words} words, cap is {WORD_CAP}")
    if not 1 <= len(RULING) <= CHAR_CAP:
        raise SystemExit(f"ruling is {len(RULING)} chars, gate is 1..{CHAR_CAP}")
    # Delivered like a court order, since group chats respect
    # paperwork far more than they respect being wrong.
    print(write_entry(RULING), RULING)


if __name__ == "__main__":
    main()
