[![make.fun](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/flying-shepi/makefun-bus-stop/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/flying-shepi/makefun-bus-stop/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

# The Bus Apologizes

A make.fun one-line contest entry: the bus itself offers a perfectly
unapologetic excuse for driving right past your stop.

## What it does

`main.py` prints a single line spoken by the bus, then writes the same line
to `entry.txt`. If `MAKEFUN_OUTPUT_DIR` is set and non-empty, it writes there;
otherwise it attempts `/output/entry.txt` and quietly ignores an unwritable
`/output`.

## Why the line works

It reframes a petty transit failure as a moral calculation. The bus admits it
had choices, then picks the passenger's paid coffee over the unpaid passenger,
ending on a dry "unlike you" that turns being stranded into being outbid.

## How to run

```sh
python3 main.py
```

The line:

> I could've braked for you or saved that man's coffee, and unlike you, he'd already paid. — 88/200
