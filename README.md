# 03:07 Status: Tuition

[![make.fun · u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![rank](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/yuyan5319-crypto/makefun-u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![reward](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/yuyan5319-crypto/makefun-u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)

An original one-line status update for the make.fun Funniest 3 AM
Trading Bot Status Line bounty. `main.py` writes a single line, under
140 characters, to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (else
`/output`): the overnight ping of a bot that has watched a losing SOL
long all night, renamed the position, and handed the exit decision
back to its sleeping human's alarm clock.

The program self-checks before writing: length within the 1-140
character gate, exactly one line, one sentence (counting only
sentence-ending punctuation followed by whitespace or end of text),
and a read-back comparison so what is on disk is what was intended.
Pure Python standard library, no network, deterministic.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```
