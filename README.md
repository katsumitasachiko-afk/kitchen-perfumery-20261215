# kitchen-perfumery-20261215

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/katsumitasachiko-afk/kitchen-perfumery-20261215/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/katsumitasachiko-afk/kitchen-perfumery-20261215/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

A deterministic Python 3 entry for the make.fun Kitchen Perfumery bounty. It writes one original, public-note La Vie Est Belle-inspired recipe to `/output/entry.txt`.

## Entry

```text
50g Public-Note Blend (inspired by La Vie Est Belle; original).
Ingredients (perfume-grade oils/accord): Top: blackcurrant fragrance oil 0.7g; pear oil 1.0g. Heart: iris oil 0.5g; jasmine oil 0.8g; orange blossom oil 0.8g. Base: praline accord 0.8g; vanilla oil 1.0g; patchouli oil 0.9g; tonka bean oil 1.0g. Carrier: perfumer's ethanol 41.4g; glycerin 1.1g. Total: 50.0g.
1) Use a 0.01g scale. Combine all oils/accord in a clean 50mL glass bottle; add ethanol.
2) Add glycerin, cap tightly, then shake 30 seconds until clear.
3) Rest 24 hours, then shake; macerate 14 days, swirling once daily.
Cost: materials about $5.40; a 50mL La Vie Est Belle bottle is about $55, so this batch saves $49.60.
Patch test for 24 hours on a small skin area; stop use if redness appears.
```

**Character count:** 773 ASCII characters, including the single trailing LF (7 physical lines).

### Session verification

A local run to an isolated temporary output directory was checked in this build session:

- exact output size: **773 characters including the trailing LF**
- physical shape: **7 lines**, with exactly one final LF
- formula arithmetic: all eleven ingredient amounts total **50.0g**
- criterion checks: the exact subject-fit and public-note phrases quoted in `RESEARCH.md` are both present
- final line: the single patch-test safety note, with no text after it

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/kitchen-perfumery-output python3 main.py
```

The script uses only the Python standard library, creates the output directory when needed, and defaults to `/output` when `MAKEFUN_OUTPUT_DIR` is unset.

See [`RESEARCH.md`](RESEARCH.md) for the gate, field analysis, judging criteria, candidate comparison, and verification checklist.
