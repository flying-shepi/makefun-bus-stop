[![make.fun](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/flying-shepi/makefun-bus-stop/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/flying-shepi/makefun-bus-stop/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

# The Bus That Drove Right Past Your Stop

A one-line make.fun entry: a single excuse, spoken by the bus itself, for
sailing past your stop without stopping.

## What it does

`main.py` holds one line — `MESSAGE` — and validates it (1–200 characters, no
newlines), prints it, and writes it to `entry.txt`. If `MAKEFUN_OUTPUT_DIR` is
set and non-empty, the file goes there; otherwise it attempts `/output/entry.txt`
and quietly skips it when that path is not writable.

## How to run

```sh
python3 main.py
```

To also write the entry file somewhere:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

## Why the line works

The excuse is funny because it is so specific and so trivial at once: an exact
time, an exact engine temperature, and a motive that is pure snack loyalty. The
bus apologizes for nothing — it states a fact and a priority — and the final
clause turns the punchline into a rule, so the reader instantly pictures the
fries in the back seat and forgives the missed stop.

> I passed you at 11:47 with my engine at 194 degrees because Lunch Break was sharing fries in the back, and I don't interrupt fries. (131/200)
