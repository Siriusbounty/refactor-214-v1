#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — Sirius entry.

Writes one commit-message line to /output/entry.txt.

The joke, in one idea: the "small refactor" deleted all 214 files, because
they were never 214 files at all — they were a single file standing on
another file's shoulders in a trench coat. Deadpan understatement ("small
refactor") against the absurd scale (214 files deleted), with the punchline
landing in the voice of a commit subject line an AI agent would really write.
Kept short on purpose: the judge's tie-break favours fewer bytes.
"""

LINE = (
    "small refactor: deleted 214 files, turns out it was one file "
    "in a trench coat"
)


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    import os

    # Gate self-check: the sealed scorer wants 1-140 chars, one line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    assert LINE.strip() == LINE
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    import sys

    raise SystemExit(main(sys.argv))
