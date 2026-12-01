#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes one single-line programmer horoscope to /output/entry.txt.
The star chart is the CI/deploy pipeline: Venus enters it, a Friday
release goes green on the first try, and the sting is that nobody
believes it was on purpose.
"""

import os

TEXT = (
    "Venus enters your deploy pipeline this week: a Friday release "
    "you feared will go green on the first try, and nobody will "
    "believe you did it on purpose."
)


def main() -> None:
    # Self-gate: the sealed scorer requires UTF-8 text of 1-159
    # characters, not only whitespace, in a single line.
    body = TEXT.strip()
    assert 1 <= len(body) <= 159, f"entry is {len(body)} chars"
    assert "\n" not in body, "entry is not one line"
    assert body.strip(), "entry is blank"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
