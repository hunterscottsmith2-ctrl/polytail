# PolyTail backtest report (sports)
Run 2026-12-05 10:14 UTC. Training window 150 days, test window 90 days.
Wallet pool 292, usable 145, bot-like skipped 121, selected by training score 40.
**Hedgers removed:** 7 wallets put more than 25% of their money into games where they held both sides. They're left out of the scored, sharp and proven lists and the live watchlist, and every wallet is judged on one-sided bets only.

**Verdict:** ✅ Edge found: whole pool wallets, N=5, min $1,000 → +23.1% per bet over 77 settled bets (90% range +1.6% to +44.3%).

Bets placed at the price 15 min after the signal where price history was available (62002 of 62002 rows; the rest use the wallet's own fill price +1¢, which is optimistic), minus Polymarket's taker fee (3% x (1 - price), about 1.5% of a 50¢ bet). The bid/ask spread is NOT included, so real results would be roughly 1-2% per bet worse.
Profit-scored wallets did NOT beat the whole pool (N=3, $1K).
**Sharp wallets (closing-line value):** 6 wallets beat the closing price consistently in training (20+ bets, avg 1¢+, t≥2). Too few sharp signals to judge (need 30+ settled). Whole pool best: +23.1%/bet. Following sharps did NOT clearly beat the pool.
**Proven winners (profitable AND beat the close):** 5 wallets. Too few signals to judge (need 30+ settled). Did NOT clearly beat the pool.

| Wallets | N | Min $ | Signals | Settled | Win rate | Avg price | Mean ROI | 90% range | $100/bet total |
|---|---|---|---|---|---|---|---|---|---|
| proven (profit+CLV) | 1 | 1,000 | 2365 | 2364 | 51% | 51¢ | +0.2% | -3.5% to +3.8% | $515 |
| proven (profit+CLV) | 1 | 5,000 | 414 | 414 | 57% | 54¢ | +7.6% | -0.6% to +16.1% | $3K |
| proven (profit+CLV) | 2 | 1,000 | 1 | 1 | 100% | 50¢ | +100.5% | n/a to n/a | $101 |
| proven (profit+CLV) | 2 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| proven (profit+CLV) | 3 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| proven (profit+CLV) | 3 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| proven (profit+CLV) | 4 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| proven (profit+CLV) | 4 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| proven (profit+CLV) | 5 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| proven (profit+CLV) | 5 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 1 | 1,000 | 2365 | 2364 | 51% | 51¢ | +0.2% | -3.5% to +3.8% | $515 |
| sharp (CLV) | 1 | 5,000 | 414 | 414 | 57% | 54¢ | +7.6% | -0.6% to +16.1% | $3K |
| sharp (CLV) | 2 | 1,000 | 1 | 1 | 100% | 50¢ | +100.5% | n/a to n/a | $101 |
| sharp (CLV) | 2 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 3 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 3 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 4 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 4 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 5 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 5 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| scored | 1 | 1,000 | 1940 | 1932 | 51% | 50¢ | +0.4% | -3.6% to +4.7% | $862 |
| scored | 1 | 5,000 | 1260 | 1256 | 52% | 51¢ | +1.9% | -3.1% to +7.1% | $2K |
| scored | 2 | 1,000 | 48 | 48 | 54% | 49¢ | +6.8% | -17.6% to +32.4% | $325 |
| scored | 2 | 5,000 | 27 | 27 | 44% | 47¢ | -12.1% | -44.2% to +21.6% | -$326 |
| scored | 3 | 1,000 | 2 | 2 | 50% | 36¢ | -10.2% | n/a to n/a | -$20 |
| scored | 3 | 5,000 | 2 | 2 | 50% | 36¢ | -10.2% | n/a to n/a | -$20 |
| scored | 4 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| scored | 4 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| scored | 5 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| scored | 5 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| one-sided pool | 1 | 1,000 | 13029 | 12601 | 53% | 52¢ | +0.5% | -1.1% to +2.1% | $6K |
| one-sided pool | 1 | 5,000 | 7387 | 7062 | 53% | 52¢ | +0.0% | -2.0% to +2.1% | $225 |
| one-sided pool | 2 | 1,000 | 2471 | 2456 | 54% | 51¢ | +5.0% | +1.5% to +8.6% | $12K |
| one-sided pool | 2 | 5,000 | 1103 | 1096 | 53% | 52¢ | +1.6% | -3.5% to +6.9% | $2K |
| one-sided pool | 3 | 1,000 | 614 | 612 | 52% | 50¢ | +0.7% | -6.8% to +8.0% | $434 |
| one-sided pool | 3 | 5,000 | 240 | 239 | 55% | 51¢ | +7.5% | -4.6% to +20.5% | $2K |
| one-sided pool | 4 | 1,000 | 179 | 179 | 61% | 51¢ | +19.7% | +6.8% to +32.4% | $4K |
| one-sided pool | 4 | 5,000 | 67 | 67 | 63% | 52¢ | +16.7% | -3.2% to +36.8% | $1K |
| one-sided pool | 5 | 1,000 | 55 | 55 | 62% | 51¢ | +21.6% | -2.5% to +44.4% | $1K |
| one-sided pool | 5 | 5,000 | 21 | 21 | 76% | 52¢ | +41.5% | +8.8% to +70.6% | $872 |
| whole pool | 1 | 1,000 | 14086 | 13658 | 52% | 51¢ | -0.0% | -1.5% to +1.5% | -$162 |
| whole pool | 1 | 5,000 | 8150 | 7825 | 52% | 51¢ | -0.7% | -2.6% to +1.2% | -$5K |
| whole pool | 2 | 1,000 | 2833 | 2818 | 53% | 51¢ | +4.6% | +1.1% to +7.9% | $13K |
| whole pool | 2 | 5,000 | 1345 | 1338 | 52% | 51¢ | +1.1% | -3.5% to +6.2% | $2K |
| whole pool | 3 | 1,000 | 787 | 785 | 52% | 50¢ | +1.9% | -4.2% to +8.5% | $2K |
| whole pool | 3 | 5,000 | 336 | 335 | 54% | 50¢ | +8.4% | -2.1% to +19.6% | $3K |
| whole pool | 4 | 1,000 | 244 | 244 | 59% | 50¢ | +16.1% | +5.7% to +27.2% | $4K |
| whole pool | 4 | 5,000 | 106 | 106 | 58% | 52¢ | +9.5% | -6.6% to +26.0% | $1K |
| whole pool | 5 | 1,000 | 77 | 77 | 60% | 50¢ | +23.1% | +1.6% to +44.3% | $2K |
| whole pool | 5 | 5,000 | 33 | 33 | 64% | 51¢ | +22.1% | -8.3% to +52.9% | $728 |

## Best setting by entry price
| Price | Bets | Mean ROI |
|---|---|---|
| under 30¢ | 4 | +94.2% |
| 30–60¢ | 62 | +22.7% |
| 60¢+ | 11 | -0.6% |

## Caveats
- The wallet pool comes from today's leaderboards, which partly reflect test-window profits. The volume boards and training-only scoring reduce this, but results may still be a bit optimistic.
- 4847 prices pulled from history; others use trigger price +1¢.
- Past results don't guarantee future ones. Markets adapt when edges get crowded.
