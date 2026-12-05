# PolyTail backtest report (overall)
Run 2026-12-05 09:33 UTC. Training window 150 days, test window 90 days.
Wallet pool 310, usable 146, bot-like skipped 129, selected by training score 27.
**Hedgers removed:** 11 wallets put more than 25% of their money into games where they held both sides. They're left out of the scored, sharp and proven lists and the live watchlist, and every wallet is judged on one-sided bets only.

**Verdict:** ✅ Edge found: scored wallets, N=2, min $5,000 → +45.0% per bet over 64 settled bets (90% range +23.4% to +69.8%).

Bets placed at the price 15 min after the signal where price history was available (77765 of 77773 rows; the rest use the wallet's own fill price +1¢, which is optimistic), minus Polymarket's taker fee (4% x (1 - price), about 2.0% of a 50¢ bet). The bid/ask spread is NOT included, so real results would be roughly 1-2% per bet worse.
Profit-scored wallets did NOT beat the whole pool (N=3, $1K).
**Sharp wallets (closing-line value):** 7 wallets beat the closing price consistently in training (20+ bets, avg 1¢+, t≥2). Too few sharp signals to judge (need 30+ settled). Whole pool best: +31.9%/bet. Following sharps did NOT clearly beat the pool.
**Proven winners (profitable AND beat the close):** 6 wallets. Too few signals to judge (need 30+ settled). Did NOT clearly beat the pool.

| Wallets | N | Min $ | Signals | Settled | Win rate | Avg price | Mean ROI | 90% range | $100/bet total |
|---|---|---|---|---|---|---|---|---|---|
| proven (profit+CLV) | 1 | 1,000 | 1014 | 757 | 66% | 64¢ | +8.8% | +1.5% to +16.8% | $7K |
| proven (profit+CLV) | 1 | 5,000 | 494 | 389 | 66% | 63¢ | +13.1% | +1.9% to +25.2% | $5K |
| proven (profit+CLV) | 2 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| proven (profit+CLV) | 2 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| proven (profit+CLV) | 3 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| proven (profit+CLV) | 3 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| proven (profit+CLV) | 4 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| proven (profit+CLV) | 4 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| proven (profit+CLV) | 5 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| proven (profit+CLV) | 5 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 1 | 1,000 | 1078 | 783 | 66% | 65¢ | +8.1% | +0.8% to +15.5% | $6K |
| sharp (CLV) | 1 | 5,000 | 534 | 408 | 67% | 63¢ | +13.3% | +2.5% to +24.0% | $5K |
| sharp (CLV) | 2 | 1,000 | 2 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 2 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 3 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 3 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 4 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 4 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 5 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| sharp (CLV) | 5 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| scored | 1 | 1,000 | 3072 | 2537 | 55% | 54¢ | +3.7% | -0.3% to +8.0% | $9K |
| scored | 1 | 5,000 | 1983 | 1709 | 55% | 54¢ | +3.0% | -1.9% to +7.7% | $5K |
| scored | 2 | 1,000 | 168 | 115 | 75% | 64¢ | +30.1% | +11.9% to +50.8% | $3K |
| scored | 2 | 5,000 | 92 | 64 | 84% | 65¢ | +45.0% | +23.4% to +69.8% | $3K |
| scored | 3 | 1,000 | 1 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| scored | 3 | 5,000 | 2 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| scored | 4 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| scored | 4 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| scored | 5 | 1,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| scored | 5 | 5,000 | 0 | 0 | 0% | 0¢ | +0.0% | n/a to n/a | $0 |
| one-sided pool | 1 | 1,000 | 16733 | 14032 | 53% | 52¢ | -0.2% | -1.9% to +1.4% | -$2K |
| one-sided pool | 1 | 5,000 | 11512 | 9592 | 54% | 52¢ | +1.4% | -0.5% to +3.4% | $14K |
| one-sided pool | 2 | 1,000 | 2519 | 2152 | 56% | 53¢ | +8.4% | +3.9% to +13.2% | $18K |
| one-sided pool | 2 | 5,000 | 1803 | 1538 | 57% | 54¢ | +7.8% | +2.7% to +13.1% | $12K |
| one-sided pool | 3 | 1,000 | 574 | 469 | 57% | 53¢ | +9.0% | -0.5% to +19.1% | $4K |
| one-sided pool | 3 | 5,000 | 439 | 358 | 58% | 54¢ | +4.1% | -6.0% to +14.9% | $1K |
| one-sided pool | 4 | 1,000 | 154 | 120 | 65% | 58¢ | +31.6% | +6.1% to +61.4% | $4K |
| one-sided pool | 4 | 5,000 | 117 | 93 | 69% | 60¢ | +27.6% | +3.8% to +56.7% | $3K |
| one-sided pool | 5 | 1,000 | 42 | 28 | 75% | 63¢ | +26.3% | -2.8% to +54.1% | $737 |
| one-sided pool | 5 | 5,000 | 30 | 17 | 71% | 66¢ | +15.8% | -17.5% to +50.3% | $268 |
| whole pool | 1 | 1,000 | 17370 | 14672 | 52% | 52¢ | -0.4% | -2.0% to +1.2% | -$6K |
| whole pool | 1 | 5,000 | 11901 | 9983 | 53% | 52¢ | +1.1% | -0.9% to +3.0% | $11K |
| whole pool | 2 | 1,000 | 2717 | 2337 | 56% | 53¢ | +7.5% | +3.2% to +12.0% | $18K |
| whole pool | 2 | 5,000 | 1919 | 1648 | 57% | 54¢ | +6.4% | +1.6% to +11.4% | $11K |
| whole pool | 3 | 1,000 | 631 | 524 | 57% | 54¢ | +8.1% | -0.6% to +17.3% | $4K |
| whole pool | 3 | 5,000 | 481 | 398 | 59% | 55¢ | +4.6% | -5.0% to +14.9% | $2K |
| whole pool | 4 | 1,000 | 175 | 138 | 64% | 56¢ | +31.9% | +9.0% to +60.3% | $4K |
| whole pool | 4 | 5,000 | 136 | 108 | 67% | 58¢ | +26.7% | +4.4% to +52.1% | $3K |
| whole pool | 5 | 1,000 | 46 | 34 | 79% | 65¢ | +30.3% | +6.1% to +56.3% | $1K |
| whole pool | 5 | 5,000 | 34 | 23 | 74% | 68¢ | +14.1% | -12.8% to +39.8% | $325 |

## Best setting by entry price
| Price | Bets | Mean ROI |
|---|---|---|
| under 30¢ | 4 | +203.4% |
| 30–60¢ | 23 | +64.8% |
| 60¢+ | 37 | +15.6% |

## Caveats
- The wallet pool comes from today's leaderboards, which partly reflect test-window profits. The volume boards and training-only scoring reduce this, but results may still be a bit optimistic.
- 4061 prices pulled from history; others use trigger price +1¢.
- Past results don't guarantee future ones. Markets adapt when edges get crowded.
