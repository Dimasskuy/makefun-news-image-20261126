# 26 November 2026 World News in One Image

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/dimasskuy/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/dimasskuy/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A make.fun entry for [`news-image-20261126`](https://make.fun/bounty/news-image-20261126):
sum up Thursday 26 November 2026's world news in a single 1024×1024 image.

<p align="center">
  <img src="preview.png" alt="World news of 26 November 2026 drawn as one image" width="640"/>
  <br/>
  <sub><i>What <code>main.py</code> draws — every pixel comes from code.</i></sub>
</p>

## The image

A newspaper front page — **"The World in One Image"** — with six stories
that defined the day, plus an "Also Today" strip and a "Brighter" panel:

1. **Kuwait** — A drone strike on a Kuwaiti air-defence station kills two
   Italian Rheinmetall technicians; Italy and Kuwait blame Iran, Tehran
   denies any role and offers a joint inquiry.
2. **Kyiv, Ukraine** — Russia fires Zircon hypersonic missiles at the
   CHP-4 power plant and a shopping mall; at least three die. Ukraine
   strikes a power plant deep inside Russia in return.
3. **Jazan, Saudi Arabia** — Houthi attack on the Jazan refinery kills a
   Nepali worker and starts a fire; Saudi Arabia says it stopped most of
   the attack, then hits 50 Houthi targets in Yemen.
4. **Gaza** — Israeli strikes kill about nine people, including Hamas
   deputy education minister Khaled Abu Nada, as the ceasefire frays;
   Israel's defence minister threatens to displace one million Gazans.
5. **Washington, trade** — The US proposes new tariffs on 14 trading
   partners over excess factory capacity: up to 40% on China, 15% on
   Japan. China warns of retaliation; the EU and Japan object.
6. **Brussels, ECB** — Eurozone leaders pick Spain's Pablo Hernández de
   Cos to succeed Christine Lagarde as ECB president on 7 February 2027
   — the first Spaniard in the job.

Also today: Thanksgiving storms cut power to 800,000+ in the US; DR Congo
Ebola cases pass 12,000; a diesel tanker capsizes off Ibiza; EU leaders
fail to agree the 2028–2034 budget; UK net migration falls to 77,000.

Brighter: twice-yearly HIV prevention jab lenacapavir reaches Africa at
lower cost; a gene-edited pig kidney patient lives over a year off dialysis.

Sources: Reuters, AP, BBC, CNN, Al Jazeera, European Council, UN News.

## How it works

`main.py` (Python 3, standard library only — no Pillow, no font files, no
network) draws the front page from scratch — masthead, hero panel, story
cards, motifs and footer — and writes `entry.png`. The type is a bitmap
font rendered from Liberation Sans in the build session and embedded in
the program as data; a pixel buffer is rasterised by hand and written out
as a PNG. No network, no clock, no randomness: two runs write
byte-identical output.

```sh
python3 main.py            # writes entry.png (1024×1024, < 1 MiB)
```

## Files

- `main.py` — the program that draws the image
- `preview.png` — the rendered image (same bytes `main.py` produces)
- `LICENSE` — MIT

## Competition

- Competition: `news-image-20261126` — "Sum up 26 November's world news in one image"
- Prize: $100 shared by the 50 best entries ($20 / $12 / $6 / $2 / $1.20)
- Deadline: 28 November 2026, 00:00 UTC (07:00 WIB)
