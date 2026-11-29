---
title: "Can You Beat a Time Traveller? Just DCA vs. 5 Market Timers"
sort: 9
collapse_code: true
---

# Can You Beat a Time Traveller? I Pitted "Just DCA" Against 5 Market Timers (With Real Dividends, 1990–2026)

**Author:** [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/) · **Dataset:** `VFINX` Unadjusted NAV & Dividend Records (July 1990–October 2026, 436 Months)

## Executive Summary

After seeing that `-10%` pullbacks are basically an annual tax in equities ([Part 1](/DS_finance/market_crashing_part1.html) and [Intra-Year Drawdowns](/DS_finance/intrayear_drawdowns.html)), the next question newer investors always ask is whether they should hoard cash for dips, keep an 80/20 "warchest" on the side, or just blindly DCA every month no matter what. Most internet stories (like *"Bob, the World's Worst Market Timer"*) only test **one** cherry-picked 30-year window. Depending on whether you started right before a crash or right after one, one lucky window can tell you literally whatever story you want.

To test this properly without fudging dividends, I reconstructed **VFINX's actual unadjusted daily share price** from its adjusted close and quarterly dividend payout records (`June 1990–November 2026`). In the simulation, **Just DCA** automatically reinvests every dividend on the ex-dividend date, whereas any investor waiting for signals collects paid dividends into their idle cash bucket until a buy trigger fires. Across **all rolling 5Y (`376`), 10Y (`316`), 15Y (`256`), 20Y (`196`), and 30Y (`76`) windows** at `0%`, `3%`, and `5%` cash yields:

No, you cannot beat a **True Time Traveller** (they literally know every future price), yet mindless **Just DCA** trails them by only **1.38% to 2.03% per year** over 30 years. A **Professional Trader** with crystal-ball foresight on `≥5%` bottoms barely matches DCA (`-0.05%` to `+0.17%` p.a. over 30 years). Take away that crystal ball with a realistic **Rule-Based `-10%` Buyer**, and they lose to Just DCA **100.0% of the time** across every 10–30 year window at `0%` and `3%` cash (`97.2%` at `5%` cash). Even the **80% DCA + 20% Warchest** (and every other split/trigger in a 16-cell grid) lost **100.0% of the time** at `-10%` triggers while offering less than `1%` drawdown protection.

---

## 1. Reconstructing Unadjusted Prices & Meet the 6 Strategies

Every single person receives the exact same **`$1,000` paycheck every month** (`$120k` over 10 years), tested at `0%` idle cash, `3% p.a.` HYSA/T-bill yield, and a `5% p.a.` cash sensitivity check. Across this 36-year stretch, unadjusted `VFINX` saw `39` drops of `5%+` and `12` drops of `10%+` from a prior peak.

1. **True Time Traveller:** Knows every future daily price. Buys when today is the lowest remaining price before the end, otherwise casually hoards cash and dividends for future crashes (like saving `$39k` for March 2020, totally realistic right?).
2. **Professional Trader (`≥5%` Bottoms):** Has uncanny chart-reading superpowers and deploys cash and dividends on the *exact bottom day* of every `5%+` drop.
3. **Rule-Based `-10%` Buyer (No Foresight):** Zero crystal ball. Saves `$1,000/month` plus dividends in cash and automatically buys on the very first day `VFINX` drops `10%+` below its 52-week high. This is what *"I'll just wait for a 10% correction"* actually looks like in real life.
4. **80% DCA + 20% Warchest (`-10%` Dip):** Invests `$800/month` immediately, puts `$200/month` plus dividends into a warchest, and fires the reserve whenever `VFINX` sits `10%+` below its 52-week high.
5. **Only Buys at the Peak:** Our cursed investor. Hoards paychecks and dividends and only buys on the exact peak day right before each `10%+` drop. (Bless their soul.)
6. **Just DCA (Benchmark):** Throws `$1,000` into `VFINX` on the 1st trading day of every month and reinvests every dividend immediately without even opening Yahoo Finance.

![Meet the 6 Strategies: How Each One Actually Buys VFINX (2016-2026)](/assets/images/timing_vs_dca/05b_meet_the_5_investors.png)

In the recent 2016–2026 decade (`0%` cash), look at panel 3 (**Rule-Based `-10%` Buyer**): without foresight, they missed the entire 2017 bull run, bought too early on the way down in 2022, finished at **`$261,170`** (trailing Just DCA's **`$272,813`**), and still ended the decade holding **`$20,382`** of stranded cash waiting for the next dip. Even the **80/20 Warchest** (panel 4) fired `36` times yet still finished behind (`$269,926` vs. `$272,813`).

```python
import numpy as np
import pandas as pd

# Reconstruct unadjusted NAV from adjusted closes + quarterly VFINX dividends
px_df = pd.read_csv("stock prices.csv", parse_dates=["Date"])
vfinx_adj = px_df.loc[px_df["Ticker"] == "VFINX"].set_index("Date")["Close"].dropna().sort_index()

div_df = pd.read_csv("VFINX dividend.csv")
div_df["Date"] = pd.to_datetime(div_df["Date"], utc=True).dt.tz_localize(None).dt.normalize()
divs = div_df.set_index("Date")["Dividends"].reindex(vfinx_adj.index, fill_value=0.0)

# Back-compute unadjusted share price via backward total-return adjustment factor
adj_factor = pd.Series(1.0, index=vfinx_adj.index)
unadj = vfinx_adj.copy()
for dt in reversed(vfinx_adj.index[1:]):
    i = vfinx_adj.index.get_loc(dt)
    r_tot = vfinx_adj.iloc[i] / vfinx_adj.iloc[i - 1]
    if divs.iloc[i] > 0:
        # P_unadj[i-1] = (P_unadj[i] + D[i]) / r_tot
        unadj.iloc[i - 1] = (unadj.iloc[i] + divs.iloc[i]) / r_tot
    else:
        unadj.iloc[i - 1] = unadj.iloc[i] / r_tot
```

---

## 2. How Often Does "Just DCA" Win?

![How Often Just DCA Outperforms Each Timing Strategy (Jul 1990-Oct 2026)](/assets/images/timing_vs_dca/06_dca_vs_timing_winrates.png)

Can you beat a **True Time Traveller**? **0.0%** across every horizon (turns out knowing the future is a slight edge). Give a **Professional Trader** crystal-ball foresight on exact `5%+` bottom days, and at `0%` cash Just DCA still beats them `43.4%–71.1%` across 10–30 year windows (though at `3%` HYSA interest, the crystal-ball trader wins `71.2%` of 10Y windows and `100.0%` of 30Y windows).

Take away that crystal ball so the dip buyer follows a real rule (**Rule-Based `-10%` Buyer**), and their win rate collapses completely: **Just DCA beat them 100.0% of the time** across every 10, 15, 20, and 30-year window at both `0%` and `3%` cash (`97.2%` at 10Y and `100.0%` at 20–30Y even at `5%` cash!). Both the **80/20 Warchest** and **Peak Buyer** also lost **100.0% of the time** across 10–30 years (`98.4%` at 10Y for 80/20 even at `5%` cash). Checking the three completely non-overlapping decades from Oct 1996 to Oct 2026 (`3%` cash) confirms **Just DCA won 3 out of 3 independent decades** against the Rule-Based `-10%` Buyer, 80/20 Warchest, and Peak Buyer.

---

## 3. By How Much? Ending Wealth & Annualized IRR Gaps

![Median Total Wealth Difference: How Much Does Just DCA Beat Each Person](/assets/images/timing_vs_dca/09_avg_outperformance_by_horizon.png)

![Median Annualized Return Difference (IRR) by Horizon](/assets/images/timing_vs_dca/09b_avg_annualized_outperformance.png)

| Strategy (`10Y` Rolling, `N = 316`, `$120k` Put In) | `0%` Cash Median Val | Median Wealth Edge (`DCA` vs. Them) | `0%` Cash IRR Edge | `3%` Cash IRR Edge |
| :--- | :---: | :---: | :---: | :---: |
| **Just DCA (Benchmark)** | `$204,293` | `0.0%` | `0.00% p.a.` (`10.26%` IRR) | `0.00% p.a.` (`10.26%` IRR) |
| **True Time Traveller (Daily Lows)** | `$245,549` | `-17.0%` | `-3.53% p.a.` (`13.72%` IRR) | `-4.28% p.a.` (`14.48%` IRR) |
| **Professional Trader (`>=5%` Bottoms)** | `$199,264` | `-0.8%` | `-0.15% p.a.` (`9.79%` IRR) | `-0.59% p.a.` (`10.53%` IRR) |
| **Rule-Based `-10%` Buyer (No Foresight)** | `$178,197` | `+7.5%` | `+1.40% p.a.` (`7.67%` IRR) | `+0.81% p.a.` (`8.63%` IRR) |
| **80/20 Warchest (`-10%` Dip)** | `$198,989` | `+1.9%` | `+0.37% p.a.` (`9.77%` IRR) | `+0.22% p.a.` (`9.92%` IRR) |
| **Only Buys at the Peak (`>=10%` Tops)** | `$131,083` | `+36.5%` | `+6.01% p.a.` (`1.74%` IRR) | `+4.71% p.a.` (`3.27%` IRR) |

Over **30 years (`0%` cash)**, **Just DCA** earned **`10.01% p.a.`** vs. **`11.39% p.a.`** for a literal **Time Traveller**, a median gap of `1.38%` per year (`2.03% p.a.` at `3%` cash). Meanwhile, the crystal-ball **Professional Trader** earned within `0.05%–0.17%` per year of Just DCA over three decades (congratulations on timing 39 dips for an extra 0.1% a year). Without foresight, the **Rule-Based `-10%` Buyer** trailed Just DCA by **`0.83%–1.06%` per year** (`17.3%–22.4%` ending wealth over 30Y), and the **80/20 Warchest** trailed by **`0.22%–0.30%` per year** (`4.4%–5.9%` ending wealth over 30Y).

![10-Year Rolling Ending Wealth and Full Outperformance Range](/assets/images/timing_vs_dca/07_dca_vs_timing_wealth_gap.png)

Even **Only Buys at the Peak** still turned `$120k` into **`$131k`** (`$142k` at `3%` cash) over 10 years, and turned `$360k` into **`$1.20M`** (`$1.32M` at `3%` cash) over 30 years compared to **`$2.08M`** for Just DCA. Notice also how the **80/20 Warchest** and **Rule-Based `-10%` Buyer** sit completely to the right of the `0%` tie line: neither beat 100% Just DCA in a single 10-year window since 1990.

---

## 4. Real Case Studies: Why Rules Break Down Without a Crystal Ball

![Real Historical Case Studies: Why Single Backtests Mislead and Rules Need No Crystal Ball](/assets/images/timing_vs_dca/11_case_studies_winners_losers.png)

![Chronological 10-Year Rolling Performance (Jul 1990-Oct 2026)](/assets/images/timing_vs_dca/08_timing_over_time_10y.png)

Looking at three real windows explains why single backtests mislead people. In **Mar 1998–Mar 2003** (left panel, `6.9%` of 5Y windows at `3%` cash), the Peak Buyer accidentally beat Just DCA (`$52.7k` vs. `$44.1k`) only because no new peak arrived after 2000 before the window ended. In **Nov 1990–Nov 2000** (center), `VFINX` went `6.75 years` without a `-10%` dip, starving crash waiters while Just DCA hit `$323.6k` vs. `$194.9k` for the Rule-Based `-10%` Buyer. Even in **Apr 1999–Apr 2009** (right, the single best crash decade ever), where the crystal-ball Professional Trader beat Just DCA (`$104.9k` vs. `$90.2k`), the realistic **Rule-Based `-10%` Buyer still lost (`$84.4k` vs. `$90.2k`)**, because buying at the first `-10%` drop in 2000 and 2008 meant riding the rest of a `-50%` crash down after sitting out 1999 in cash.

---

## 5. Does an 80/20 Warchest Protect You (or Any Other Split)?

![Does an 80/20 Warchest Actually Protect You During Crashes](/assets/images/timing_vs_dca/10_warchest_drawdowns.png)

Across the complete **2020–2023 double-crash cycle** (`$48k` put in), both Just DCA and 80/20 Warchest (`3%` cash) suffered the exact same **`-28.4%`** maximum drawdown (`-28.44%` vs. `-28.44%`), while Just DCA finished ahead (`$60,690` vs. `$60,484`). The exact same non-protection held in `2000–2004` (`-21.5%` vs. `-21.5%`), `2007–2012` (`-27.9%` vs. `-28.0%`), and across all rolling windows (`-33.4%` vs. `-33.1%` at 10Y, `-48.8%` vs. `-47.8%` at 20Y). Even in the worst `10%` of crash windows, 80/20 saved under `1%` (`-45.7%` vs. `-44.9%` at 10Y). The moment a `-10%` dip hits, your cash deploys straight into stocks, leaving you 100% exposed if it keeps dropping.

![Does ANY Warchest Split or Crash Trigger Beat 100% DCA](/assets/images/timing_vs_dca/14_warchest_grid_heatmap.png)

Testing a **16-combination grid** (`90/10`, `80/20`, `70/30`, `50/50` splits across `-5%`, `-10%`, `-15%`, `-20%` triggers) shows **not a single cell beat 100% Just DCA at the median** (`0%` or `3%` cash). Bigger cash slices or deeper triggers only widened the lag (up to `+9.30%` at `0%` cash and `+5.93%` at `3%` cash for `50/50` waiting on `-20%`). Plus, our backtest assumes you robotically fire cash at terrifying troughs like Oct 2002 (`-49.1%`), Mar 2009 (`-56.6%`), and Mar 2020 (`-34.1%`), whereas real humans usually freeze and keep waiting for `-30%` or `-40%` that never comes.

---

## 6. Two Biggest Beginner Fears: Peak Starts & Lost Decades

![Addressing Two Biggest Beginner Fears: Peak-Start Crashes and Lost Decades](/assets/images/timing_vs_dca/12_investor_fears_underwater_lost_decade.png)

What if you start `$1,000/month` DCA on the **exact peak day** before the four worst crashes since 1990? Because monthly paychecks buy cheaper shares on the way down, DCA broke even roughly **twice as fast** as a Day-1 lump sum: `37` vs. `74` months after Sep 2000 (`118` months to clear the second 2008 dip permanently), `23` vs. `58` months after Oct 2007, `2` vs. `6` months after Feb 2020, and `7` vs. `23` months after Jan 2022. And in the **2000–2010 "Lost Decade"** (right panel), where a Day-1 `$120k` lump sum ended **down `-15.2%` (`$101.7k`)**, steady `$1,000/month` DCA still finished positive at **`$125,903` (`+4.9%`)**, beating both the 80/20 Warchest (`$124,816`) and Rule-Based `-10%` Buyer (`$121,278`).

---

## 7. Bonus Insights: Why Cash Drag Hurts & What About Extra Windfalls?

![Bonus Insight #1: Why Cash Drag Hurts So Much (1990-2026)](/assets/images/timing_vs_dca/13_bonus_highs_and_droughts.png)

Why does waiting for `-10%` hurt so much even when cash pays `3%–5%`? Across `1990–2026`, `VFINX` spent **`68.8%`** of all trading days within `5%` of a 52-week high and **`81.2%`** of all days *above* a `-10%` buy trigger, while consecutive `-10%` droughts lasted **`6.75 years`** (`1991–1997`), **`4.61 years`** (`2003–2008`), **`3.67 years`** (`2011–2015`), **`1.97 years`** (`2016–2018`), and **`1.64 years`** (`2020–2022`).

![Bonus Insights #2 & #4: Warchest Grid Search & Extra Windfalls](/assets/images/timing_vs_dca/14_bonus_warchest_grid_and_windfalls.png)

Even if your dip cash isn't withheld from monthly paychecks and comes as a **separate extra bonus windfall** (Bonus #4 above), investing that bonus immediately still beats waiting for a `-10%` dip in **`100.0%` of 10Y windows (`+0.68%` edge) at `0%` cash** and **`97.8%` of 10Y windows (`+0.44%` edge) at `3%` cash**.

```python
def monthly_irr(cashflows: np.ndarray) -> float:
    """Solve NPV(r) = 0 for monthly cashflows; return annualized money-weighted IRR."""
    roots = np.roots(cashflows)
    real_pos = roots[np.isreal(roots) & (roots.real > 0)].real
    best_x = real_pos[np.argmin(np.abs(real_pos - 1.0))]
    r_m = (1.0 / best_x) - 1.0
    return (1.0 + r_m) ** 12 - 1.0
```

---

## The Takeaway

Unless you own a working DeLorean, trying to outsmart monthly DCA by hoarding dry powder is mostly theatre. Even after accounting for actual unadjusted share prices, explicit dividend cash payouts, and `3%–5%` cash yields, a literal **Time Traveller** only beats mindless `$1,000/month` DCA by **`1.38%–2.03%` per year** over 30 years. Without a crystal ball, the realistic **Rule-Based `-10%` Buyer** lost **100.0% of the time** over 10–30 years (`0.83%–1.06%` p.a. behind), and every warchest split (`90/10` through `50/50`) lost at `-10%` triggers while saving under `1%` in crashes. Automate the monthly buy, reinvest dividends, keep your emergency cash separate, and go touch grass.
