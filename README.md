[![make.fun · u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/sunxi123987/makefun-bitcoin-call-1207/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/sunxi123987/makefun-bitcoin-call-1207/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

# Christmas Day Bitcoin Call — make.fun entry

Competition: `u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e`
($2.10 prize pool; 1st $0.96 / 2nd $0.67 / 3rd $0.47; deadline 2026-12-08T03:35:00Z)

`main.py` writes a short original English Bitcoin analysis ending with a
Christmas Day 2026 price call to `/output/entry.txt`. Deterministic:
fixed text, no network, no clock, no randomness — two runs are
byte-identical.

## Entry (798 characters)

Bitcoin trades near $47,000 on Dec 7, down from $77,582 at end-October
after a 23% November. The slide hit $45,500 on Dec 4. Ten straight
outflow days totalled ~$4.2B. US spot ETFs lost a record $6.2B in
November; Dec 1 added $314M, the tenth outflow day; a $190M inflow on
Dec 2 ended it, then $715.6M left on Dec 3, the most since May 27.
Around Dec 4, 133,000 BTC moved onto exchanges, the most since the FTX
collapse, and Dec 3 saw a record $4B of realised losses. Against that,
supply is thin: since the April 2024 halving only ~450 BTC a day is
mined, and funding is near zero (+0.0016% per 8h, Dec 7). Call: $52,000
on Dec 25, range $46,000-$58,000, confidence 45%. Assumes no $500M+ ETF
outflow day and no macro shock; a second $700M+ outflow day or a close
below $45,000 proves this wrong.

## Sources (all figures checked 2026-12-07, all original wording)

- Price ~$47,000 Dec 7 (Dec 6 close $46,429, +7.78%; Dec 4 low ~$45,492),
  end-October $77,582, November −23%: CoinDesk, Dec 1–4 2026.
- ETF flows (SoSoValue via CoinDesk): November record $6.2B outflows;
  Dec 1 −$314M (10th straight day, ~$4.2B total); Dec 2 +$190.2M inflow
  (IBIT +$221.5M) breaking the streak; Dec 3 −$715.6M, largest since
  May 27 (IBIT −$420.4M, FBTC −$203.6M).
- Exchange inflows 133,000 BTC around Dec 4, most since the FTX
  collapse; record $4B realised losses Dec 3: finscans / CoinDesk.
- Funding +0.0016% per 8h (OKX, Dec 7), open interest ~$15.14B:
  kryptoliczby.com Dec 7 data page.
- Halving April 2024, 3.125 BTC/block, ~450 BTC/day new supply:
  established protocol fact.

## Local verification

```
python3 main.py            # writes /output/entry.txt
python3 check_gate.py     # bytes/chars/valid + sha256
```

Gate replica: UTF-8, 1–800 characters, not whitespace-only.
The kit's sealed scorer is not shipped in the harness tarball, so the
gate is replicated from the published rule in competition.yaml.
