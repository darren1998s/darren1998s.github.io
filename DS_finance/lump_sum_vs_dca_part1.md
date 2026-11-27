---
title: "Lump Sum vs. DCA (Part 1): Win Rates & Horizon Convergence"
sort: 2
collapse_code: true
---

# Lump Sum vs. Dollar-Cost Averaging (Part 1): Win Rates & Horizon Convergence

**Author:** [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/) · **Original Thread:** [r/singaporefi (230 upvotes, Mar 2026)](https://www.reddit.com/r/singaporefi/comments/1rwyt45/lump_sum_vs_dca_how_much_does_this_actually_matter/)

## Executive Summary

Testing **415 monthly rolling windows** of `VTSMX` (May 1992 – Nov 2026) across **3–18 month DCA schedules** and **three cash-yield regimes** (`0%` idle, `3%` HYSA, and actual historical 3-month T-bills `^IRX`) confirms that **Lump Sum beats 12-month DCA ~72%–80% of the time**—yet over 20-year horizons, the return distributions of both strategies collapse onto nearly the same narrow band (`2.1%–2.7%` IQR).

---

## Setup & Cash-Yield Regimes

To ensure 100% of capital plus accrued interest is deployed by month $D$, each monthly DCA tranche distributes $C_t / (D - t)$ while uninvested cash compounds at $(1 + r_t)^{1/12} - 1$.

```python
import yfinance as yf
import pandas as pd
import numpy as np

vtsmx = yf.download("VTSMX", start="1992-01-01", end="2026-12-01", auto_adjust=True, progress=False)["Close"].squeeze()
irx = yf.download("^IRX", start="1992-01-01", end="2026-12-01", auto_adjust=False, progress=False)["Close"].squeeze()

m_px = vtsmx.resample("MS").first().dropna().loc["1992-05-01":"2026-11-01"]
m_irx = (irx.resample("MS").first().reindex(m_px.index).ffill().bfill() / 100.0).clip(lower=0.0)

def sim_window(prices, dca_months, cash_rates_annual):
    ls_path = prices / prices[0]
    cash, shares = 1.0, 0.0
    dca_path = np.zeros(len(prices))
    for t in range(len(prices) - 1):
        if t < dca_months:
            tranche = cash / (dca_months - t)
            shares += tranche / prices[t]
            cash -= tranche
        dca_path[t] = shares * prices[t] + max(0.0, cash)
        if cash > 0:
            r_a = cash_rates_annual if np.isscalar(cash_rates_annual) else cash_rates_annual[t]
            cash *= (1.0 + r_a) ** (1.0 / 12.0)
    dca_path[-1] = shares * prices[-1] + max(0.0, cash)
    return ls_path[-1], dca_path[-1]
```

---

## 1. Win Rates Across 0%, 3%, and Historical `^IRX` Yields

![Lump Sum win rates across 0% cash, 3% HYSA, and actual 3M T-bill yields](/assets/images/lump_sum_vs_dca/fig1_win_rate_heatmaps.png)

| Holding Horizon ($n$ windows) | 3M DCA (`0% / 3% / ^IRX`) | 6M DCA (`0% / 3% / ^IRX`) | 12M DCA (`0% / 3% / ^IRX`) | 18M DCA (`0% / 3% / ^IRX`) |
| :--- | :---: | :---: | :---: | :---: |
| **2 Years** ($n=391$) | 65.5% / 64.2% / 64.7% | 72.9% / 68.3% / 69.3% | 77.5% / 73.1% / 75.7% | 81.6% / 76.7% / 78.3% |
| **10 Years** ($n=295$) | 64.4% / 62.7% / 63.4% | 72.2% / 67.5% / 68.8% | 76.3% / 71.9% / 74.6% | 80.0% / 74.9% / 76.9% |
| **20 Years** ($n=175$) | 65.7% / 64.6% / 64.0% | 73.1% / 66.9% / 67.4% | **80.0% / 76.6% / 77.1%** | **81.1% / 78.3% / 78.3%** |

- **Idle 0% cash hurts DCA:** Earning 3% p.a. while phasing in trims **~4–6 percentage points** off Lump Sum's win rate compared to 0% cash.
- **Holding horizon barely changes win rates:** Only stretching the **deployment schedule** ($3\text{M} \to 18\text{M}$) steadily tilts the odds toward Lump Sum.

---

## 2. Return Dispersion: Why 20-Year Curves Collapse Together

![CAGR distributions across 2Y, 10Y, and 20Y horizons and continuous horizon convergence](/assets/images/lump_sum_vs_dca/fig2_cagr_distributions_and_convergence.png)

| Horizon | Strategy (3% Cash) | Median CAGR | IQR (Q75 − Q25) | 5th – 95th Pct | Median Cumulative |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **2 Years** ($n=391$) | **Lump Sum** | **12.46%** | 14.03% | −13.76% – 27.49% | +26.5% |
| | **12M DCA** | 11.14% | 11.33% | −11.67% – 21.99% | +23.5% |
| **20 Years** ($n=175$) | **Lump Sum** | **8.85%** | **2.10%** | 6.36% – 10.65% | **+445.3%** |
| | **6M DCA** | 8.80% | 2.37% | 6.20% – 10.56% | +440.3% |
| | **12M DCA** | **8.83%** | 2.57% | 6.21% – 10.53% | **+442.8%** |

Over a **2-year** window, 12-month DCA trims outcome spread (`14.03% → 11.33%` IQR). Over **20 years**, spending 6–12 months entering becomes virtually indistinguishable from Lump Sum (`8.85%` vs. `8.83%` median CAGR).

*Next: [Part 2 — The Peace-of-Mind Tax & Crash Cushions](/DS_finance/lump_sum_vs_dca_part2.html).*
