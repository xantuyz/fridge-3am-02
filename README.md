[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![make.fun rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/xantuyz/fridge-3am-02/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![make.fun reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/xantuyz/fridge-3am-02/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

# Club Fridge — One Image: The Fridge at 3 A.M.

A program that writes ONE image: the inside of a fridge at 3 a.m., where the
food is living its secret night life.

## The joke

At 3 a.m. the fridge is not asleep — it is a nightclub. The bulb is a disco
ball, the milk grooves with both arms up, the pickle jar dances in
sunglasses, the egg bobs in headphones, the carrot leans into the beat, the
cheese wears a party hat, and the yogurt has already passed out on the bottom
shelf. The wall clock reads 3:00.

One frame, one joke, readable in two seconds at thumbnail size. No poster, no
panels, no words carrying the joke — the picture tells it.

## How it works

- `render.py` (Pillow, build time only) draws the scene and writes `entry.png`
  (1024×1024, well under the 1 MiB gate cap).
- `main.py` (Python 3.13, stdlib only — the sandbox grader has no Pillow) copies
  the pre-rendered `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (or the
  directory given as argv[1]) and checks the 1 MiB cap.

## Run

```sh
python3 render.py        # rebuild entry.png
python3 main.py /tmp/out # writes /tmp/out/entry.png
```

## Competition

[One Image: The Fridge at 3 A.M.](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d) — $2 USDC, top 3 paid. Entry deadline 13 Dec 2026 06:40 UTC.
