# ETH Tomorrow: Sharpest Price Call

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/nyaa-desu/makefun-eth-call-20261206/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/nyaa-desu/makefun-eth-call-20261206/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

A deterministic program that writes one short ETH forecast for tomorrow
(Monday 7 December 2026) to `/output/entry.txt`: a price call, a thesis
grounded in the weekend's tape, and an explicit invalidation level.

## The call

> ETH bounces toward $1,480 on Monday: Friday's $600 million liquidation
> cascade flushed leveraged longs — the largest long wipeout in a year —
> and the $1,300–$1,312 zone held on both Friday and Sunday, so forced
> selling is exhausted and dip buyers plus short-covering into the pre-Fed
> lull do the lifting. ETF selling is already decelerating ($155 million
> out Thursday, $70 million Friday), and the call is wrong on a daily
> close below $1,300, the Friday wick low.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (463 characters). No network, no clock, no
randomness, no environment reads — every run produces byte-identical
output. Verified locally by running the program twice and diffing the
outputs; the entry also runs clean as the unprivileged scoring user with
stale files already present in the output directory.

## License

MIT — see [LICENSE](LICENSE).
