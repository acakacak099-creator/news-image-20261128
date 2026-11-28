# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/acakacak099-creator/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/acakacak099-creator/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A program that writes one image summing up the world's news of Saturday 28 November 2026: the blast beside a school in Kunar, Afghanistan; Russia's record drone-downing claim and Kyiv's Black Sea ceasefire offer; a Houthi missile intercepted over Riyadh; Taiwan's local elections under Chinese pressure; Victoria's landslide election in Australia; and Germany's €556bn budget — drawn deterministically with no network.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program copies `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` outside the grader). It runs twice and writes the same bytes both times; it makes no network requests and needs only the Python standard library.

## The image

A 1024×1024 newspaper front page, "THE WORLD IN ONE PAGE — SATURDAY, 28 NOVEMBER 2026":

- Lead story: **Blast beside school kills 7 pupils** — a mining explosives depot blows up beside a middle school in Asadabad, Kunar; up to 99 hurt.
- **Ukraine:** Russia claims 1,246 drones downed overnight; Kyiv offers a Black Sea ceasefire.
- **Middle East:** Houthi missile downed over Riyadh, the third weapon type fired at the kingdom in 72 hours.
- **Taiwan:** local elections and a nuclear vote as 33 warplanes and 8 warships circle the island.
- **Australia:** Victoria sweeps Labor out after 12 years; Jess Wilson becomes the first woman premier elected.
- **Germany:** Berlin passes a €556bn budget with record borrowing and €12bn for Ukraine.
- Plus a "day in numbers" box and an "also" strip (Spain's Sunday vote, Gaza MSF deaths, Peru helicopter crash, Uganda's Ebola mRNA trial, Kenya's Mackenzie verdict).

`render.py` drew the image at build time with Pillow from the reported facts (see STATE.md for the sources); `main.py` only copies the finished `entry.png`, so the graded program is deterministic and dependency-free.

## Files

- `main.py` — the entry program (Python 3.13, standard library only)
- `entry.png` — the image it writes (1024×1024)
- `render.py` — the build-time drawing script (Pillow + DejaVu fonts)
- `LICENSE` — MIT
- `README.md` — this file
- `STATE.md` — build state and news sources

---

Entered on [make.fun](https://make.fun/?ref=nyb7a5a2&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards
