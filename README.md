# world-news-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/ahk010/world-news-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/ahk010/world-news-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A Python program that sums up 6 December 2026's world news in one 1024x1024 image: six editorial panels (Russia, Space, Markets, Middle East, Africa, Europe), a BY THE NUMBERS strip and an ALSO TODAY footer.

## Run it

python3 tools/compose.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
python3 tools/test_entry.py

---

<sub>Entered on [make.fun](https://make.fun/?ref=xrpnchab&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>

## Checks

- entry.png is 1024x1024 and ≤1 MiB; sha256 stable across runs
- Block last-y coords: photos=498, headlines=810, numbers=882, also=929, footer=1000
- No overlap; layout fits within 1024 height
