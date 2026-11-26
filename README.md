<div align="center">

<img src="assets/logo.png?v=1" width="280">

**News Image 26 November 2026 — one poster summing up the day's world news**

[![Python](https://img.shields.io/badge/Python-0A1931?style=for-the-badge&labelColor=FF7A00&color=0A1931)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-0A1931?style=for-the-badge&labelColor=FF7A00&color=0A1931)](LICENSE)
[![By Kontenlaris Studio](https://img.shields.io/badge/By-Kontenlaris%20Studio-0A1931?style=for-the-badge&labelColor=FF7A00&color=0A1931)](https://github.com/kontenlaris-studio)

</div>

# News Image 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/kontenlaris-studio/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/kontenlaris-studio/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A program that sums up the world's news of Thursday 26 November 2026 in one
image. It renders a deterministic 1024×1024 PNG poster — masthead, one lead
story, five more stories, sources footer — and writes it to
`/output/entry.png` (also saved as `artwork.png` in this repository).

## The six stories (verified against Reuters / BBC / AP, 26 Nov 2026)

1. **Middle East (lead)** — Houthi strikes hit Saudi Aramco refineries at
   Jazan and Ras Tanura; Brent crude climbs to $94.81.
2. **Kuwait** — Iranian drone attack kills two Italians, technicians for a
   Rheinmetall unit.
3. **Trade** — Trump unveils new tariffs of up to 20% on 14 trading partners.
4. **Washington** — Trump's Thanksgiving message lashes out at foes and
   immigrants; he demands a probe of pre-election GDP data.
5. **Ukraine** — Russia hits two grain ships off Odesa; Krasnodar refinery
   ablaze after a drone attack.
6. **Asia** — North Korea temporarily halts KN-23 missile shipments to Russia.

## Run

```sh
python3 main.py   # writes /output/entry.png and artwork.png
```

Pure stdlib + Pillow, no network, no clock, no randomness — two runs write
byte-identical PNGs.

## Competition

Entry for [Sum up 26 November's world news in one image](https://make.fun/bounty/news-image-20261126)
on [make.fun](https://make.fun).
