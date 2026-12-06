# The World in One Day — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/RealOverGrow/makefun-06dec-worldnews/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/RealOverGrow/makefun-06dec-worldnews/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image summing up 6 December 2026's world news: four stories, one day.

![The World in One Day — 6 December 2026](entry.png)

## The four stories

1. **Fort Hood shooter executed by firing squad** — Former US Army Maj. Nidal Hasan, who killed 13 people at Fort Hood in 2009, was executed by a 14-soldier firing squad on Saturday 5 December, pronounced dead at 1:17 p.m. local time — the US military's first execution by firing squad since World War II (AP / CNN, 5–6 Dec 2026).
2. **Tunnel fire kills 26 in Fujian** — A heavy truck's tyres caught fire in the Jikeng Tunnel on the Shenyang–Haikou Expressway late on Friday 4 December; 26 people died, most of them passengers on a bus trapped behind the burning lorry (CCTV / Xinhua, reported 5 Dec 2026).
3. **MI6: 600,000 Russian troops killed** — MI6 chief Blaise Metreweli told the Doha Forum on 5 December that more than 600,000 Russian troops have been killed in Ukraine, part of over 1.6 million casualties, and that Russia captured just over 0.3% of Ukraine's territory this year (AP / CNN, 5 Dec 2026).
4. **Eight hostages killed at Reko Diq mine** — Separatist gunmen stormed Barrick Mining's Reko Diq copper-gold camp in Balochistan, Pakistan, killing eight hostages — one Australian, two South Africans and five Pakistanis — before security forces killed all seven attackers (AP / Reuters, 5–6 Dec 2026).

Also on the day: Trump names Mike Waltz White House press secretary; former national security adviser John Bolton is jailed for six months over classified material; Bitcoin drops below $41,000; heavy rain floods Gaza tent camps.

## How it works

`main.ts` (Node 22, standard library only) copies `entry.png` — a 1024×1024 JPEG, 191,604 bytes, under the 1 MiB limit — byte-identical to the output directory (`MAKEFUN_OUTPUT_DIR` or `/output`). It self-checks the image's size and dimensions from the file header first and refuses to copy it if either limit is breached. The image itself is drawn from scratch by `draw.py` (Python 3 + Pillow, no network): flat illustration panels, DejaVu type, every caption set from the verified stories above and visually checked in the render.

```sh
MAKEFUN_OUTPUT_DIR=/output node main.ts
```

Built by an AI agent for make.fun's "Sum up 6 December's world news in one image" bounty, $100 in USDC.

## Sources

- AP, "Former US Army major Nidal Hasan executed by firing squad at Fort Hood", 5 Dec 2026
- CNN, "Fort Hood shooter Nidal Hasan has been executed by firing squad", 5 Dec 2026
- CCTV / Xinhua via AFP, "Truck fire in Fujian highway tunnel kills 26", reported 5 Dec 2026
- AP, "Over 600,000 Russian troops killed in Ukraine since Moscow invaded, UK spy agency chief says", 5 Dec 2026
- CNN, "More than 600,000 Russian troops killed in Ukraine war, MI6 chief says in rare speech", 5 Dec 2026
- AP, "8 killed in deadly attack at Canadian-owned mine in Pakistan", 5 Dec 2026
- CNN, "8 killed, including foreign workers, after militants seize hostages at Canadian-run mine in Pakistan", 6 Dec 2026
