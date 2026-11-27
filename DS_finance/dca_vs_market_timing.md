---
title: "Can You Beat a Time Traveller? DCA vs. 5 Market Timers"
sort: 9
collapse_code: true
---

# Can You Beat a Time Traveller? I Pitted "DCA Only" Against 5 Types of Market Timers (1980–2026)

**Author:** [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/) · **Dataset:** 46 Years of `VFINX` Daily Closes (June 1980 – November 2026)

## Executive Summary

After seeing that `-10%` pullbacks are basically an annual tax in equities ([Part 1](/DS_finance/market_crashing_part1.html) & [Intra-Year Drawdowns](/DS_finance/intrayear_drawdowns.html)), the next question every new-ish investor asks is: *"Okay smart guy, should I hoard cash for dips, keep a 10% warchest on the side, or just blindly DCA every month?"*

Most internet stories (like *"Bob, the World's Worst Market Timer"*) test **one** cherry-picked 30-year window. Depending on whether you started right before a crash or right after one, one lucky window can tell you literally whatever story you want. So instead, I tested **46 years of `VFINX`** across **all rolling 5Y (`497`), 10Y (`437`), 15Y (`377`), 20Y (`317`), and 30Y (`197`) windows** at both **0% idle cash** and **3% p.a. HYSA/T-bill yield**.

**The TL;DR:**
- No, you cannot beat a **True Time Traveller**—obviously, they literally know every future closing price—yet over 30 years, mindless **DCA Only** trails them by a median of just **0.81% to 1.14% per year**.
- Even a **Jittery Pro Trader** who magically nails the exact bottom of all 58 dips (`≥5%`) only beats DCA by **0.10% to 0.22% per year** over 30 years.
- Waiting for `≥10%` crashes (**Very Pro Trader**) *loses* to DCA **more than half the time** (`53.3%` at 10Y, `80.7%` at 30Y at `0%` cash)—even with a literal crystal ball!
- And the Reddit-famous **90% DCA + 10% Warchest (`-10%` Dip)** lost to `100%` DCA in **100.0% of every 10Y, 15Y, 20Y, and 30Y window** since 1980.

---

## 1. Meet the 6 Investors (`$1,000/month`, Zero Excuses)

Every single person receives the exact same **`$1,000` paycheck every month** (`$120k` over 10 years). Here is our cast of characters:

1. **True Time Traveller:** Knows every future daily price. Buys monthly when prices are heading up, and hoards cash for exact future bottoms (like casually saving `$35k` for the March 2020 COVID low—totally realistic, right?).
2. **Jittery Pro Trader (`≥5%` Bottoms):** Has uncanny chart-reading superpowers and deploys waiting cash on the *exact bottom day* of all 58 drops of `≥5%`.
3. **Very Pro Trader (`≥10%` Bottoms):** Too cool for tiny 5% dips; waits strictly for the *exact bottom day* of all 19 crashes of `≥10%`.
4. **90% DCA + 10% Warchest (`-10%` Dip):** The Reddit compromise—invests `$900` monthly and parks `$100` in cash, firing the whole warchest whenever `VFINX` drops `>10%` from its 52-week high.
5. **Only Buys at the Peak:** Our cursed investor. Saves every monthly paycheck and deploys it on the exact top right *before* every `≥10%` drop. (Bless their soul.)
6. **DCA Only (Benchmark):** Throws `$1,000` into `VFINX` on the 1st trading day of every month without even opening Yahoo Finance.

![Meet the 6 Investors: How Each One Actually Buys VFINX (2016-2026)](/assets/images/timing_vs_dca/05b_meet_the_5_investors.png)

Look at those shaded sawtooth triangles in the 2016–2026 example above: while **DCA Only** keeps `$0` idle across 120 steady buys, the **Very Pro Trader** and **Peak Buyer** only make **5 giant trades in ten years** and leave **`$11,491` to `$12,031`** sitting on the sidelines on average.

```python
import numpy as np
import pandas as pd

def simulate_dca_vs_warchest(prices: pd.Series, monthly_cash: float = 1000.0,
                             warchest_frac: float = 0.10, dip_trigger: float = -0.10,
                             cash_rate_annual: float = 0.03):
    """Compare 100% monthly DCA vs (1 - warchest_frac) DCA + dip-triggered warchest."""
    first_days = prices.groupby(prices.index.to_period("M")).apply(lambda g: g.index[0])
    roll_high = prices.rolling(252, min_periods=1).max()
    dd_52w = prices / roll_high - 1.0
    r_daily = (1.0 + cash_rate_annual) ** (1.0 / 252.0) - 1.0

    dca_shares, wc_shares, wc_cash = 0.0, 0.0, 0.0
    buy_dates = set(first_days.values)

    for dt, px in prices.items():
        wc_cash *= (1.0 + r_daily)
        if dt in buy_dates:
            dca_shares += monthly_cash / px
            wc_shares += (monthly_cash * (1.0 - warchest_frac)) / px
            wc_cash += monthly_cash * warchest_frac
        if dd_52w.loc[dt] <= dip_trigger and wc_cash > 0:
            wc_shares += wc_cash / px
            wc_cash = 0.0

    last_px = prices.iloc[-1]
    return dca_shares * last_px, wc_shares * last_px + wc_cash
```

---

## 2. How Often Does "DCA Only" Actually Win?

![How Often DCA Only Outperforms Each Investor (1980-2026)](/assets/images/timing_vs_dca/06_dca_vs_timing_winrates.png)

- **Can you beat a True Time Traveller?** **0.0%** across every horizon. Shocking, I know—turns out knowing the future is a slight edge.
- **The Dip-Timer Paradox (`≥5%` vs. `≥10%`):** Notice how the **Jittery Pro Trader (`≥5%`)** beats DCA most of the time (`67%–87%` at `0%` cash, `86%–100%` at `3%` cash), while the **Very Pro Trader (`≥10%`)** *loses* to DCA in **`53.3%` of 10Y windows and `80.7%` of 30Y windows** (`0%` cash). Why? Waiting for `10%+` crashes strands you in cash for years while the bull market runs away without you.
- **90/10 Warchest & Peak Buyer:** **DCA Only** beat the 90/10 Warchest in **100.0% of all 10Y, 15Y, 20Y, and 30Y windows** (at both `0%` and `3%` cash!), and beat the cursed Peak Buyer **100.0%** of the time over 10–30 years.

---

## 3. By How Much? Ending Wealth & Annualized IRR Gaps

Win rates don't tell us whether we're missing out on a yacht or a bowl of laksa. Looking at **median rolling ending wealth** and **annualized IRR** puts the numbers in perspective:

![Median Total Ending Wealth Difference across 5Y to 30Y horizons](/assets/images/timing_vs_dca/09_avg_outperformance_by_horizon.png)

![Median Annualized Return Difference (IRR) across 5Y to 30Y horizons](/assets/images/timing_vs_dca/09b_avg_annualized_outperformance.png)

| Strategy (`10Y` Rolling, `N = 437`, `$120k` Put In) | `0%` Cash Median Wealth | Wealth Edge (`DCA` vs. Them) | `0%` Cash IRR Gap | `3%` Cash IRR Gap |
| :--- | :---: | :---: | :---: | :---: |
| **DCA Only (Benchmark)** | `$222,448` | `0.0%` | `0.00% p.a.` (`11.87%` IRR) | `0.00% p.a.` (`11.87%` IRR) |
| **True Time Traveller** | `$254,853` | `-9.8%` | `-1.93% p.a.` | `-2.33% p.a.` |
| **Jittery Pro Trader (`≥5%` Bottoms)** | `$224,049` | `-1.6%` | `-0.30% p.a.` | `-0.66% p.a.` |
| **Very Pro Trader (`≥10%` Bottoms)** | `$217,095` | `+1.6%` | `+0.29% p.a.` | `-0.31% p.a.` |
| **90/10 Warchest (`-10%` Dip)** | `$219,349` | `+0.7%` | `+0.13% p.a.` | `+0.08% p.a.` |
| **Only Buys at the Peak** | `$153,342` | `+34.0%` | `+5.64% p.a.` | `+4.42% p.a.` |

Let that sink in:
- Over **30 years (`0%` cash)**, **DCA Only** earned **`9.28% p.a.`** vs. **`10.12% p.a.`** for a literal **Time Traveller**—a gap of just **`0.81%` per year** (`1.14% p.a.` at `3%` cash).
- Even if you magically snipe the exact bottom of all 58 `≥5%` dips for 30 years, you beat mindless monthly DCA by **`0.10%` to `0.22%` per year** (`1.3%–2.2%` ending wealth at `0%` cash). Congratulations on checking the charts every morning for 30 years to earn an extra 0.1% a year!
- And even the **Peak Buyer** still turned `$120k` into **`$153k`** (`$166k` at `3%` cash) over 10 years, and `$360k` into **`$1.18M`** over 30 years (vs. `$1.81M` for DCA Only). Staying in the market rescues even terrible timing.

![10-Year Rolling Ending Wealth and Full Outperformance Range](/assets/images/timing_vs_dca/07_dca_vs_timing_wealth_gap.png)

Look at the green 90/10 Warchest row on the right panel above: the *entire* min-to-max bar sits strictly to the right of `0%`—meaning `90/10` never beat `100%` DCA in a single 10-year window since 1980.

---

## 4. Why Single-Period Backtests Lie to You

![10-Year Rolling Portfolio Value and DCA Outperformance Over Time (1990-2026)](/assets/images/timing_vs_dca/08_timing_over_time_10y.png)

![Rare 5Y Peak Buyer Win and Extreme 10Y Windows (1990-2000 vs 1999-2009)](/assets/images/timing_vs_dca/11_case_studies_winners_losers.png)

- **Why the 10-year window you pick decides the winner:** Between **Nov 1990 and Nov 2000**, `VFINX` went nearly seven years (`6.8 yrs`) without a single `-10%` dip, so the Pro Trader sat in cash while DCA Only surged **`$324k` vs. `$186k` (`+74.3%`)**. Flip to **Apr 1999 – Apr 2009** (starting at the dot-com top and ending right at the March 2009 GFC bottom), and the Pro Trader beat DCA **`$137k` vs. `$90k`**.
- **The cursed Peak Buyer's 3.6% miracle:** In **Mar 1998 – Mar 2003** (just `3.6%` of 5Y windows at `3%` cash), the Peak Buyer accidentally beat DCA (`$49.4k` vs. `$44.1k`) only because *zero* new all-time highs occurred after Sep 2000—trapping them in `$30k` of 3% cash while DCA bought all the way down into 2002.

---

## 5. The 90/10 Warchest Reality Check (Droughts & 2026 Drawdowns)

![90% DCA + 10% Warchest vs 100% DCA and Dry Powder Droughts (1980-2026)](/assets/images/timing_vs_dca/09_warchest_90_10.png)

![2026 YTD Reality Check and Long-Term Max Drawdown](/assets/images/timing_vs_dca/10_warchest_drawdowns.png)

1. **Dry powder sits idle *forever*:** `VFINX` went **6.8 years** (Jan 1991 – Oct 1997) without a `-10%` dip, and **12.5 years** (Aug 1988 – Mar 2001) without a `-20%` crash. Even if you gave the `90/10` Warchest *God-Mode* hindsight to snipe exact `≥10%` bottoms, it still only tied DCA within `-0.8%` to `+0.3%`!
2. **And it doesn't even cushion long-term pain:** In the 2026 pullback (`-11.5%` on Nov 20), firing a `$1,116` warchest put `90/10` ahead by `+0.6%` (`$66` on `$11,000` put in—enjoy the fancy zi char). Over 5–20 year holds, however, median max drawdowns for **DCA Only vs. 90/10** are literally identical (**`-19.2%` vs `-19.2%`** at 5Y; **`-46.0%` vs `-45.9%`** at 20Y) because once you deploy on a `-10%` dip, you're 100% exposed if it keeps falling.

```python
# Computing money-weighted annualized return (IRR) via monthly cashflows
def monthly_irr(cashflows: np.ndarray) -> float:
    """Solve NPV(r) = 0 for monthly cashflows; return annualized IRR."""
    roots = np.roots(cashflows)
    real_pos = roots[np.isreal(roots) & (roots.real > 0)].real
    best_x = real_pos[np.argmin(np.abs(real_pos - 1.0))]
    r_m = (1.0 / best_x) - 1.0
    return (1.0 + r_m) ** 12 - 1.0
```

---

## The Takeaway

Unless you own a working DeLorean, trying to outsmart monthly DCA by hoarding dry powder is mostly theatre. A literal **Time Traveller** only beats mindless `$1,000/month` DCA by **`~0.8%–1.1%` per year** over 30 years, a **10%-crash sniper** loses to DCA **more than half the time** even with crystal-ball foresight, and a **90/10 Warchest** loses **100% of the time** over 10–30 years. Automate the monthly buy, keep your emergency cash separate, and go touch grass.
