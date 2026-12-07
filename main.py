#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
exactly one exact BTC price in USD for the Binance BTC/USDT daily close
on 7 December 2026, plus one sentence of concrete reasoning.

Reasoning (market data as of 2026-12-07 ~04:40 UTC):
- BTC is trading near $47,150 (sources $46,900-$47,300), up ~7% in 24h
  after a -37% month — a sharp relief rebound, not a fresh uptrend.
- The December 6 close was about $46,400-$47,200, so the rebound has
  already reclaimed that level; holding above it into the close is the
  base case, not a stretch.
- Today's range so far is $45,867-$47,509, so the intraday high is a
  natural ceiling: buyers who chased the bounce take profit there.
- Best unbiased call: the close lands just under the intraday high,
  holding the rebound — $47,200, a deliberate to-the-dollar number tied
  to the two checkable levels above, not a round figure.

Python 3.13 standard library only. No network, no secrets.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin closes at $47,200 as its 7% rebound holds above the $46,400 "
    "December 6 close and stalls just below the $47,509 intraday high on "
    "profit-taking into the Binance daily close."
)


# The competition gates entry.txt at 1-240 characters. Enforced here so
# an over-long call fails loudly at build time, not on the server.
MAX_CHARS = 240


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(ENTRY)} chars, gate allows 1-{MAX_CHARS}"
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
