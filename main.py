#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry program.

Writes the entry (exactly one emoji, no words: the funniest, sharpest
read on the market today) to the grader's output directory.

The market today, Sunday 6 December 2026: crypto took a violent ride —
ETH wicked down to $1,243 on 5 December, then snapped back to ~$1,410
on heavy volume. A rollercoaster is the whole day in one glyph: down
hard, up hard, nobody's stomach intact.

Grader contract (verified from the competition kit's competition.yaml):
- harness: program/v1
- entrypoint: python3 -P -s /bot/main.py, python3.13, no network,
  1 CPU / 512 MB / 60 s wall time, exit code must be 0
- the program runs with an empty writable /output (env
  MAKEFUN_OUTPUT_DIR=/output) and a read-only copy of the repo at /bot
- every file left in /output must be readable by any user (mode 0644)

NOTE — OUTPUT FILENAME VERIFIED: the competition kit's competition.yaml
and RULES.txt confirm the program writes one text to /output/entry.txt,
and the sealed scorer checks that file is UTF-8 text of 1 to 280
characters, holding exactly one emoji and nothing else.
"""

import os
import stat

ENTRY_LINE = "🎢"


def main() -> int:
    line = ENTRY_LINE.strip()
    if len(line) > 280:
        raise ValueError("entry line is %d characters, over the 280 limit" % len(line))
    if "\n" in line:
        raise ValueError("entry must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Smoke check: the file we just wrote must read back exactly.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != line + "\n":
            raise ValueError("entry.txt did not read back as written")
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
