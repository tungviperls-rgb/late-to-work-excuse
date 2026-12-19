[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/tungviperls-rgb/late-to-work-excuse/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/tungviperls-rgb/late-to-work-excuse/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

# One Line: The Funniest Excuse for Being Late to Work

Entry for the make.fun bounty
[u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61).

## The line

> A street magician borrowed my watch at 8:38 for one trick; he gave it back at 9:20, still showing 8:38.

- Characters: 103 (gate 160, safety cap 155)
- Bytes (UTF-8): 103 (gate 160, safety cap 155)
- Lines: exactly 1

## Why this one

Twenty genuinely different variants competed internally; this was
the winner. The scene is instant — a street magician, a borrowed
watch, one trick — and the magician is the second person who causes
the whole delay. The two exact times do the evidence work without
piling up detail: 8:38 to 9:20 proves 42 minutes gone. The closer
reverses the return itself, because the watch comes back but its
time never moved, which is both the proof and the punchline. It was
the shortest of the finalists; the length budget is a ceiling, not a
target, so the line stops the moment the twist lands.

## Run it

```sh
python3 main.py
```

`main.py` uses only the standard library. It validates that the entry
is one line within 155 characters and 155 bytes, prints it, and
writes it as the sole line of `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR` when set, else `/output/` when that directory
exists, else the current directory. The written file is read back
and checked byte for byte before the program reports success.

## Files

- `main.py` — writes and validates the entry line.
- `LICENSE` — MIT.
- `.makefun/owner.json` — payout wallet for the entry.
