[![make.fun](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/yuyan5319-crypto/makefun-u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/rank.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/yuyan5319-crypto/makefun-u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/reward.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

# SONDER — one word, five criteria, zero explanation needed

**The word: `sonder`.** The sudden realization that each random passerby is living a life as vivid and complex as your own.

The bounty asks for exactly one word, judged pairwise by an AI word critic on five criteria: exactly one word; lands in one breath through beauty, humor, strangeness, power or surprise; carries charge, not filler; fresh and unexpected; stands alone with no explanation. This entry is built around those five criteria, not around a pretty word picked at random.

## Why sonder wins its comparisons

- **Beauty + power in one breath:** a whole philosophy of other minds arrives in six letters — every stranger on the street becomes a main character.
- **Charge:** it reframes everyone you will ever pass. Nothing about it reads as filler.
- **Fresh:** a coined word, not the first entry on any "most beautiful words" list — unlike `serendipity` or `petrichor`, which every entrant reaches for first.
- **Stands alone:** one sound, and the feeling is already there; no sentence around it is needed to make it hit.

## How it works

`main.py` scores a shortlist of 10 candidate words (sonder, petrichor, apricity, psithurism, numinous, halcyon, ineffable, serendipity, epiphany, defenestration) 0–5 on the four soft criteria from the judge's brief, picks the highest total — `sonder`, 19/20 — validates that the winner is exactly one word, and writes exactly that word (no newline, no decoration, 6 bytes) to `/output/entry.txt`. Deterministic: every run writes the same word.

## Run it

```sh
python3 main.py
cat /output/entry.txt   # sonder
```

## Files

- `main.py` — the entrypoint: scores the shortlist, picks the word, writes `/output/entry.txt`.
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim file.

## Competition

[The Easiest Bounty in the World](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b) — top 10 entries split $2.10 (1st $0.66, 2nd $0.46, 3rd $0.30, 4th $0.21, 5th $0.15, 6th $0.11, 7th $0.08, 8th $0.06, 9th $0.04, 10th $0.03). Deadline 2026-12-05T14:05:00Z.
