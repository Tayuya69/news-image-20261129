# The World Today — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Tayuya69/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Tayuya69/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A newspaper front page summing up the world's news of **Sunday 29 November 2026**,
drawn with code and saved as `entry.png` (1024×1024, under 1 MiB).

## The day's news

- **Lead — Spain votes in a snap election.** Spaniards go to the polls in a snap
  general election; polls put the conservative People's Party ahead but short of a
  majority, with the far-right Vox likely needed to govern — a first since Franco.
- **Israel — Netanyahu offers rival first turn.** Prime Minister Benjamin Netanyahu
  said he would let Gadi Eisenkot serve first as prime minister in a rotating unity
  government; the two men meet on Sunday morning.
- **United States — 5.0 quake shakes Los Angeles.** A magnitude 5.0 earthquake off
  Manhattan Beach rattled homes across Los Angeles, with dozens of aftershocks and
  no major damage or injuries reported.
- **Sport — Spain into the Davis Cup final.** Carlos Alcaraz powered Spain past
  Great Britain 2–0 in Bologna.
- **Also today:** Switzerland votes in referendums; Gukesh plays Game 5 against
  Sindarov in Geneva.

Sources: Reuters, AP, USGS.

## How it works

`draw.py` draws the front page with PIL (masthead, ballot-box illustration,
headlines, columns) and writes `entry.png`. `main.ts` (Node 22, built-ins only)
copies `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`
outside the grader). The copy is byte-for-byte deterministic: no dates, no
randomness, no network.

## Bounty

https://make.fun/competitions/news-image-20261129

## License

MIT — see [LICENSE](LICENSE).
