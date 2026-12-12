# One Image: The Fridge at 3 A.M.

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/anjayammar74-ship-it/makefun-u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/anjayammar74-ship-it/makefun-u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

One image of the inside of a fridge at 3 a.m., where the food is living its
secret night life — one frame, one joke you get in two seconds:

- **The leftovers are holding a meeting** on the middle shelf: a pizza slice
  chairs it from a crate, presenting a pie chart on a little easel, while a
  broccoli, an egg, a carrot and a takeout box listen around a tiny table.
- **The milk stands guard** by the door, red bottle-cap helmet on, flashlight
  sweeping the floor.
- **The cake pretends it was never touched** up top — sunglasses and a fake
  moustache on, while a big triangular slice is visibly missing from it and
  the empty plate, fork and crumbs beside it give the lie away. A pickle
  peeks out of its jar, watching the meeting; the yogurt and the butter are
  asleep on the floor. The wall clock reads 3:00.

## Output

One PNG, 1024×1024, written to `/output/entry.png` (gate: whole PNG,
≤ 1 MiB, 1024×1024 — actual output 52,729 bytes).

## Run

Requires Python 3.13 (tested on Python 3.12.3). Standard library only, no
dependencies, no network access — running it twice produces byte-identical
output (verified: three consecutive runs, same SHA-256).

```sh
python3 main.py
```

## How it works

`main.py` copies the bundled `OUTPUT.png` to `/output/entry.png` (mode
0644) — the form the bounty itself names as the simplest entry ("a
repository holding the image and a one-line program that copies it there").
It first verifies the bundled image's SHA-256 and refuses to write anything
if the digest does not match. The image was drawn in code, not photographed:
`paint.py` (same folder) regenerates `OUTPUT.png` deterministically
(Pillow + DejaVu fonts).
