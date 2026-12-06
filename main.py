#!/usr/bin/env python3
"""Write the ETH forecast for Monday 7 December 2026 to /output/entry.txt.

Forecast for Monday 7 December 2026, written on Sunday 6 December 2026
from that day's tape: ETH near $1,390 after Friday's flush to $1,300,
Friday's $600M liquidation cascade, the $1,300-$1,312 zone held twice,
and spot-ETF outflows decelerating ($155M Thursday, $70M Friday) ahead
of the Fed's 9 December meeting. The text must stay inside the gate:
1-600 characters, UTF-8, not only whitespace.
"""

# One forecast, two sentences: the call and its mechanism, then the
# flow evidence and the precise invalidation level.
FORECAST = (
    "ETH bounces toward $1,480 on Monday: Friday's $600 million "
    "liquidation cascade flushed leveraged longs - the largest long "
    "wipeout in a year - and the $1,300-$1,312 zone held on both Friday "
    "and Sunday, so forced selling is exhausted and dip buyers plus "
    "short-covering into the pre-Fed lull do the lifting. ETF selling is "
    "already decelerating ($155 million out Thursday, $70 million "
    "Friday), and the call is wrong on a daily close below $1,300, the "
    "Friday wick low."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
