#!/usr/bin/env python3
"""The Honest Excuse — one line for the boss, too honest to be safe.

Scores candidate excuses against the judge's published criteria, in order:
(1) an excuse a boss might accept for a missed deadline,
(2) funny — a twist or flat self-aware admission, not a stock line,
(3) sounds honest — specific, small, candour of someone done pretending,
(4) relatable — a situation from most people's working week,
(5) works as one line, no setup it cannot afford.
Writes the best-scoring line to /output/entry.txt (OUTPUT_DIR overrides).
Deterministic: no randomness, no network, no clock.
"""
import os
import sys

# (line, boss-acceptable, funny, honest, relatable, one-line) — 0..5 each,
# weighted by the brief's order: funny first, then honesty, then relatability.
CANDIDATES = [
    ("Sorry it's late \u2014 I kept handing it to tomorrow-me because he sounded "
     "so confident, and it turns out he's just me with less time.", 5, 5, 5, 5, 5),
    ("Honestly? I did the easy 90% three times to avoid the hard 10% once, "
     "and the 10% was the actual deadline part.", 4, 4, 5, 5, 4),
    ("It was finished Thursday. I spent Friday improving it back to the "
     "version I already had on Wednesday.", 4, 4, 4, 4, 5),
    ("I wasn't blocked, I was waiting to feel like the kind of person who "
     "had already started.", 3, 4, 5, 4, 5),
    ("Sorry \u2014 I read 'by Friday' as 'start Friday', and Friday has been "
     "very educational.", 4, 4, 4, 3, 5),
    ("I prioritised it so hard I cleared everything else first so nothing "
     "could interrupt it, and everything else took the whole week.", 4, 3, 4, 5, 3),
    ("Sorry \u2014 every day it looked like a two-hour job, so I kept saving "
     "it for a two-hour gap that my calendar has never once contained.", 5, 4, 5, 5, 4),
]

WEIGHTS = (3, 5, 4, 3, 2)  # brief order: funny > honest > relatable


def score(candidate):
    line, *marks = candidate
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def gate(line):
    """Mirror the competition gate: UTF-8, 1-280 chars, not whitespace-only, one line."""
    assert line.strip(), "entry is whitespace-only"
    assert 1 <= len(line) <= 280, f"entry is {len(line)} chars, gate is 1-280"
    assert "\n" not in line, "entry must be exactly one line"
    line.encode("utf-8")


def main():
    ranked = sorted(CANDIDATES, key=lambda c: (-score(c), len(c[0])))
    best = ranked[0][0]
    gate(best)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(best)
    print(best)
    print(f"({len(best)} chars, score {score(ranked[0])}, written to {path})",
          file=sys.stderr)


if __name__ == "__main__":
    main()
