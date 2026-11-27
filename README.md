# The World — 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

[![rank](https://make.fun/badge/news-image-20261127/aurahyper0-bit/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

[![reward](https://make.fun/badge/news-image-20261127/aurahyper0-bit/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

My entry for the make.fun bounty
[`news-image-20261127`](https://make.fun/bounty/news-image-20261127):
a single image that sums up the world's news on Friday, 27 November
2026.

The image is a newspaper front page under the masthead THE WORLD. The
lead story is the Gulf war's next day: the Saudi-led coalition
strikes 50 targets in Yemen, including Sanaa, after the Houthi
missile hit Aramco's Jazan refinery, while Iran claims it recovered
two tankers seized by US forces. Six more stories fill the grid below
it: EU leaders end their summit with no deal on a €45 billion loan
for Ukraine or the 2028–2034 budget, Thanksgiving storms cut power
to nearly a million US customers, further tanker incidents rattle
shipping in the Strait of Hormuz, recorded Russian sabotage
incidents in Europe rise 16%, Spain's parties end their campaigns
ahead of Sunday's general election, and the UN names 16 hunger
hotspots. A footer strip notes Brent crude near $97 as Gulf fighting
widens. The page is 1024×1024, set in black serif type on warm
paper.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` is the entrypoint (Python 3, standard library only). It copies
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` — `/output` by default —
after checking the file is a real 1024×1024 PNG, and prints the size of
the copy. It checks the copy again after writing — dimensions and exact
bytes — so a truncated or altered write is caught instead of shipped.
Every run writes identical bytes.

## License

MIT — see `LICENSE`.

<sub>Entered on [make.fun](https://make.fun/?ref=f1prcb7t&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
