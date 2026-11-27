# news-26-b247-numbers — The World in One Day: Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b247-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b247-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

Entry for the make.fun bounty **news-image-20261126** — sum up 26 November's
world news in one image. A newspaper front page, "THE WORLD IN ONE DAY",
for **Thursday 26 November 2026**.

## The day in the image

- **Hero 1 — Macy's 100th Thanksgiving parade postponed**, the first weather
  postponement in the parade's history. Gusts to 60 mph ground the balloons;
  the parade moves to Saturday 28 Nov, 08:30 ET.
- **Hero 2 — IRGC claims two tankers hit by mines in Hormuz**, one a
  supertanker carrying 2m barrels. The claim is unverified; UKMTO confirms a
  projectile blast near a tanker west of Dubai.
- **Hero 3 — Markets rebound as the Trump tariff salvo lands softer than
  feared**: STOXX 600 +1.6%, MSCI +0.4%; the new tariffs on 14 partners will
  not stack on July's.
- **38 stories in total** across 6 regions (Europe 9, Middle East 9,
  Americas 9, Asia-Pacific 5, Business 5, Africa 1), each with its source and
  a C / R / CL confidence badge; a world map with numbered pins; an ALSO
  TODAY list; a DATE CHECK box for stories from other days (COP31 failed
  22 Nov, Cartagena hostages freed 25 Nov, Huawei convicted 24 Nov, Belgium
  general strike 23 Nov, Nvidia shares -3.91% at the Wednesday close,
  25 Nov); and a HOW SURE legend.

## Files

- `main.py` — standard-library-only entrypoint; copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` with `shutil.copyfile`.
- `gen.py` — build-time renderer (Pillow) that draws `entry.png`.
- `entry.png` — the submitted image, 1024x1024, under 1 MiB.

## How it was verified

- `gen.py` asserts its own layout before saving: the date title is the
  largest text on the page; the 6-number strip is present; every card has
  art at least 40% of its height; the map is dotted/tan (not a green
  schematic); the DATE CHECK box has a red border; the HOW SURE legend is
  present; every card carries a source; and no banned cross-date story or
  figure (COP31, Shenzhou-24, Cairo tanker, Cartagena, 186/161/720) appears
  as 26 November news.
- `main.py` is standard-library only and was checked in a clean virtual
  environment without Pillow: it exits 0, the output bytes match the repo
  image, and the output file mode is 0644.

## Run

```sh
python3 gen.py            # rebuild entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # write out/entry.png
```

## Sources

Reuters, AP, BBC, CNN, AFP, KCNA, ONS, UKMTO, FCC, Al Jazeera.
