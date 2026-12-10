#!/usr/bin/env python3
"""Entry for make.fun bounty: Letter to Your Future Self: One Crypto Lesson.
Prints surat pendek untuk diri sendiri di masa depan tentang satu pelajaran crypto (maks 500 karakter).
"""
import os
import sys

LINE = "Dear future me, remember the night you bought the top because everyone in the group chat was already rich on paper — you held the bag for a year and learned that boredom is not a signal. Next time the crowd is euphoric, sell a little, keep the boring money boring, and never borrow conviction you cannot afford to lose. Love, past you."

def main() -> None:
    sys.stdout.write(LINE + "\n")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass

if __name__ == "__main__":
    main()
