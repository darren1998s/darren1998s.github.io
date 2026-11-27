---
title: "Reminder: Intra-Year Drawdowns & The 65% 'Fake Out' Rate"
sort: 8
collapse_code: true
---

# Reminder: Intra-Year Drawdowns & The 65% "Fake Out" Rate (7-ETF Study)

**Author:** [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/) · **Original Thread:** [r/singaporefi (65 upvotes, Jan 2026)](https://www.reddit.com/r/singaporefi/comments/1q5eizf/reminder_that_there_exist_intrayear_drawdowns/)

## Executive Summary

Analyzing **174 calendar ticker-years (1993–2025)** across seven broad ETFs (`SPY`, `QQQ`, `IWM`, `EFA`, `EEM`, `GLD`, `VT`) shows that **over half of all years suffer a `-10%` or deeper intra-year drop**—yet **85 of 130 (`65.4%`) `-10%+` drawdown years still finish positive by December 31**.

---

## 1. Defining Intra-Year Max Drawdown (`SPY` 1993 Anatomy)

Max drawdown is the largest **peak-to-trough percentage drop** within a year—not simply the lowest absolute price. In 1993, `SPY` hit its lowest price on Feb 18 (`$23.76`, `-3.54%` dip), but its steepest pain point was Mar 8 → Apr 26 (`$25.05` → `$23.87`, **`-4.67%`**).

![Anatomy of intra-year max drawdown in SPY 1993](/assets/images/reddit_analysis/fig1_spy_1993_anatomy.png)

![Distribution of intra-year max drawdowns across SPY, QQQ, IWM, EFA, EEM, GLD, VT](/assets/images/reddit_analysis/fig2_drawdown_distributions.png)

| ETF | Years ($n$) | Median Max Drawdown | Worst Year |
| :--- | :---: | :---: | :---: |
| **`SPY`** *(US Large Cap)* | 33 | **-10.0%** | 2008 (-47%) |
| **`QQQ`** *(Nasdaq-100)* | 27 | **-13.9%** | 2001 (-58%) |
| **`IWM`** *(US Small Cap)* | 26 | **-15.1%** | 2008 (-49%) |
| **`EFA`** *(Developed ex-US)* | 25 | **-15.6%** | 2008 (-54%) |
| **`EEM`** *(Emerging Markets)* | 23 | **-17.8%** | 2008 (-64%) |
| **`GLD`** *(Gold)* | 22 | **-13.8%** | 2013 (-30%) |
| **`VT`** *(Total World)* | 18 | **-13.9%** | 2008 (-46%) |

```python
import yfinance as yf
import pandas as pd

tickers = ["SPY", "QQQ", "IWM", "EFA", "EEM", "GLD", "VT"]
px = yf.download(tickers, start="1993-01-01", end="2026-01-01", auto_adjust=True, progress=False)["Close"]

rows = []
for tk in tickers:
    s = px[tk].dropna()
    for yr, grp in s.groupby(s.index.year):
        if len(grp) < 200:
            continue
        dd = (grp / grp.cummax() - 1.0).min()
        ret = grp.iloc[-1] / grp.iloc[0] - 1.0
        rows.append({"ticker": tk, "year": yr, "max_dd": dd, "yr_ret": ret})
df = pd.DataFrame(rows)
```

---

## 2. Pain vs. Gain & The 65.4% "Fake Out" Rate

![Pain vs Gain scatter showing 85 of 130 >=10% drawdown years ended positive](/assets/images/reddit_analysis/fig3_pain_vs_gain.png)

| Intra-Year Drawdown Threshold | Total "Scary" Years | Finished Year Positive | "Fake Out" Rate |
| :--- | :---: | :---: | :---: |
| **$\le -10\%$** | 130 | 85 | **65.4%** |
| **$\le -15\%$** | 83 | 43 | **51.8%** |
| **$\le -20\%$** | 51 | 21 | **41.2%** |

Nearly **2 out of 3 times** an asset drops `-10%+` during the year, selling locks in losses before a green year-end finish.

---

## 3. Peak Timing vs. Monthly DCA & Multi-Year Recovery

![Win rates and returns for Peak Entry, Monthly DCA, and Jan 1 Lump Sum](/assets/images/reddit_analysis/fig4_entry_timing_and_dca.png)

![Win rate and cumulative return distribution from pre-drawdown peak over 1 to 5 years](/assets/images/reddit_analysis/fig5_multiyear_recovery.png)

- **Bad single-year timing hurts, DCA rescues it:** Buying exclusively at the pre-drawdown peak during `≤ -10%` years (`n=130`) wins only **47.7%** by Dec 31 (median **`-1.5%`**), whereas **12-month DCA** restores a **65.4%** win rate (median **`+5.6%`**).
- **Time heals worst-case peak entries:** Holding forward from that exact pre-drawdown peak shifts win rates from **47.7% (Dec 31)** $\rightarrow$ **52.3% (+1Y)** $\rightarrow$ **60.2% (+2Y)** $\rightarrow$ **73.3% (+3Y)** $\rightarrow$ **76.6% (+5Y, median `+30.5%`)**.

```python
for thresh in [-0.10, -0.15, -0.20]:
    sub = df[df["max_dd"] <= thresh]
    print(f"DD <= {thresh:.0%}: n={len(sub):3d} | pos={(sub['yr_ret'] > 0).sum():2d} | fake_out={(sub['yr_ret'] > 0).mean():.1%}")
```
