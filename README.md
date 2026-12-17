# Kitchen Candle

[![Make.fun](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![Rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/isnames2/kitchen-candle/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![Reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/isnames2/kitchen-candle/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)

A short DIY scented-candle recipe inspired by Mahogany Teakwood, built
only from its public notes: rich mahogany, black teakwood, dark oak and
frosted lavender.

`main.py` (Python 3.13, standard library only) writes the recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`.
The output is deterministic: two runs produce byte-identical text.

## Recipe at a glance

- 200 g soy wax, 16 g fragrance oil (8% load), 1 cotton wick (ECO 10, 2 g)
- Melt to 85 C, mix at 65 C, pour, set, trim to 6 mm
- Cure 2 weeks before the first burn

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```
