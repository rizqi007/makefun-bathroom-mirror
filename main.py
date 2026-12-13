#!/usr/bin/env python3
"""Print one short note meant to be stuck on a bathroom mirror.

The note is a single line, written the way a real person would
leave it for a kid, partner, or housemate to find first thing
in the morning: specific, warm, and a little bit teasing.
"""

import os

# The whole entry: one line, kept under the 140-character limit.
NOTE = (
    "Morning, love — towel's warming on the radiator, coffee's on, "
    "lunch is in the blue tub. Toothpaste cap back on, please. "
    "You look lovely."
)

LIMIT = 140


def render(note):
    """Return the note as a single clean line."""
    line = " ".join(note.split())
    return line


def save(line):
    """Best-effort write of the line to /output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        # Printing is the real output; saving must never break it.
        pass


def main():
    line = render(NOTE)
    assert "\n" not in line, "the note must stay on one line"
    assert len(line) <= LIMIT, "the note exceeds 140 characters"
    print(line)
    save(line)


if __name__ == "__main__":
    main()
