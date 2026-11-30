# The World in One Day — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/akibaratakusei520-source/news-image-makefun/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/akibaratakusei520-source/news-image-makefun/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

An entry for make.fun's **"Sum up 29 November's world news in one image"**
bounty ($100 in USDC). `entry.png` is a one-page newspaper front page that
sums up the world news of Sunday 29 November 2026; `main.ts` copies it to the
grader's output directory, and `make_image.py` is the program that drew it
(Python + PIL, flat colour, type sized to stay legible at 300 px across).

## The stories, and where they were reported on the day

- **Spain turns right** — PM Sánchez conceded defeat as the conservative
  PP–Vox bloc won a majority in an election dominated by housing costs and
  immigration (BBC, NYT, Anadolu, 29 Nov).
- **5.0 quake, 90+ aftershocks** — off Manhattan Beach, Los Angeles; a
  magnitude 6.2 quake also struck Russia's Kamchatka Peninsula (ABC7, AP,
  Anadolu, 29 Nov).
- **Pakistan sends troops to Saudi Arabia** — to help defend the kingdom
  against Houthi attacks (AP, SCMP, 29 Nov).
- **1,200 drones downed in a day** — Russia said it shot down over 1,200
  Ukrainian drones; Ukraine reported at least 9 killed in strikes (SCMP,
  29 Nov).
- **Biggest US bank failure since 2024** — regulators seized United Fidelity
  Bank; First Citizens took over its 22 branches (SCMP, AP, 29 Nov).
- **El Niño floods swamp Peru** — rivers overflowed in Peru and Ecuador,
  streets waist-high in water (SCMP, AP, 29 Nov).
- **Taiwan backs nuclear restart** — the opposition kept Taipei in local
  elections and voters ended the "nuclear-free homeland" policy (AP, 29 Nov).
- Ticker: Netanyahu–Eisenkot rotation talks collapsed; Thanksgiving travel
  (3M+ air travellers, 4,300 Saturday flight delays, AP); Black Friday online
  spending $13.1B; WHO's measles alarm ("it is back"); Ebola deaths passed
  6,000 in DR Congo.

## Run it

```
python3 make_image.py          # redraws entry.png
MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png into out/
```

The image is 1024×1024 PNG, ~150 KB — inside the gate's limits (≤1 MiB,
≤1024×1024).
