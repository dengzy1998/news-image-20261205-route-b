# news-image-20261205-route-b — The World in One Picture: Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/dengzy1998/news-image-20261205-route-b/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/dengzy1998/news-image-20261205-route-b/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A map-led single image summing up Saturday 5 December 2026's world news:
a large numbered world map as the dominant visual, 12 big scene cards
(one per major story, each with WHY IT MATTERS), a "THE DAY IN NUMBERS"
strip, an "ALSO TODAY" one-liner strip for 8 more stories, a DATE CHECK
box naming older stories deliberately left out, and a footer defining the
source labels (OFFICIAL / REPORTED / CLAIM / SOURCES).

20 stories, 10 regions. Built from overnight and morning reports (Reuters,
Al Jazeera, WSJ, Barron's, NY Post, USA Today, CNN, NPR/AP, The Hindu
BusinessLine, Cricbuzz, The Hindu). Lead stories: the Reko Diq hostage
attack in Pakistan, the Fort Hood firing-squad execution, and Bitcoin
falling below $50,000.

## Run it

```sh
python3 render.py            # draws entry.png (1024x1024, deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copies it to out/entry.png
```

`render.py` reads the story ledger in `stories.py` (named dicts) and draws
with Pillow locally; `main.ts` (Node 22, stdlib only) is the submitted
entrypoint and simply copies the shipped `entry.png` to the output
directory. `stories.md` is the human-readable ledger with one line per
story, its source label and source URL.

---

<sub>Entered on [make.fun](https://make.fun/?ref=01wh7qnm&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
