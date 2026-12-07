#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun entry.

Writes a short, original English Bitcoin analysis ending with a
Christmas Day 2026 (Dec 25) price call to /output/entry.txt.
Deterministic: fixed text, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on Dec 7, down from $77,582 at end-October "
    "after a 23% November. The slide hit $45,500 on Dec 4. Ten straight "
    "outflow days totalled ~$4.2B. US spot ETFs lost a record $6.2B in "
    "November; Dec 1 added $314M, the tenth outflow day; a $190M inflow on "
    "Dec 2 ended it, then $715.6M left on Dec 3, the most since May 27. "
    "Around Dec 4, "
    "133,000 BTC moved onto exchanges, the most since the FTX collapse, and "
    "Dec 3 saw a record $4B of realised losses. Against that, supply is "
    "thin: since the April 2024 halving only ~450 BTC a day is mined, and "
    "funding is near zero (+0.0016% per 8h, Dec 7). Call: $52,000 on Dec 25, "
    "range $46,000-$58,000, confidence 45%. Assumes no $500M+ ETF outflow "
    "day and no macro shock; a second $700M+ outflow day or a close below "
    "$45,000 proves this wrong."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
