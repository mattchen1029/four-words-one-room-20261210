#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech — exactly four words — to /output/entry.txt.

The line is the sentence that left the speaker's mouth before the thought
finished, said out loud in a room full of people and regretted at once.
No names, no company names, no identifying details: it stands on its own.
"""

import os

LINE = '"Oh God, he\'s here."'


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
