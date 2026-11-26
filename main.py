#!/usr/bin/env python3
"""One emoji, one dream vacation.

Writes a single emoji to /output/entry.txt: a dolphin, the dream of
swimming beside wild dolphins in clear blue water -- a postcard you can
read in a blink, specific enough to be one trip and not just any holiday.
"""

import os

EMOJI = "\U0001F42C"  # 🐬 dolphin
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EMOJI)
    # Read back and verify: the gate wants UTF-8 text of 1 to 8
    # characters, not only white space -- and the brief wants exactly
    # one emoji, so refuse to finish with anything else on disk.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if len(written) != 1 or not written.strip():
        raise ValueError(f"entry must be exactly one emoji, got {written!r}")


if __name__ == "__main__":
    main()
