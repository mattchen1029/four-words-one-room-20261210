#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech — exactly four words — to /output/entry.txt.

The line is the sentence that left the speaker's mouth before the thought
finished, said out loud in a room full of people and regretted at once.
No names, no company names, no identifying details: it stands on its own.

The entry line is stored as a single constant and written verbatim, with no
trailing newline, so the output file is exactly the four-word line and
nothing else.
"""

import os

# The entry line: four words, twenty bytes, no trailing newline.
LINE = '"Oh God, he\'s here."'

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"


def entry_path() -> str:
    """Return the full path of the output file."""
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def validate_line(line: str) -> None:
    """Fail loudly unless the line is exactly four words with no newline."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must not contain a newline")
    words = line.split()
    if len(words) != 4:
        raise ValueError(f"entry line must be exactly four words, got {len(words)}")


def write_entry(line: str = LINE) -> str:
    """Write the entry line to the output file and return its path."""
    validate_line(line)
    path = entry_path()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
