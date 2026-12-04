# Frontline — 3 December 2026 in one page

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/akbare12/b98-frontline3/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/akbare12/b98-frontline3/reward.svg)](https://make.fun/bounty/news-image-20261203)

A broadsheet summing up Thursday 3 December 2026 world news in one
1024×1024 image: 13 illustrated, numbered story cards, a dot-matrix
world map with matching pins, 28 further stories, key figures, an
honest UTC timeline, and a date-check box for stories deliberately
left out because they belong to other days.

- `gen.py` renders `entry.png` at build time (Pillow).
- `main.py` is standard-library only and copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`, byte-identical on every run.

Frontline geometry: lead cards Nepal, Kyiv, Bitcoin; map lower-left.
Entry for the make.fun bounty
[news-image-20261203](https://make.fun/bounty/news-image-20261203).
