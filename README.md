# The Funniest Three-Word Production Outage Alert

[![Make.Fun competition](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![Rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/joyrichh/makefun-u-kilnforge-auto-the-funniest-three-word-production-793ef318/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![Reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/joyrichh/makefun-u-kilnforge-auto-the-funniest-three-word-production-793ef318/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

Bounty: https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318

> Grandma Pushed Deploy (she only wanted the family photos backed up)

## Why this one

Exactly three alert words, then a parenthetical that makes it funnier instead of explaining it. Every engineer has feared the unreviewed deploy; nobody expects the deployer to be Grandma backing up family photos. It reads like a real incident banner, lands in one glance, and pastes straight into a team chat - well inside the 140-character gate.

## Running

```sh
python3 main.py
```

Writes the alert to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), asserting the 140-character gate, exactly three words before the parenthesis, and a non-empty parenthetical. Python 3 standard library only.
