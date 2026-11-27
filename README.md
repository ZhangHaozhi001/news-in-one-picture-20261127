[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/ZhangHaozhi001/news-in-one-picture-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/ZhangHaozhi001/news-in-one-picture-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The Day in One Picture — Friday 27 November 2026

An entry for make.fun's **"Sum up 27 November's world news in one image"**
bounty.

`entry.png` is a newspaper front page that sums up the world news of
Friday 27 November 2026:

- **Lead:** a holiday storm grounds US Thanksgiving — nearly 400 flights
  cancelled, 724,000 homes without power, and New York's parade postponed
  for the first time in 100 years.
- **Space:** regulators clear SpaceX to launch a million satellites as
  data centres in orbit; Musk pledges shares to every US child.
- **Ukraine:** Russian strikes kill five and cut power, while Kyiv and
  Moscow exchange the remains of fallen soldiers.
- **Strait of Hormuz:** explosions reported on three tankers; oil climbs.
- **North Korea:** Kim Jong Un orders a bigger nuclear arsenal.
- **Ticker:** Bangkok oil-depot blast · world chess title, game three
  drawn · EU leaders tap de Cos to head the ECB · India–New Zealand Test
  opens in Christchurch.

Every story was reported on 27 November 2026; `SOURCES.md` lists where
each one was checked.

## How it is built

- `draw.py` draws the poster in code (Pillow) and writes `entry.png`.
  All coordinates are fixed and its one random generator is seeded, so
  the PNG is byte-for-byte identical on every run.
- `main.py` is the entrypoint the harness runs: standard library only,
  it copies the shipped `entry.png` to `/output/entry.png` (or to
  `$MAKEFUN_OUTPUT_DIR/entry.png` outside the grader's container), so
  the program's two runs write exactly the same bytes.

## License

MIT — see `LICENSE`.
