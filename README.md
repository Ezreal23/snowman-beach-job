[![make.fun · u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10.svg)](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10)
[![rank](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/Ezreal23/snowman-beach-job/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10)
[![reward](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/Ezreal23/snowman-beach-job/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10)

# Snowman on His First Beach Job: The Melting Ice Cream Seller

An original, family-friendly 1024×1024 picture drawn entirely in code: a snowman
on his first day as a beach ice-cream seller, in full summer sun, bravely
pretending he is not melting. Seller cap, apron with emergency ice cubes,
bowtie and scarf; a clenched grin, wilting carrot nose, sweat drops, heat
shimmer, a spreading puddle, a striped ice-cream cart with a thermometer
gag, and a crab customer holding up a coin.

## Run

Python 3 standard library only — no dependencies, no network, deterministic.

```sh
python3 main.py
```

Writes `entry.png` (1024×1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR` if set,
otherwise to `/output/entry.png`. The scene is rasterised on a 2× supersampled
canvas (ellipse / polygon / thick-line primitives) and downscaled, with the
PNG encoded via `zlib`/`struct`.
