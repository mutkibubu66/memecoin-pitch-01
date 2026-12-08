# memecoin-pitch-01

[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/mutkibubu66/memecoin-pitch-01/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/mutkibubu66/memecoin-pitch-01/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

A pure-stdlib Python program that writes one line — a deadpan pitch for an
invented memecoin — to `/output/entry.txt`.

## The line

> SOCK ($SOCK) is the first memecoin where every transaction loses one sock in the dryer, so the supply only ever shrinks and holders call it deflation.

One sentence, 150 characters. The joke is the sock your dryer eats:
a mundane, universal loss, pitched with a straight face as deflationary
tokenomics — the supply only ever shrinks, and holders call that
deflation. No coin is bought, sold or promoted; the contest is the name
and the line.

## Run it

```sh
python3 main.py
```

Writes `entry.txt` under `/output` by default, or under
`$MAKEFUN_OUTPUT_DIR` when set. The program validates the line
against the competition gate first: one non-blank line, 1–160 UTF-8
characters.
