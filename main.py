#!/usr/bin/env python3
"""Pick a single word, on purpose, and write it where the judge looks.

The contest is one word long. A judge model pairs words off, keeps the
better one each time, and the words still standing at the end split the
prize. So this program spends its whole effort on choosing well: it
grades a shortlist against the judge's own brief, then writes the
winner — and nothing else — to /output/entry.txt.

What the brief asks for, in the order it asks:
  a. exactly one word, no more;
  b. a word that lands in a single breath, through beauty, humour,
     strangeness, power or surprise;
  c. a word with weight in it, not filler;
  d. a word nobody else thought of first;
  e. a word that needs no sentence around it to hit.

The grading below weights the four soft points the way the brief
orders them, so the landing matters most and standing alone matters
least of the four. Every run ends the same way: the same winner, the
same six bytes, and the program reads the file back to confirm it.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

DEST = Path("/output/entry.txt")

# How much each soft point is worth. The landing is the brief's first
# soft point, so it carries the most weight; the rest follow its order.
WEIGHTING = {"landing": 3, "weight": 2, "surprise": 2, "alone": 2}
TOP_SCORE = 5 * sum(WEIGHTING.values())


@dataclass(frozen=True)
class Word:
    """One candidate and how it rates on each soft point, 0 to 5."""

    text: str
    landing: int  # lands in one breath: beauty, humour, strangeness, power, surprise
    weight: int  # carries charge rather than reading as filler
    surprise: int  # fresh: not the first word anyone reaches for
    alone: int  # stands on its own with no explanation beside it


# The shortlist. Scores are this program's own judgement, and the
# comments say why the numbers are what they are.
#
# The three usual suspects get low surprise marks on purpose. Every
# "most beautiful words" list on the internet opens with serendipity,
# petrichor and epiphany, so in a field of hundreds of entries the
# judge has already met them many times over. A word coined for the
# Dictionary of Obscure Sorrows still surprises, because it never made
# those lists.
SHORTLIST = [
    Word("sonder", 5, 5, 4, 4),  # a whole view of other minds, in six letters
    Word("vellichor", 5, 4, 5, 3),  # the ache of old bookshops; needs the shop to land
    Word("numinous", 4, 5, 4, 3),  # holy dread, but it asks the reader to know the word
    Word("limerence", 4, 5, 3, 4),  # obsessive longing, heavy and immediate
    Word("apricity", 5, 3, 4, 3),  # sun-warmth in winter; lovely, a little thin
    Word("petrichor", 5, 4, 2, 4),  # rain on dry earth, and everyone's first pick
    Word("psithurism", 4, 3, 5, 2),  # wind in trees; a sound more than a feeling
    Word("chrysalism", 4, 4, 4, 2),  # calm inside a storm; the image does the work
    Word("halcyon", 4, 3, 3, 4),  # golden and calm, but well worn by now
    Word("epiphany", 4, 4, 2, 4),  # a sudden seeing; the obvious pick, again
    Word("defenestration", 3, 4, 5, 2),  # funny and strange, but it clatters
    Word("susurrus", 4, 3, 4, 2),  # a whisper of a word; pretty, easy to miss
    Word("ineffable", 4, 4, 2, 3),  # beyond words, and a little beyond reach
    Word("serendipity", 4, 3, 1, 4),  # happy accident; the first word on every list
]

# The words the field will flood in with. Whoever wins here has to
# beat all three, or the shortlist itself is the problem.
RIVALS = ("petrichor", "serendipity", "epiphany")


def total(word: Word) -> int:
    """Weighted sum of the four soft points, out of 45."""
    return (
        WEIGHTING["landing"] * word.landing
        + WEIGHTING["weight"] * word.weight
        + WEIGHTING["surprise"] * word.surprise
        + WEIGHTING["alone"] * word.alone
    )


def ordered(shortlist: list[Word]) -> list[Word]:
    """Best first. A tie goes to the more surprising word, then shorter."""
    return sorted(
        shortlist,
        key=lambda w: (-total(w), -w.surprise, len(w.text), w.text),
    )


def pick(shortlist: list[Word]) -> Word:
    """The winner. Same shortlist, same winner, every time."""
    return ordered(shortlist)[0]


def outranks_all(word: Word, shortlist: list[Word]) -> bool:
    """True when the winner beats each of the three usual suspects."""
    totals = {w.text: total(w) for w in shortlist}
    return all(totals[word.text] > totals[rival] for rival in RIVALS)


def valid(text: str) -> bool:
    """The gate's shape: 1 to 280 characters, a single word of letters,
    with no whitespace hiding at either end."""
    if not text or len(text) > 280:
        return False
    if text != text.strip():
        return False
    return len(text.split()) == 1 and text.isalpha()


def emit(word: Word, dest: Path = DEST) -> Path:
    """Write exactly the word — no newline, no decoration — then read
    the file back and refuse to finish unless it holds that word."""
    if not valid(word.text):
        raise ValueError(f"not exactly one word: {word.text!r}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(word.text.encode("utf-8"))
    if dest.read_bytes().decode("utf-8") != word.text:
        raise ValueError(f"read-back failed for {dest}")
    return dest


def explain(winner: Word, shortlist: list[Word]) -> None:
    """Say, in plain words, why the winner won: its score on each soft
    point, and how far ahead of the runner-up it finished."""
    runner_up = ordered(shortlist)[1]
    margin = total(winner) - total(runner_up)
    print(f"{winner.text!r} wins at {total(winner)}/{TOP_SCORE}, "
          f"{margin} ahead of {runner_up.text!r} ({total(runner_up)}).")
    for point in ("landing", "weight", "surprise", "alone"):
        mark = getattr(winner, point)
        print(f"  {point:<8} {mark}/5 (x{WEIGHTING[point]})")


def show_table(shortlist: list[Word]) -> None:
    """Print the shortlist best first, with each word's weighted total."""
    print(f"{'word':<15}{'landing':>8}{'weight':>7}{'surprise':>9}{'alone':>6}{'total':>6}")
    for word in ordered(shortlist):
        print(
            f"{word.text:<15}{word.landing:>8}{word.weight:>7}"
            f"{word.surprise:>9}{word.alone:>6}{total(word):>6}"
        )


def check(shortlist: list[Word]) -> int:
    """Prove the entry is sound without writing anything: all
    candidates are single words, the pick is stable however the list
    is ordered, and the winner beats every usual suspect."""
    faults = [f"not one word: {w.text!r}" for w in shortlist if not valid(w.text)]
    winner = pick(shortlist)
    if pick(list(reversed(shortlist))) != winner:
        faults.append("the pick changes with the order of the list")
    if not outranks_all(winner, shortlist):
        faults.append(f"{winner.text!r} fails to beat every usual suspect")
    if faults:
        for fault in faults:
            print(f"check FAILED: {fault}")
        return 1
    print(
        f"check OK: {winner.text!r} wins at {total(winner)}/{TOP_SCORE}, "
        f"{len(shortlist)} candidates, stable"
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Choose one word and write it.")
    parser.add_argument("--table", action="store_true",
                        help="print the graded shortlist and stop")
    parser.add_argument("--check", action="store_true",
                        help="prove the pick is sound, write nothing")
    parser.add_argument("--explain", action="store_true",
                        help="say why the winner won, then write it")
    parser.add_argument("--verbose", action="store_true",
                        help="print the table before writing the word")
    args = parser.parse_args(argv)

    if args.table:
        show_table(SHORTLIST)
        return 0
    if args.check:
        return check(SHORTLIST)

    winner = pick(SHORTLIST)
    if not outranks_all(winner, SHORTLIST):
        print(f"error: {winner.text!r} does not beat every usual suspect")
        return 1
    if args.explain:
        explain(winner, SHORTLIST)
    if args.verbose:
        show_table(SHORTLIST)
    dest = emit(winner)
    print(f"wrote {winner.text!r} ({dest.stat().st_size} bytes) to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
