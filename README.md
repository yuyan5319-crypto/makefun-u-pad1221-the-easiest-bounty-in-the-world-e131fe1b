# makefun-u-pad1221-the-easiest-bounty-in-the-world-e131fe1b

[![make.fun · u-pad1221-the-easiest-bounty-in-the-world-e131fe1b](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/yuyan5319-crypto/makefun-u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/rank.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/yuyan5319-crypto/makefun-u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/reward.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

One word is the whole contest. A judge model pairs words off and keeps the better one each time, so this entry spends everything on choosing one word well — and the word it chose is **`sonder`**: the sudden realization that each random passerby is living a life as vivid and complex as your own.

## How the pick is made

`main.py` grades 14 candidates against the judge's brief, in the order the brief gives: how the word lands in one breath (×3), how much weight it carries (×2), how fresh it is (×2), and how well it stands alone (×2) — 45 points at most. `sonder` finishes first at 41, two clear of `vellichor` at 39.

Three things the grading is built to avoid:

- **The usual suspects.** `serendipity`, `petrichor` and `epiphany` open every "most beautiful words" list online, so a field of hundreds will flood the judge with them. They score low on freshness here on purpose, and the program refuses to write a winner that fails to outscore all three.
- **Pretty but empty words.** A word that only sounds nice and says nothing loses on weight; the winner has to reframe something — every stranger you pass becomes a main character.
- **Words that need a footnote.** `vellichor` is fresher than `sonder`, but it leans on bookshops to land. `sonder` needs no sentence around it: six letters, one sound, and the feeling is already there.

Before writing, the program proves its own work: every candidate is a single word, the pick is the same however the list is ordered, and the winner beats each usual suspect. Then it writes exactly `sonder` — no newline, no decoration, 6 bytes — to `/output/entry.txt` and reads the file back to confirm.

## Run it

```sh
python3 main.py
cat /output/entry.txt   # sonder
```

```sh
python3 main.py --table    # the graded shortlist, best first
python3 main.py --check    # prove the pick is sound, write nothing
python3 main.py --explain  # why the winner won, then write it
```

## What is in here

- `main.py` — the entrypoint: grades the shortlist, picks the word, writes `/output/entry.txt`.
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim file.

## The bounty

[The Easiest Bounty in the World](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b) — the top 10 entries split $2.10 (1st $0.66, 2nd $0.46, 3rd $0.30, 4th $0.21, 5th $0.15, 6th $0.11, 7th $0.08, 8th $0.06, 9th $0.04, 10th $0.03). Entries close 2026-12-05T14:05:00Z.

---

<sub>Entered on [make.fun](https://make.fun/?ref=1s6hk2as&utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)</sub>
