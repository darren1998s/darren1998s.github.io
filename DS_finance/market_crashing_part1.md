---
title: "Market Is Crashing?! What To Do (Part 1): Smooth Trend vs. Volatile Years"
sort: 6
collapse_code: true
---

# Market Is Crashing?! What To Do (Part 1): Smooth Trend vs. Volatile Years

**Author:** [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/) · **Original Thread:** [r/singaporefi (480 upvotes, Nov 2026)](https://www.reddit.com/r/singaporefi/comments/1y1om5c/market_is_crashing_what_to_do_a_message_to_the/)

## Executive Summary

When `VWRA` slid `~11%` in Oct–Nov 2026, newer investors wondered why their `"8%–10% a year"` index fund felt broken. Across **34 years of `SPY` total-return data (1993–2026, $$N=394$$ rolling 1Y windows)**, **only `10.2%` of 1-year periods actually land inside `7%–11%`**, and **88.0% of winning 1-year periods** dipped negative relative to Day 1 along the way.

![Satirical Warren Buffett panic-sell meme](/assets/images/market_crash_survival/meme_buffett_panic.png)

> **TL;DR:** Investing in equities is like playing with a yoyo while walking up a hill. Earning 8%–10% p.a. over decades means sitting through routine 10% dips and occasional 20%+ bear markets.

![Stock market investing is like playing with a yoyo while walking up a hill](/assets/images/market_crash_survival/meme_yoyo_hill.png)

---

## 1. Long-Term Trend (`10.44%`) vs. Short-Term Chaos (`-43%` to `+56%`)

![The Wild Short-Term Ride vs. The Steady Long-Term Trend (SPY, 1993-2026)](/assets/images/market_crash_survival/fig1_trend_vs_volatility.png)

`$10,000` invested in `SPY` (Jan 1993–Nov 2026) grew to **`$286,781` (`10.44%` CAGR)** despite the Dot-Com bust (`-45%`), GFC (`-55%`), COVID (`-34%`), and 2022 rate hikes (`-24%`). Over single years, rolling returns swing violently from **`-43.4%` to `+56.2%`**, whereas 10–20 year rolling medians settle cleanly around **`~8.8%` p.a.**

```python
import yfinance as yf
import pandas as pd

spy = yf.download("SPY", start="1993-01-01", end="2026-11-28", auto_adjust=True, progress=False)["Close"].squeeze().loc[:"2026-11-20"]
spy_to_oct = spy.loc[:"2026-10-31"]
m_idx = pd.DatetimeIndex(spy_to_oct.groupby(spy_to_oct.index.to_period("M")).apply(lambda g: g.index[-1]).values)
m_prices = spy.loc[m_idx]

for h in [1, 3, 5, 10, 15, 20]:
    rh = ((m_prices / m_prices.shift(h * 12)) ** (1.0 / h) - 1.0).dropna()
    print(f"{h:2d}Y (n={len(rh):3d}) | pos={(rh>0).mean():.1%} | 7-11%={((rh>=0.07)&(rh<=0.11)).mean():.1%} | med={rh.median():+.2%}")
```

---

## 2. Why an "Average" Year Almost Never Happens (The Volatility Funnel)

![1-Year Rolling Return Distribution and the Volatility Funnel](/assets/images/market_crash_survival/fig2_return_distribution_funnel.png)

| Holding Horizon | Windows ($$n$$) | Positive (%) | Inside 7%–11% Band | Median CAGR | Worst Period | Best Period |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1 Year** | 394 | 82.2% | **10.2%** | +14.38% | -43.42% | +56.23% |
| **5 Years** | 346 | 85.8% | 13.0% | +11.47% | -6.67% | +28.45% |
| **10 Years** | 286 | 91.6% | 36.7% | +8.81% | -3.45% | +16.54% |
| **15 Years** | 226 | **100.0%** | 43.4% | +8.36% | +3.67% | +15.90% |
| **20 Years** | 166 | **100.0%** | **76.5%** | +8.80% | **+4.69%** | +11.35% |

---

## 3. Even Winning Years Hurt Inside the Year

![Even Winning Years Hurt: Calendar Returns and Rolling 1Y Intra-Period Pain](/assets/images/market_crash_survival/fig3_intrayear_pain.png)

Across **1994–2025** (`32` calendar years), **16 of 32 years (`50%`)** dropped `-10%+` mid-year, and **10 of those 16** still ended the year green. Looking across all **324 winning rolling 1-year windows**, **88.0%** went negative relative to Day 1 along the way, and **44.1%** suffered a `≥10%` drawdown before finishing positive.

*Next: [Part 2: What Happens After a -10% Drop & VWRA/VT Check](/DS_finance/market_crashing_part2.html).*
