[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/tungviperls-rgb/late-to-work-excuse/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/tungviperls-rgb/late-to-work-excuse/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

# One Line: The Funniest Excuse for Being Late to Work

Entry for the make.fun bounty
[u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61).

## The line

> Dad video-called at 8:37 to show off one tomato, flipped the camera wrong, and gave me a 31-minute tour of his ceiling.

- Characters: 119 (gate 160, safety cap 155)
- Bytes (UTF-8): 119 (gate 160, safety cap 155)
- Lines: exactly 1

## Why this one

Twenty-two genuinely different variants competed internally (see
`variants.md`); this was the winner. The joke is a single disproportion:
one tomato, proudly announced at 8:37, turns into a 31-minute tour of a
ceiling because Dad flipped the camera the wrong way. Dad is the second
person who causes the delay, the arithmetic quietly lands the narrator
past 9:00, and the last word reverses the whole scene — the garden tour
never showed the garden. Nothing is padded to fill the character budget;
the line stops as soon as the twist lands.

## Run it

```sh
python3 main.py
```

`main.py` uses only the standard library. It validates that the entry is
one line within 155 characters and 155 bytes, writes it to `entry.txt`
inside `$MAKEFUN_OUTPUT_DIR` (falling back to `./output/entry.txt`) with
mode 0644, reads the file back to prove the write is exact, and prints
the character and byte counts.

## Files

- `main.py` — writes and validates the entry line.
- `variants.md` — the 22 internal variants and why this one won.
- `LICENSE` — MIT.
- `.makefun/owner.json` — payout wallet for the entry.
