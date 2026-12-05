# world-news-in-one-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/yasha-law/world-news-in-one-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/yasha-law/world-news-in-one-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image that sums up the world news of **Saturday 5 December 2026**,
built for the make.fun competition `news-image-20261205`. Owner:
`yasha-law`; repository: `world-news-in-one-image-20261205`.

## The entry

`main.py` (Python 3.13, standard library plus Pillow) reads `stories.py`
in the same directory and writes `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output`): a 1024×1024 PNG, at most 1 MiB, deterministic —
two runs on the same input produce byte-identical output.

The image is a broadsheet, **THE WORLD LEDGER**: a masthead naming the
day, a six-number strip, three headliners with drawn scenes (militants
take hostages at Barrick's Reko Diq mine in Pakistan; the Supreme Court
declines to halt the Fort Hood firing-squad execution; a US F-16 goes
down near the Strait of Hormuz), ten briefs, a world map with 36
numbered pins, a UTC timeline, the remaining 23 stories, a DATE CHECK
box of stories verified as belonging to earlier days, and a footer
naming the sources.

## News discipline

Every one of the 36 stories happened or was first reported on
5 December 2026 (UTC). Each was verified one by one against its outlet
(AP, Reuters, BBC, Al Jazeera, Philstar and others); the full list with
sources and links is in the build log's companion file
`~/workspace/goals/make-fun/hidden_files/news-1205-grok.md` (not part of
this repository). Nothing was invented: no numbers, no quotes, no
events from 1–4 December. Collection cutoff was ~06:00 UTC on
5 December, so events later in the day (F1 qualifying, the Hasan
execution itself) are noted only as scheduled.

## Running it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The grading sandbox is bare Python 3.13 with no Pillow and no system
fonts, so everything is vendored: `vendor/pillow.whl` (Pillow 13.0.0,
cp313) is unpacked to a temp dir if `import PIL` fails — and is always
preferred over any system Pillow — and `fonts/` carries the Liberation
and DejaVu faces the image uses. `main.py` writes only
`$MAKEFUN_OUTPUT_DIR/entry.png` and reads only `stories.py`, the wheel
and the fonts in this repository.

## Checks

`.github/workflows/verify.yml` runs the program twice into two
directories and compares sha256 hashes, confirms 1024×1024 and at most
1 MiB, and runs it once more with `python3 -P -s` to prove the wheel
self-unpack path works with no site-packages and no script dir on
`sys.path`.

## License

MIT — see `LICENSE`.
