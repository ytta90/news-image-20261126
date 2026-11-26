# The World in One Day — 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/ytta90/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/ytta90/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page summing up the world's news of
Thursday 26 November 2026, built for the make.fun bounty
`news-image-20261126`.

## The day's stories

- **Lead — America opens a new tariff front.** Washington proposes
  duties on 14 trading partners over excess factory output — China, the
  EU, Japan and India named, with rates up to 35%.
- **Houthis hit Saudi refinery.** Missiles and drones strike Ras Tanura
  and Saudi ports; Iran claims mines hit tankers near Hormuz.
- **Kyiv hit as airbase is struck.** Russian ballistic missiles wound
  seven in Kyiv; Ukraine says five Russian jets destroyed at Savasleyka.
- **Cairo tanker fire kills 31.** A fuel tanker overturns and burns on
  the ring road; about 21 more people are hurt.
- **Nine killed in Gaza strikes.** Overnight strikes kill nine,
  including the Hamas deputy education minister.
- **SpaceX wins satellite approval.** The FCC authorises the Starmind
  constellation of orbital data centres.
- **RAM prices triple.** AI data centres swallow supply, squeezing PC
  buyers ahead of Black Friday.
- **Also today:** Russia approves its biggest post-Soviet military
  budget; Israeli judges urge prosecutors to drop the Netanyahu bribery
  case; Solomon Islands signs a security treaty with Australia; the Ebola
  toll in DR Congo passes 12,000 cases; the Earth runs 2°C above
  pre-industrial levels for a sixth straight day.

## How it works

`render.py` draws the front page with Pillow (deterministic: the same
script always writes the same PNG). `main.ts` copies the finished
`entry.png` to the output directory — no network, no randomness.

Rebuild the image:

```sh
python3 render.py
```

Run the entry (Node 22):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

The output is a 1024×1024 PNG under 1 MiB at `out/entry.png`.

## License

MIT — see `LICENSE`.
