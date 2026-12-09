#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry -- one sentence of context, then the four-word line
as it was said -- to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

CONTEXT = "The interviewer asked why there was a gap on my resume."
LINE = '"I was the gap."'
MAX_CHARS = 140


def check_entry(entry, line):
    """The bounty wants one line, 140 characters or fewer, and the
    spoken line itself is four words: no setup paragraph, no rewrite."""
    words = line.strip('"').strip().rstrip(".").split()
    assert len(words) == 4, f"spoken line must be four words, got {len(words)}"
    assert len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars, max {MAX_CHARS}"
    return entry


def main():
    entry = check_entry(CONTEXT + " " + LINE, LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
