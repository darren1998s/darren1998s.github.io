---
title: "Market Is Crashing?! What To Do (Part 2): After a -10% Drop & VWRA/VT Check"
sort: 7
collapse_code: true
---

# Market Is Crashing?! What To Do (Part 2): After a -10% Drop & VWRA/VT Check

**Author:** [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/) · **Companion:** [Part 1: Smooth Trend vs. Volatile Years](/DS_finance/market_crashing_part1.html)

## Executive Summary

Since 1993, `SPY` has crossed **`-10%` below a new all-time high 12 prior times**. In **9 of 12 cases (`75%`)**, the index was higher 12 months later with a **median `+20.4%` rebound**, and a head-to-head check confirms `VWRA.L` and `VT` move in lockstep with `SPY` during pullbacks.

---

## 1. Historical Forward Returns After Crossing `-10%` From ATH

![Every Time SPY Crossed -10% From ATH and Next 12M Hold vs DCA](/assets/images/market_crash_survival/fig4_post_correction_rebound.png)

| Trigger Episode (`-10%` from ATH) | Trigger DD | +1Y Hold | +1Y Monthly DCA | +2Y Hold | +3Y Hold |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1997–1999** *(4 episodes)* | -10.0% to -11.2% | +14.0% to +53.3% | +1.9% to +21.8% | -13.4% to +89.6% | -32.7% to +113.5% |
| **2000-04-14** *(Dot-Com)* | -11.4% | -11.4% | -13.3% | -16.8% | -29.4% |
| **2008-01-08** *(GFC)* | -10.8% | -33.2% | -23.4% | -13.9% | -2.0% |
| **2015 / 2018 (×2) / 2020** | -10.1% to -12.1% | +7.0% to +30.2% | -0.1% to +20.0% | +34.5% to +51.9% | +39.7% to +90.5% |
| **2022-02-22** *(Rate Hikes)* | -10.1% | -5.2% | **+1.0%** | +21.5% | +42.3% |
| **2025-03-13** | -10.0% | +22.8% | +6.9% | *TBD* | *TBD* |
| **Summary (All 12 Episodes)** | N/A | **9/12 pos (Med +20.4%)** | **9/12 pos (Med +5.8%)** | **8/11 pos (Med +35.1%)** | **8/11 pos (Med +42.3%)** |

Continuing monthly DCA cushions choppy bear markets: after the Feb 2022 `-10%` crossing, regular buys flipped a `-5.2%` 1-year hold into **`+1.0%`**, compounding to `+42.3%` by Year 3. Still, there is no 12-month guarantee (as 2000 and 2008 showed), which is why near-term cash for housing, tuition, or emergencies never belongs in stocks.

```python
ath = spy.cummax()
dd_ath = spy / ath - 1.0
crossings, in_dd, curr_ath = [], False, None
for dt, val in dd_ath.items():
    if ath.loc[dt] != curr_ath and val > -0.10:
        in_dd = False
    if not in_dd and val <= -0.10:
        in_dd, curr_ath = True, ath.loc[dt]
        idx = spy.index.get_loc(dt)
        fwd_1y = spy.iloc[idx + 252] / spy.loc[dt] - 1.0 if idx + 252 < len(spy) else None
        crossings.append((dt.date(), val, fwd_1y))
```

---

## 2. Reality Check: Does `VWRA` / `VT` Behave Like `SPY`?

![2026 Reality Check: VWRA, VT and SPY Move Together](/assets/images/market_crash_survival/fig5_vwra_vt_reality_check.png)

In both 2026 pullbacks, global funds moved almost identically to the US index: during the H1 Strait of Hormuz shock, `SPY` fell `-8.88%`, `VT` `-9.67%`, and `VWRA.L` `-8.78%`; during the Oct–Nov 2026 pullback, `SPY` fell `-11.46%`, `VT` `-11.94%`, and `VWRA.L` `-10.54%` (adjusted). Across 2020–2025, `VWRA.L` and `VT` actually experienced a `-10%+` intra-year dip in **4 out of 6 years** (`SPY`: `3/6`), proving routine 10% corrections are universal across global equities.
