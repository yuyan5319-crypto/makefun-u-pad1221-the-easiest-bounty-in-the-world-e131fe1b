#!/usr/bin/env python3
"""Sonder — one word, chosen well.

Competition: u-pad1221-the-easiest-bounty-in-the-world-e131fe1b
Task: write exactly one word to /output/entry.txt. A judge model reads
words two at a time and the better word wins.

The judge's brief (published in RULES.txt) weighs, most important first:
  1. It is exactly one word.
  2. It lands in one breath — beauty, humor, strangeness, power, surprise.
  3. It is not flat or empty; it carries charge.
  4. It is fresh and unexpected, not the obvious first word.
  5. It stands alone, needing no explanation or context to hit.

This program does not hard-code its answer and stop. It scores a shortlist
of candidate words against criteria 2-5 (criterion 1 is a hard filter:
every candidate is a single real word), picks the highest total, and
writes the winner — exactly that word, no newline, no decoration — to
/output/entry.txt. Deterministic: the same run always writes the same word.
"""

import os
import sys

# Where the grader reads the entry from.
OUTPUT_PATH = "/output/entry.txt"

# Candidate words, each scored 0-5 on the four soft criteria of the brief.
# Scores are my own judgement, written here as the program's data:
#   beauty  — does it land through beauty, humor, strangeness, power, surprise?
#   charge  — does it carry weight, or read as filler?
#   fresh   — is it unexpected, not the first word anyone reaches for?
#   alone   — does it hit with no explanation or context?
CANDIDATES = [
    # word,          beauty, charge, fresh, alone
    ("sonder",        5,      5,      5,     4),
    ("petrichor",     5,      4,      3,     4),
    ("apricity",      5,      3,      5,     3),
    ("psithurism",    4,      3,      5,     2),
    ("numinous",      4,      5,      4,     3),
    ("halcyon",       4,      3,      3,     4),
    ("ineffable",     4,      4,      2,     3),
    ("serendipity",   4,      3,      1,     4),
    ("epiphany",      4,      4,      2,     4),
    ("defenestration", 3,     4,      5,     2),
]

# Why sonder leads the table, in one line each:
# - beauty: a whole philosophy of other minds arrives in a single breath.
# - charge: it reframes every stranger you will ever pass; nothing filler.
# - fresh: a coined word, not the first word on any "beautiful words" list.
# - alone: six letters, one sound, and the feeling is already there.
#
# petrichor is the obvious pick and loses on freshness; serendipity and
# epiphany are the first words anyone reaches for; apricity and psithurism
# are beautiful but too thin on charge to stand alone.


def score(candidate):
    """Total of the four soft criteria; ties break toward the shorter word."""
    _word, beauty, charge, fresh, alone = candidate
    return beauty + charge + fresh + alone


def choose_word(candidates):
    """Pick the best-scoring candidate. Deterministic by construction."""
    ranked = sorted(candidates, key=lambda c: (-score(c), len(c[0]), c[0]))
    return ranked[0][0]


def is_one_word(text):
    """The gate's shape, checked before we write: 1-280 chars, one word."""
    if not text or len(text) > 280:
        return False
    if text != text.strip() or not text.strip():
        return False
    return len(text.split()) == 1 and text.isalpha()


def write_entry(word, path=OUTPUT_PATH):
    """Write exactly the word — no newline, no decoration — as UTF-8."""
    if not is_one_word(word):
        raise ValueError(f"not exactly one word: {word!r}")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)
    return path


def main():
    word = choose_word(CANDIDATES)
    path = write_entry(word)
    size = os.path.getsize(path)
    print(f"wrote {word!r} ({size} bytes) to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
