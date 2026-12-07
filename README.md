[![make.fun](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/Hasanrdp/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/Hasanrdp/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

# Christmas Day Bitcoin Call: $52,000

A tight Bitcoin outlook for the
[make.fun Christmas Day Bitcoin Call competition](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e):
where BTC stands now, the few drivers that actually matter into the end of
2026, and one Christmas Day price call with a range and a stated confidence.

## The call

> Bitcoin trades near $48,000 on 7 December, up 9% in a day after a $40,800
> low on 5 December. The damage is real: BTC is down 38% in 30 days and 47%
> in 2026, and US spot ETFs have lost $1.38bn in December's first four
> sessions after a record $6.2bn November outflow, IBIT for $1.13bn of it.
> But the forced selling looks spent: the 10-session outflow streak broke on
> 2 December, the bounce reclaimed $47,000, and post-halving issuance is just
> 450 BTC a day. With 18 days to Christmas and holiday liquidity thinning,
> the balance favours a grind higher over another washout.
>
> Call: $52,000 on Christmas Day 2026. Range $44,000–$58,000. Confidence
> 55%. Wrong if spot ETFs print three straight days of outflows above $500m,
> or BTC closes below $43,000 — then $38,000 follows fast.

774 characters, 778 bytes — inside the competition's 1–800 character gate.

## Why this call

The case is built from checkable figures, all as of 7 December 2026: the
price levels and dates of the crash and the bounce ($40,800 low on 5 December,
$48,000 on 7 December), the 30-day and year-to-date returns, and the US spot
ETF flow table (December -$1.38bn over four sessions, November a record
-$6.2bn, the 10-session outflow streak ending 2 December). The call commits
to one headline price, a range and a confidence, and names the two events
that would prove it wrong, so the forecast can be judged on Christmas Day.

## How it works

`main.py` (Python 3, standard library only) writes that one text to
`/output/entry.txt` — or `$OUTPUT_DIR/entry.txt` when that is set, for local
testing. No network, no randomness, no clock, so every run writes the exact
same 778 bytes. The program pins the text's expected character count, byte
count and SHA-256 hash and asserts them before writing, and enforces the
competition gate on itself (1 to 800 characters, not only whitespace).

```sh
mkdir -p out && OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```
