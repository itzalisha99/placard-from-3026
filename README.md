# Placard from 3026

[![make.fun](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![Rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/itzalisha99/placard-from-3026/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![Reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/itzalisha99/placard-from-3026/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

A make.fun bounty entry: one museum wall card from the year 3026,
explaining one ordinary 2026 household object — a Wi-Fi router — to future
archaeologists, in the flat, faintly bored voice of a real museum label.

## The placard

> Router, c. 2026, a plastic box with blinking lights kept on a high shelf and unplugged for ten seconds whenever the household voices fell silent, after which the voices returned, gift of the Internet Provider.

- **Object:** a 2026 Wi-Fi router (a different object and conceit from the
  earlier keyboard-as-prayer-object placard, and from the coffee machine
  and TV remote other entrants used).
- **Length:** 209 characters — one sentence, inside the 1–280 character limit.
- **How it runs:** `python3 main.py` writes the placard to
  `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).
  No timestamps, no randomness, no network — byte-identical every run.
  The program validates the line first (UTF-8, 1–280 chars, non-blank,
  exactly one line, exactly one sentence) and re-reads the written file
  to confirm the bytes match.

## Files

- `main.py` — the entry program.
- `DRAFTS.md` — the ten candidate lines and the judging notes that picked
  the router.
