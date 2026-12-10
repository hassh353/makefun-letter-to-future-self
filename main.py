#!/usr/bin/env python3
"""Letter to your future self: one crypto lesson, for the make.fun bounty.

Prints a short letter of at most 500 characters and saves it to
/output/entry.txt when that directory can be created.
"""

# One hard-won lesson, distilled into a single paragraph: the night FOMO
# talked louder than patience, and what the future self should remember.
LINE = "Dear future me, remember the night you bought the top because everyone in the group chat was already rich on paper — you held the bag for a year and learned that boredom is not a signal. Next time the crowd is euphoric, sell a little, keep the boring money boring, and never borrow conviction you cannot afford to lose. Love, past you."

def entry_text():
    """Return the entry letter."""
    return LINE

def main():
    text = entry_text()
    print(text)
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        pass

if __name__ == "__main__":
    main()
