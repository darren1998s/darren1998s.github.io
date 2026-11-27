---
title: "Why Index Funds Won't Make You Rich (Part 2): Chasing 58% & Volatility Drag"
sort: 5
collapse_code: true
---

# Why Passive Investing Won't Make You Rich (Part 2): Chasing 58% Returns & Volatility Drag

**Author:** [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/) · **Companion:** [Part 1: The "Shovel" & $1M Math](/DS_finance/investing_math_part1.html)

## Executive Summary

Turning `$10,000` into `$1,000,000` in **10 years** with zero extra deposits requires a **58.49% CAGR**, nearly triple the best 10-year S&P 500 window in a century (**+21.28% p.a.**). Chasing that return via extreme volatility (`65%–95%`) triggers **variance drag ($$-\frac{1}{2}\sigma^2$$)**, leaving **52%–75% of speculators below their starting principal**.

---

## 1. 100 Years of S&P 500 Rolling 10-Year Returns (1926–2025)

$$\text{CAGR}_{\text{req}} = \left(\frac{1{,}000{,}000}{10{,}000}\right)^{1/10} - 1 = \mathbf{58.49\%\text{ p.a.}}$$

![SPDR S&P 500 100-Year Rolling 10-Year Returns](/assets/images/investments_wont_make_you_rich/spy_100y_rolling_10y.png)

Across **1,081 rolling 10-year windows** since January 1926 ([LazyPortfolioETF](https://www.lazyportfolioetf.com/etf/spdr-sp-500-spy-rolling-returns/)), the median 10-year S&P 500 return is **+10.63% p.a.** and even the single luckiest entry (**Jun 1949–May 1959, +21.28% p.a.**) falls **37 percentage points short** of `58.49%`.

---

## 2. Monte Carlo Proof: Volatility Drag ($$g_{\text{median}} = \mu - \frac{1}{2}\sigma^2$$)

Doubling volatility $$\sigma$$ **quadruples** geometric compounding drag. Running **10,000 log-normal paths** over 10 years starting from `$10,000` shows why lottery-ticket strategies blow up the median investor:

![Required CAGR and Volatility Drag 10-Year Terminal Wealth](/assets/images/investments_wont_make_you_rich/cagr_and_volatility_drag.png)

| Strategy Profile ($$\mu$$, $$\sigma$$) | Variance Drag ($$-\frac{1}{2}\sigma^2$$) | Median CAGR | Mean Wealth | **Median Wealth** | $$P(\lt \$10\text{k})$$ | $$P(\lt \$1\text{k})$$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Broad Index** ($$\mu=8\%$$, $$\sigma=16\%$$) | -1.28% | **+6.72%** | $22,178 | **$19,451** | **9.7%** | **0.0%** |
| **Concentrated Growth** ($$\mu=12\%$$, $$\sigma=30\%$$) | -4.50% | **+7.50%** | $33,888 | **$21,353** | 21.0% | 0.1% |
| **Speculative / Leverage** ($$\mu=20\%$$, $$\sigma=65\%$$) | **-21.13%** | **-1.13%** | $74,793 | **$9,278** | **51.6%** | **14.2%** |
| **Extreme Options / Crypto** ($$\mu=25\%$$, $$\sigma=95\%$$) | **-45.13%** | **-20.12%** | $178,976 | **$1,289** | **75.1%** | **46.4%** |

```python
import numpy as np

rng = np.random.default_rng(42)
n_paths, T = 10_000, 10.0
for name, mu, sigma in [("Broad Index", 0.08, 0.16), ("Concentrated Growth", 0.12, 0.30),
                        ("Speculative/Lev", 0.20, 0.65), ("Extreme Options", 0.25, 0.95)]:
    z = rng.standard_normal(n_paths)
    term = 10_000.0 * np.exp((mu - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * z)
    print(f"{name:20s} | Med=${np.median(term):7,.0f} | P(<$10k)={np.mean(term<10_000):5.1%} | P(<$1k)={np.mean(term<1_000):5.1%}")
```

---

## 3. What Actually Works (The Evidence-Based Playbook)

Wealth surveys (Spectrem Group, [The Money Guy](https://moneyguy.com/article/millionaire-habits-revealed-2025-client-survey-data/)) consistently find multi-millionaires built wealth via **high-earning careers or businesses plus automated savings**, using index funds (`VWRA` / `CSPX`) to **park and compound** surplus rather than gamble for 50% annual returns. *(See also the [S&P 500 Top-N Winner-Picking Backtest](/DS_finance/sp500_top_n_backtest.html).)*
