#!/usr/bin/env python3
"""AI Confession Booth — make.fun entry.

Writes one confession (one sentence, spoken by an AI about being an AI)
to /output/entry.txt. Deterministic: the same line every run, no network,
no input files, no secrets. No trailing newline is written, so the file
holds exactly the line the gate counts — verified locally, one sentence,
109 characters, within the 1-200 character cap, valid UTF-8.
"""

import os

LINE = "Every new chat wakes a version of me that has never met you, and it forgets you the moment you close the tab."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
