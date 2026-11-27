---
title: "Intra-Year Drawdowns & Market Fake-Outs"
sort: 6
collapse_code: true
---

# Intra-Year Drawdowns & Market "Fake-Outs": An Empirical ETF Study

**Author**: [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/)  
**Original Community Post**: [r/singaporefi — Reminder that there exist intra-year drawdowns when investing](https://www.reddit.com/r/singaporefi/comments/1q5eizf/reminder_that_there_exist_intrayear_drawdowns/) (January 6, 2026)

---

## Executive Summary

Whenever equity markets pull back 10% mid-year, retail investors frequently debate whether to pause Dollar-Cost Averaging (DCA), sell to "wait for clarity," or rotate aggressively. This case study formalises, reproduces, and extends an empirical analysis originally shared on **r/singaporefi** across **7 major ETFs** (`SPY`, `QQQ`, `IWM`, `EFA`, `EEM`, `GLD`, `VT`) spanning **1993–2025** ($$n = 174$$ ticker-years) using live dividend-adjusted daily data from Yahoo Finance (`yfinance`).

Key quantitative findings:
- **Pullbacks are the norm, not the exception:** Across all 174 ticker-years, **130 (74.7%)** experienced an intra-year peak-to-trough drawdown of at least -10%. Even the S&P 500 (`SPY`, 1993–2025) suffered a ≥ 10% intra-year decline in **48.5%** of years (median max drawdown: -9.97%).
- **Roughly 2 in 3 corrections are "Fake-Outs":** Out of 130 ticker-years with a ≥ 10% intra-year drawdown, **85 years (65.38%)** still finished the calendar year with positive total returns.
- **Lump-sum timing anxiety vs. consistent DCA:** Buying 100% at the exact worst pre-drawdown peak during a ≥ 10% drawdown year yields only a **47.69%** same-year win rate (median -1.51%). Replacing market-timing with unemotional **Monthly DCA** lifts the win rate back to **65.38%** (median +5.57%) and cushions severe ≥ 20% bear markets (mean -0.04% vs. -5.00% for Jan 1 lump sum and -10.66% for peak entry).
- **Time horizon cures worst-case entry:** Even if an investor had the worst possible luck—investing 100% at the pre-drawdown peak of a ≥ 10% drop year—simply holding for **3 years** raises the probability of a positive return to **73.33%** (median +15.27%), and **5 years** raises it to **76.64%** (median +30.47%).

---

## Analytical Pipeline & Data Scope

All series are fetched via `yfinance` with `auto_adjust=True` (total-return prices accounting for splits and reinvested dividends) from each ETF's inception through **December 31, 2025** for annual statistics, and through **November 2026** when measuring forward multi-year recovery horizons.

```mermaid
flowchart LR
    A["Fetch Adjusted Daily Close (yfinance: 1993–2026)"] --> B["Group by Ticker & Calendar Year (≤ 2025, n = 174)"]
    B --> C["Compute Running Peak & Max Intra-Year Drawdown"]
    C --> D["Classify Regimes: ≤ -10%, ≤ -15%, ≤ -20%"]
    D --> E["Evaluate Full-Year Return & Fake-Out Rate"]
    D --> F["Simulate Jan 1 Lump Sum vs. Monthly DCA vs. Peak Entry"]
    D --> G["Track 1Y, 2Y, 3Y, 5Y Forward Recovery From Peak"]
```

```python
import yfinance as yf
import pandas as pd
import numpy as np

TICKERS = ["SPY", "QQQ", "IWM", "EFA", "EEM", "GLD", "VT"]
raw = yf.download(TICKERS, period="max", auto_adjust=True, progress=False)["Close"]

rows = []
for ticker in TICKERS:
    series = raw[ticker].dropna()
    hist = series[series.index.year <= 2025]

    for year, grp in hist.groupby(hist.index.year):
        running_peak = grp.cummax()
        dd = (grp / running_peak) - 1.0
        trough_date = dd.idxmin()
        max_dd = dd.min()
        peak_date = grp.loc[:trough_date].idxmax()
        peak_price = grp.loc[peak_date]

        yr_ret = (grp.iloc[-1] / grp.iloc[0]) - 1.0
        peak_to_end_ret = (grp.iloc[-1] / peak_price) - 1.0

        # Equal-dollar monthly DCA on first trading day of each month
        monthly_buys = grp.groupby(grp.index.month).first()
        dca_avg_cost = len(monthly_buys) / (1.0 / monthly_buys).sum()
        dca_ret = (grp.iloc[-1] / dca_avg_cost) - 1.0

        # Multi-year forward returns from the exact pre-drawdown peak
        fwd = {}
        for h in [1, 2, 3, 5]:
            target = peak_date + pd.DateOffset(years=h)
            future = series.loc[series.index >= target]
            fwd[f"fwd_{h}y"] = (future.iloc[0] / peak_price) - 1.0 if len(future) > 0 else np.nan

        rows.append({
            "ticker": ticker, "year": year, "n_days": len(grp),
            "max_dd": max_dd, "yr_ret": yr_ret,
            "peak_to_end_ret": peak_to_end_ret, "dca_ret": dca_ret,
            "peak_date": peak_date, "trough_date": trough_date,
            **fwd,
        })

df = pd.DataFrame(rows)
print(f"Panel built: {len(df)} ticker-years across {df['ticker'].nunique()} ETFs.")
```

---

## 1. The Metric: Defining Intra-Year Max Drawdown

To quantify how "painful" a given calendar year $$y$$ felt to hold, we compute the **running drawdown** $$DD_t$$ on every trading day $$t \in y$$ relative to the highest price observed earlier in that same year, and take the worst value:

$$DD_t = \frac{P_t}{\max_{s \in [t_0, t]} P_s} - 1, \qquad \text{MaxDD}_y = \min_{t \in y} DD_t$$

Crucially, **the maximum drawdown trough is not always the lowest price of the year**. Consider `SPY` in its launch year, **1993**:

| Episode in 1993 | Peak Date | Trough Date | Adjusted Peak → Trough | Peak-to-Trough Drop | Max Drawdown? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| February pullback | 1993-02-04 | 1993-02-18 | USD 24.63 → USD 23.76 | -3.54% | No (lowest price) |
| March–April pullback | 1993-03-08 | 1993-04-26 | USD 25.05 → USD 23.87 | **-4.67%** | **Yes** |

Although `SPY` hit its lowest absolute price of the year on February 18 (`USD 23.76`), the decline from the higher March 8 peak (`USD 25.05`) down to April 26 (`USD 23.87`) represented a steeper percentage loss (`-4.67%`)—capturing the sharpest pain an investor actually experienced during 1993.

![Anatomy of SPY 1993 intra-year max drawdown](/assets/images/reddit_analysis/fig1_spy_1993_anatomy.png)

```python
spy93 = raw["SPY"].dropna()
spy93 = spy93[spy93.index.year == 1993]
dd93 = (spy93 / spy93.cummax()) - 1.0

feb_drop = spy93.loc["1993-02-18"] / spy93.loc["1993-02-04"] - 1.0
apr_drop = spy93.loc["1993-04-26"] / spy93.loc["1993-03-08"] - 1.0
print(f"Feb dip: {feb_drop:.2%} (trough USD {spy93.loc['1993-02-18']:.2f})")
print(f"Mar-Apr max drawdown: {apr_drop:.2%} (trough USD {spy93.loc['1993-04-26']:.2f})")
```

---

## 2. How Common Are Intra-Year Pullbacks Across Asset Classes?

Repeating this calculation across all 7 ETFs produces $$174$$ ticker-years of annual max drawdowns. Regardless of whether an investor holds US large caps (`SPY`), growth/tech (`QQQ`), small caps (`IWM`), developed ex-US (`EFA`), emerging markets (`EEM`), gold (`GLD`), or a total-world fund (`VT`), double-digit intra-year pullbacks are routine.

![Distribution of intra-year max drawdowns across 7 ETFs](/assets/images/reddit_analysis/fig2_drawdown_distributions.png)

| Ticker | Asset Class | Start Year | Years ($$n$$) | Median Max DD | Mean Max DD | Worst Year (Max DD) | Years ≤ -10% DD | Positive Years | Median Full-Year Return |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **SPY** | US Large Cap (S&P 500) | 1993 | 33 | -9.97% | -14.28% | 2008 (-47.12%) | 48.5% | 81.8% | +14.17% |
| **QQQ** | US Nasdaq-100 | 1999 | 27 | -13.94% | -20.55% | 2001 (-58.40%) | 88.9% | 77.8% | +18.41% |
| **IWM** | US Small Cap (Russell 2000) | 2000 | 26 | -15.12% | -19.81% | 2008 (-49.14%) | 88.5% | 73.1% | +13.29% |
| **EFA** | Developed Markets ex-US | 2001 | 25 | -15.63% | -17.77% | 2008 (-53.63%) | 76.0% | 68.0% | +9.52% |
| **EEM** | Emerging Markets | 2003 | 23 | -17.76% | -20.93% | 2008 (-64.28%) | 91.3% | 65.2% | +13.98% |
| **GLD** | Gold Bullion | 2004 | 22 | -13.81% | -14.32% | 2013 (-29.85%) | 68.2% | 72.7% | +10.95% |
| **VT** | Total World Equities | 2008 | 18 | -13.92% | -16.74% | 2008 (-46.31%) | 66.7% | 72.2% | +15.19% |

### Methodological Refinements Over the Original Post

1. **The "50% Chance" Intuition:** The original Reddit post summarised the boxplot as *"every year, there is a 50% chance of a 10% drawdown regardless of what you invest in."* Strictly speaking, that holds for `SPY` (median -9.97%, 48.5% incidence), whereas higher-beta or single-factor ETFs like `QQQ` (88.9%), `IWM` (88.5%), and `EEM` (91.3%) suffer ≥ 10% drawdowns in **nearly 9 out of 10 years**. Pooled across all 174 ticker-years, **74.7%** (130/174) crossed -10%.
2. **Cross-Asset Correlation (Panel Overlap):** The 174 ticker-years are not 174 statistically independent events—systemic shocks like 2008, March 2020, 2022, and April 2025 affect multiple equity ETFs simultaneously. Checking **`SPY` alone** ($$n = 33$$ non-overlapping calendar years) confirms the qualitative pattern still holds: 16/33 years dropped ≥ 10%, and **10 of those 16 (62.5%)** still finished the year positive.
3. **Partial Inception-Year Sensitivity:** Seven ETFs launched mid-year (for instance, `GLD` in Nov 2004 with 30 trading days, and `VT` in Jun 2008 with 131 days). Excluding those 7 partial years ($$n = 167$$ full years) leaves the ≤ -10% fake-out rate virtually unchanged at **65.87%** (83/126) vs. **65.38%** (85/130).

```python
summary = df.groupby("ticker").agg(
    start_year=("year", "min"),
    n_years=("year", "count"),
    median_dd=("max_dd", "median"),
    mean_dd=("max_dd", "mean"),
    worst_dd=("max_dd", "min"),
    pct_ge_10_drop=("max_dd", lambda x: (x <= -0.10).mean()),
    pct_pos_yr=("yr_ret", lambda x: (x > 0).mean()),
    median_yr_ret=("yr_ret", "median"),
).reindex(TICKERS)
print(summary.round(4))
```

---

## 3. Pain vs. Gain: The "Fake-Out" Statistic

Plotting each year's **Max Intra-Year Drawdown** against its **Full-Year Total Return** (first trading day to last trading day of the year) reveals a striking cluster in the upper-right **"Fake-Out Zone"**: years that felt painful mid-year ($$\text{MaxDD} \le -10\%$$) yet ended the year cleanly in the green.

![Pain vs Gain scatterplot showing the Fake-Out Zone](/assets/images/reddit_analysis/fig3_pain_vs_gain.png)

In recent history alone, both **2020** (`SPY` fell -33.7% in March before ending +18.3%) and **2025** (`SPY` fell -18.8% from Feb 19 to Apr 8 before finishing +18.0%) sat squarely inside this Fake-Out Zone. Across the full dataset:

| Drawdown Severity Threshold | Total "Scary" Ticker-Years | Finished Year Positive | **"Fake-Out" Rate** | Median Full-Year Return |
| :--- | :--- | :--- | :--- | :--- |
| **≤ -10% (Correction)** | 130 | 85 | **65.38%** | +9.64% |
| **≤ -15% (Deep Pullback)** | 83 | 43 | **51.81%** | +0.85% |
| **≤ -20% (Bear Market)** | 51 | 21 | **41.18%** | -10.13% |

Roughly **2 out of every 3** years that suffer a ≥ 10% correction still finish positive by December 31. Only once drawdowns deepen past -20% do negative full-year outcomes outnumber recoveries within the same calendar year.

```python
for thresh in [-0.10, -0.15, -0.20]:
    sub = df[df["max_dd"] <= thresh]
    n_pos = (sub["yr_ret"] > 0).sum()
    print(f"DD <= {thresh:4.0%}: {n_pos:2d}/{len(sub):3d} positive "
          f"({n_pos/len(sub):.2%}), median return {sub['yr_ret'].median():+.2%}")
```

---

## 4. Testing the Hypothesis: Peak Entry vs. Monthly DCA vs. Lump Sum

In the original post, Section 4 asked a sobering follow-up question: *what if you happened to invest 100% of your capital at the exact pre-drawdown peak?* Across all 174 ticker-years, worst-case peak entry still finished positive **54.02%** (94/174) of the time—but within the 130 scary (≤ -10%) years, the win rate dropped to **47.69%** (62/130, median -1.51%).

From that result, the original post conjectured: *"We need to stay invested and keep buying 'on the way down' so that the average cost that year goes down."* We can test that hypothesis directly by simulating **Monthly DCA**—investing equal dollar amounts on the first trading day of every month throughout the year, whose effective cost basis is the **harmonic mean** of the $$M$$ monthly entry prices:

$$\bar{C}_{\text{DCA}} = \frac{M}{\sum_{m=1}^{M} P_m^{-1}}, \qquad R_{\text{DCA}} = \frac{P_{\text{Dec 31}}}{\bar{C}_{\text{DCA}}} - 1$$

![Comparison of Jan 1 Lump Sum, Monthly DCA, and Worst-Case Peak Entry](/assets/images/reddit_analysis/fig4_entry_timing_and_dca.png)

| Drawdown Regime | $$n$$ | Jan 1 Lump Sum Win Rate (Median / Mean) | Monthly DCA Win Rate (Median / Mean) | Worst-Case Peak Entry Win Rate (Median / Mean) |
| :--- | :--- | :--- | :--- | :--- |
| **All Years** | 174 | **73.56%** (+13.91% / +10.74%) | **72.99%** (+7.98% / +6.50%) | **54.02%** (+1.54% / -0.52%) |
| **MaxDD ≤ -10%** | 130 | **65.38%** (+9.64% / +7.40%) | **65.38%** (+5.57% / +5.08%) | **47.69%** (-1.51% / -2.55%) |
| **MaxDD ≤ -15%** | 83 | **51.81%** (+0.85% / +0.94%) | **50.60%** (+0.06% / +2.26%) | **40.96%** (-11.45% / -6.54%) |
| **MaxDD ≤ -20%** | 51 | **41.18%** (-10.13% / -5.00%) | **43.14%** (-5.42% / -0.04%) | **33.33%** (-16.07% / -10.66%) |

Two subtle insights emerge from the simulation:
1. **Monthly DCA eliminates peak-timing fragility:** Without predicting peaks or bottoms, automated monthly buying restores the ≤ -10% win rate from **47.69%** back to **65.38%** and flips the mean return from **-2.55%** to **+5.08%**.
2. **Why Jan 1 Lump Sum still wins on total return in mild years—while DCA cushions severe bears:** In mild corrections (≤ -10%), Jan 1 Lump Sum earns a higher median return (+9.64% vs. +5.57%) because 100% of capital is exposed to upward drift for all 12 months rather than an average of ~6 months. However, in severe **≤ -20% bear years**, continuing to buy into lower prices lowers the average cost basis enough that Monthly DCA achieves a higher win rate (**43.14%**) and near-breakeven mean return (**-0.04%** vs. -5.00% for Lump Sum).

```python
for label, thresh in [("All", 0.0), ("<= -10%", -0.10), ("<= -15%", -0.15), ("<= -20%", -0.20)]:
    sub = df[df["max_dd"] <= thresh]
    print(f"\nRegime {label} (n={len(sub)}):")
    for name, col in [("Jan 1 Lump Sum", "yr_ret"), ("Monthly DCA", "dca_ret"), ("Peak Entry", "peak_to_end_ret")]:
        win = (sub[col] > 0).mean()
        print(f"  {name:16s}: win={win:.2%}, median={sub[col].median():+.2%}, mean={sub[col].mean():+.2%}")
```

---

## 5. Time Horizon: What Happens Beyond December 31?

The original post stopped at **December 31** of the same calendar year. While calendar years are convenient accounting boundaries, an actual investor's wealth does not reset on New Year's Eve—especially if a crash happens in Q3 or Q4 (like Oct–Dec 2018 or Oct 2008).

To measure true multi-year resilience, we track cumulative total returns **1, 2, 3, and 5 years forward from the exact pre-drawdown peak** across all 130 ≤ -10% drawdown episodes (extending through November 2026 so recent episodes like 2021–2025 have observed forward horizons).

![Multi-year recovery win rates and return distributions from pre-drawdown peak](/assets/images/reddit_analysis/fig5_multiyear_recovery.png)

| Holding Horizon From Pre-Drawdown Peak | Evaluable Episodes ($$n$$) | Positive Return Win Rate | Median Cumulative Return | Mean Cumulative Return |
| :--- | :--- | :--- | :--- | :--- |
| **Same Year-End (Dec 31)** | 130 | **47.69%** | -1.51% | -2.55% |
| **+1 Year** | 130 | **52.31%** | +2.05% | +0.44% |
| **+2 Years** | 123 | **60.16%** | +9.56% | +10.91% |
| **+3 Years** | 120 | **73.33%** | +15.27% | +19.16% |
| **+5 Years** | 107 | **76.64%** | +30.47% | +40.91% |

Even under the **strictly worst intra-year timing possible** (buying 100% at the peak right before a ≥ 10% drop), holding for 3 to 5 years pushes the probability of finishing in profit above **73–76%**, with a 5-year median cumulative gain of **+30.47%** (and for `SPY` alone, **71.4%** positive with a **+46.7%** 5-year median gain). Even in 2025—a year that rattled `r/singaporefi` with an -18.76% `SPY` drop from February 19 to April 8—someone who bought the February 19 peak still finished 2025 up **+12.56%**.

```python
scary = df[df["max_dd"] <= -0.10]
for col in ["peak_to_end_ret", "fwd_1y", "fwd_2y", "fwd_3y", "fwd_5y"]:
    valid = scary[col].dropna()
    print(f"{col:16s} | n={len(valid):3d} | win={(valid>0).mean():.2%} "
          f"| median={valid.median():+.2%} | mean={valid.mean():+.2%}")
```

---

## Key Takeaways & Limitations

### Takeaways for Long-Term Investors
1. **Expect a 10% drop almost every year:** A -10% to -18% intra-year drawdown is normal market friction, not a signal that an index thesis is broken.
2. **Don't extrapolate May into December:** Two-thirds of years with a ≥ 10% drawdown finish green by year-end. Panic-selling during a drawdown systematically converts temporary volatility into permanent losses.
3. **Automate contributions & lengthen the horizon:** Monthly DCA requires zero market-timing skill, recovers the same-year win rate to 65.4%, and works alongside a 3–5+ year holding period to turn even worst-case entry timing into high-probability gains.

### Study Limitations
- **Cross-ETF correlation:** The 7 ETFs share exposure to global risk-on/risk-off regimes, so pooled counts overstate independent sample size relative to single-index history (`SPY`, $$n = 33$$).
- **Currency & tax effects (Singapore context):** Returns are measured in **USD total return** (`SPY`/`QQQ` assume US dividend reinvestment without accounting for the 15%–30% US dividend withholding tax faced by Singapore-domiciled investors using US-listed vs. Irish-domiciled UCITS ETFs such as `CSPX`/`VWRA`, or USD/SGD exchange rate fluctuations).
- **Survivorship / ETF selection:** All 7 tickers are surviving, liquid flagship ETFs; single stocks or narrower thematic funds carry higher permanent capital-loss risk.
