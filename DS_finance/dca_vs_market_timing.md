---
title: "Can You Beat a Time Traveller? Just DCA vs. 5 Market Timers"
sort: 9
collapse_code: true
---

# Can You Beat a Time Traveller? I Pitted "Just DCA" Against 5 Market Timers (With Real Dividends, 1980–2026)

**Author:** [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/) · **Dataset:** `VFINX` Unadjusted NAV & Dividend Records (January 1980–November 2026, 11,823 Trading Days, 188 Dividend Payouts)

## Executive Summary

After seeing that `-10%` pullbacks are basically an annual tax in equities ([Part 1](/DS_finance/market_crashing_part1.html) and [Intra-Year Drawdowns](/DS_finance/intrayear_drawdowns.html)), the next question newer investors always ask is whether they should hoard cash for dips, keep an 80/20 "warchest" on the side, or just blindly DCA every month no matter what. Most internet stories (like *"Bob, the World's Worst Market Timer"*) only test **one** cherry-picked 30-year window. Depending on whether you started right before a crash or right after one, one lucky window can tell you literally whatever story you want.

To test this properly across **46 years** without fudging dividends, I reconstructed **VFINX's actual unadjusted daily share price** from its adjusted close and `188` quarterly dividend payout records (`January 1980–November 2026`). In the simulation, **Just DCA** automatically reinvests every dividend on the ex-dividend date, whereas any investor waiting for signals collects paid dividends into their idle cash bucket until a buy trigger fires. Across **562 complete months** (`January 1980–October 2026`), simulating **all rolling 5Y (`502`), 10Y (`442`), 15Y (`382`), 20Y (`322`), and 30Y (`202`) windows** at `0%`, `3%`, and `5%` cash yields shows:

No, you cannot beat a **True Time Traveller** (they literally know every future price), yet mindless **Just DCA** trails them by only **1.18% to 1.68% per year** over 30 years. A **Professional Trader** with crystal-ball foresight on `≥5%` bottoms actually *trails* Just DCA (`0.8%` at 10Y, `1.0%` at 30Y) at `0%` cash, and stays within `0.05%–0.16%` p.a. over 30 years. Take away that crystal ball with a realistic **Rule-Based `-10%` Buyer**, and they lose to Just DCA **100.0% of the time** across every 10–30 year window at `0%` and `3%` cash (`98.0%` at 10Y, `99.7%` at 15Y, `100.0%` at 20–30Y at `5%` cash). Even the **80% DCA + 20% Warchest** (and every other split/trigger in a 16-cell grid) lost **100.0% of the time** at `-10%` triggers while offering under `1%` drawdown protection.

---

## 1. Reconstructing Unadjusted Prices & Meet the 6 Strategies

Every single person receives the exact same **`$1,000` paycheck every month** (`$120k` over 10 years), tested at `0%` idle cash, `3% p.a.` HYSA/T-bill yield, and a `5% p.a.` cash sensitivity check. Across this 46-year stretch, unadjusted `VFINX` saw `53` drops of `5%+` and `19` drops of `10%+` from a prior peak.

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

unadj = vfinx_adj.copy()
for i in range(len(vfinx_adj) - 1, 0, -1):
    r_tot = vfinx_adj.iloc[i] / vfinx_adj.iloc[i - 1]
    if divs.iloc[i] > 0:
        unadj.iloc[i - 1] = (unadj.iloc[i] + divs.iloc[i]) / r_tot
    else:
        unadj.iloc[i - 1] = unadj.iloc[i] / r_tot
```

---

## 2. How Often Does "Just DCA" Win?

![How Often Just DCA Outperforms Each Timing Strategy (Jan 1980-Oct 2026)](/assets/images/timing_vs_dca/06_dca_vs_timing_winrates.png)

Can you beat a **True Time Traveller**? **0.0%** across every horizon (turns out knowing the future is a slight edge). Give a **Professional Trader** crystal-ball foresight on exact `5%+` bottom days, and at `0%` cash Just DCA still beats them **`55.4%` of 10Y windows and `74.8%` of 30Y windows** (even at `3%` cash, where HYSA interest helped them win `64.0%` at 10Y and `99.5%` at 30Y, the dollar gap is tiny).

Take away that crystal ball so the dip buyer follows a real rule (**Rule-Based `-10%` Buyer**), and their win rate collapses completely: **Just DCA beat them 100.0% of the time** across every 10, 15, 20, and 30-year window at both `0%` and `3%` cash (`98.0%` at 10Y, `99.7%` at 15Y, and `100.0%` at 20–30Y even at `5%` cash!). Both the **80/20 Warchest** and **Peak Buyer** also lost **100.0% of the time** across 10–30 years (`98.9%` at 10Y and `100.0%` at 20–30Y for 80/20 at `5%` cash). Checking all four completely non-overlapping decades from Oct 1986 to Oct 2026 (`3%` cash) confirms **Just DCA won 4 out of 4 independent decades** against the Rule-Based `-10%` Buyer, 80/20 Warchest, and Peak Buyer.

---

## 3. By How Much? Ending Wealth & Annualized IRR Gaps

![Median Total Wealth Difference: How Much Does Just DCA Beat Each Person](/assets/images/timing_vs_dca/09_avg_outperformance_by_horizon.png)

![Median Annualized Return Difference (IRR) by Horizon](/assets/images/timing_vs_dca/09b_avg_annualized_outperformance.png)

| Strategy (`10Y` Rolling, `N = 442`, `$120k` Put In) | `0%` Cash Median Val | Median Wealth Edge (`DCA` vs. Them) | `0%` Cash IRR Edge | `3%` Cash IRR Edge |
| :--- | :---: | :---: | :---: | :---: |
| **Just DCA (Benchmark)** | `$223,216` | `0.0%` | `0.00% p.a.` (`11.93%` IRR) | `0.00% p.a.` (`11.93%` IRR) |
| **True Time Traveller (Daily Lows)** | `$257,792` | `-10.4%` | `-2.05% p.a.` (`14.63%` IRR) | `-2.57% p.a.` (`14.99%` IRR) |
| **Professional Trader (`>=5%` Bottoms)** | `$217,284` | `+0.8%` | `+0.14% p.a.` (`11.43%` IRR) | `-0.31% p.a.` (`11.78%` IRR) |
| **Rule-Based `-10%` Buyer (No Foresight)** | `$204,685` | `+7.5%` | `+1.40% p.a.` (`10.30%` IRR) | `+0.83% p.a.` (`10.85%` IRR) |
| **80/20 Warchest (`-10%` Dip)** | `$217,848` | `+2.0%` | `+0.37% p.a.` (`11.47%` IRR) | `+0.23% p.a.` (`11.59%` IRR) |
| **Only Buys at the Peak (`>=10%` Tops)** | `$152,908` | `+35.7%` | `+5.91% p.a.` (`4.74%` IRR) | `+4.69% p.a.` (`6.18%` IRR) |

Over **30 years (`0%` cash)**, **Just DCA** earned **`9.28% p.a.`** vs. **`10.46% p.a.`** for a literal **Time Traveller**, a median gap of `1.18%` per year (`1.68% p.a.` at `3%` cash). Meanwhile, the crystal-ball **Professional Trader** earned within `0.05%–0.16%` per year of Just DCA over three decades (congratulations on timing 53 dips for an extra 0.1% a year). Without foresight, the **Rule-Based `-10%` Buyer** trailed Just DCA by **`0.97%–1.20%` per year** (`20.2%–25.7%` ending wealth over 30Y), and the **80/20 Warchest** trailed by **`0.40%–0.50%` per year** (`7.9%–10.0%` ending wealth over 30Y).

![15-Year Rolling Ending Wealth and Full Outperformance Range](/assets/images/timing_vs_dca/07_dca_vs_timing_wealth_gap.png)

Zooming in on all **382 rolling 15-year windows (`$180,000` contributed)** shows the exact spread: at `0%` cash yield, **Just DCA** finished ahead at **`$411k`** versus **`$402k`** for the crystal-ball Professional Trader (winning `59.4%` of windows), while at `3%` cash yield HYSA interest pushed the Professional Trader slightly ahead (`$412k` vs. `$411k`). Even **Only Buys at the Peak** still turned `$180k` into **`$257k`** (`$282k` at `3%` cash) over 15 years, and turned `$360k` into **`$1.05M`** (`$1.14M` at `3%` cash) over 30 years compared to **`$1.81M`** for Just DCA. Notice also how the **80/20 Warchest** and **Rule-Based `-10%` Buyer** sit completely to the right of the `0%` tie line: neither beat 100% Just DCA in a single 15-year window since 1980.

---

## 4. Real Case Studies: Why Rules Break Down Without a Crystal Ball

Rather than cherry-picking one lucky decade, looking at three real historical windows individually shows both the portfolio growth and the exact buys and idle cash piling up behind the scenes.

![Case Study 1: Rare 5-Year Peak-Buyer Win (Mar 1998 to Mar 2003)](/assets/images/timing_vs_dca/11a_case_study_1998_2003_peak_win.png)

In **Case Study 1 (March 1998–March 2003, `3%` cash, `$60k` put in)**, we see one of the rare `5.2%` of 5-year windows where **Only Buys at the Peak** beat Just DCA (`$52,680` vs. `$44,138`). Looking at the bottom panels makes the fluke obvious: the Peak Buyer made just `3` trades (`$5k`, `$12k`, and `$8k` at the 1998, 1999, and 2000 tops), and because no new peak arrived after 2000 before the window closed, they accidentally sat in `$37,397` of cash earning a risk-free `3%` while Just DCA kept buying down into 2002.

![Case Study 2: Bull Market Starves Crash Waiters (Nov 1990 to Nov 2000)](/assets/images/timing_vs_dca/11b_case_study_1990_2000_bull_starves.png)

In **Case Study 2 (November 1990–November 2000, `0%` cash, `$120k` put in)**, `VFINX` went nearly seven years (`Jan 1991–Oct 1997`) without a `-10%` correction from its 52-week high. That starved the **Rule-Based `-10%` Buyer** into hoarding an `$82k` pile of idle cash until October 1997 (averaging `$29,348` idle across the decade) before finishing way behind at **`$194,902`** vs. **`$323,553`** for Just DCA (and `$309,517` for the Professional Trader).

![Case Study 3: Best Crash Decade Ever (Apr 1999 to Apr 2009)](/assets/images/timing_vs_dca/11c_case_study_1999_2009_crash_decade.png)

In **Case Study 3 (April 1999–April 2009, `0%` cash, `$120k` put in)**, we look at the single most favorable crash decade in the entire dataset. Here, the crystal-ball **Professional Trader** made just `7` perfectly timed buys (including `$32k` at the Oct 2002 trough and `$23k` at the Mar 2009 trough) to beat Just DCA (`$104,913` vs. `$90,236`). Yet look at the bottom right panel for the realistic **Rule-Based `-10%` Buyer**: without knowing where the real bottom is, they made `66` buys, dumped `$61k` immediately on the first `-10%` drop in early 2008, rode the rest of the `-56.6%` crash down, and **still lost to Just DCA (`$84,410` vs. `$90,236`)**.

![Chronological 10-Year Rolling Performance (Jan 1980-Oct 2026)](/assets/images/timing_vs_dca/08_timing_over_time_10y.png)

---

## 5. Does an 80/20 Warchest Protect You (or Any Other Split)?

![Does an 80/20 Warchest Actually Protect You During Crashes](/assets/images/timing_vs_dca/10_warchest_drawdowns.png)

Across the complete **2020–2023 double-crash cycle** (`$48k` put in), both Just DCA and 80/20 Warchest (`3%` cash) suffered the exact same **`-28.4%`** maximum drawdown (`-28.44%` vs. `-28.44%`), while Just DCA finished ahead (`$60,690` vs. `$60,484`). The exact same non-protection held in `1987–1989` (`-31.5%` vs. `-30.3%`), `2000–2004` (`-21.5%` vs. `-21.5%`), `2007–2012` (`-27.9%` vs. `-28.0%`), and across all rolling windows since 1980 (`-32.4%` vs. `-32.1%` at 10Y, `-45.9%` vs. `-45.6%` at 20Y). Even in the worst `10%` of crash windows, 80/20 saved under `1%` (`-44.0%` vs. `-43.8%` at 10Y; `-52.9%` vs. `-52.2%` at 20Y), clearing a 1 percentage point cushion in just `6.3%` of 10Y windows and `5.0%` of 20Y windows. The moment a `-10%` dip hits, your cash deploys straight into stocks, leaving you 100% exposed if it keeps dropping.

![Does ANY Warchest Split or Crash Trigger Beat 100% DCA](/assets/images/timing_vs_dca/14_warchest_grid_heatmap.png)

Testing a **16-combination grid** (`90/10`, `80/20`, `70/30`, `50/50` splits across `-5%`, `-10%`, `-15%`, `-20%` triggers) shows **not a single cell beat 100% Just DCA at the median** (`0%` or `3%` cash). Bigger cash slices or deeper triggers only widened the lag (up to `+10.85%` at `0%` cash and `+6.88%` at `3%` cash for `50/50` waiting on `-20%`). Plus, our backtest assumes you robotically fire cash at terrifying troughs like Aug 1982 (`-31.9%`), Oct 1987 (`-33.5%`), Oct 2002 (`-49.1%`), Mar 2009 (`-56.6%`), and Mar 2020 (`-34.1%`), whereas real humans usually freeze and keep waiting for `-30%` or `-40%` that never comes.

---

## 6. Two Biggest Beginner Fears: Peak Starts & Lost Decades

![Addressing Two Biggest Beginner Fears: Peak-Start Crashes and Lost Decades](/assets/images/timing_vs_dca/12_investor_fears_underwater_lost_decade.png)

What if you start `$1,000/month` DCA on the **exact peak day** before the four worst crashes since 1990? Because monthly paychecks buy cheaper shares on the way down, DCA broke even roughly **twice as fast** as a Day-1 lump sum: `37` vs. `74` months after Sep 2000 (`118` months to clear the second 2008 dip permanently), `23` vs. `58` months after Oct 2007, `2` vs. `6` months after Feb 2020, and `7` vs. `23` months after Jan 2022. And in the **2000–2010 "Lost Decade"** (right panel), where a Day-1 `$120k` lump sum ended **down `-15.2%` (`$101.7k`)**, steady `$1,000/month` DCA still finished positive at **`$125,903` (`+4.9%`)**, beating both the 80/20 Warchest (`$124,816`) and Rule-Based `-10%` Buyer (`$121,278`).

---

## 7. Bonus Insights: Time Near Highs & Multi-Year Droughts (1980–2026)

![Bonus Insight #1: Why Cash Drag Hurts So Much (1980-2026)](/assets/images/timing_vs_dca/13_bonus_highs_and_droughts.png)

Why does waiting for `-10%` hurt so badly even when cash pays `3%–5%`? Across `1980-01-02` to `2026-11-27`, `VFINX` spent **`64.7%`** of all trading days within `5%` of a 52-week high and **`14.1%`** between `-5%` and `-10%`. Put together, **`78.8%` of all trading days sit above a `-10%` buy trigger**, while only `21.2%` are `-10%` or deeper (and just `8.0%` are `-20%` or deeper). Meanwhile, consecutive droughts without a `-10%` dip stretched for **`6.75 years`** (`1991–1997`), **`4.61 years`** (`2003–2008`), **`3.67 years`** (`2011–2015`), **`1.97 years`** (`2016–2018`), **`1.64 years`** (`2020–2022`), and **`1.56 years`** (`2025–2026`).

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

Unless you own a working DeLorean, trying to outsmart monthly DCA by hoarding dry powder is mostly theatre. Even after accounting for actual unadjusted share prices, `188` historical dividend payouts, and `3%–5%` cash interest rates across `46` years, a literal **Time Traveller** only beats mindless `$1,000/month` DCA by **`1.18%–1.68%` per year** over 30 years. Without a crystal ball, the realistic **Rule-Based `-10%` Buyer** lost **100.0% of the time** over 10–30 years (`0.97%–1.20%` p.a. behind), and every warchest split (`90/10` through `50/50`) lost at `-10%` triggers while saving under `1%` in crashes. Automate the monthly buy, reinvest dividends, keep your emergency cash separate, and go touch grass.
