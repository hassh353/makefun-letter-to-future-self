"""Letter to Future Self — one short note, saved for later.

The program keeps a single letter, checks that it still fits inside
the 500-character limit, prints it once, and drops a copy into
/output/entry.txt when that folder can be created.
"""

from pathlib import Path

MAX_LETTER_LENGTH = 500
OUTPUT_PATH = Path("/output/entry.txt")

LETTER = "Dear future me, remember the night you bought the top because everyone in the group chat was already rich on paper — you held the bag for a year and learned that boredom is not a signal. Next time the crowd is euphoric, sell a little, keep the boring money boring, and never borrow conviction you cannot afford to lose. Love, past you."


def count_characters(text):
    """Return how many characters a piece of text holds.

    Python counts by character, not by byte, so the em-dash in the
    letter counts as one character even though it takes three bytes
    in UTF-8 — the 500-character limit is measured the same way.
    """
    return len(text)


def letter_fits(text):
    """True when the letter stays within the allowed length."""
    return count_characters(text) <= MAX_LETTER_LENGTH


def save_copy(text):
    """Write the letter to /output/entry.txt, quietly skipping failures."""
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass


def main():
    if not letter_fits(LETTER):
        raise SystemExit(
            f"Letter is {count_characters(LETTER)} characters, "
            f"over the {MAX_LETTER_LENGTH} limit."
        )
    print(LETTER)
    save_copy(LETTER)


if __name__ == "__main__":
    main()
