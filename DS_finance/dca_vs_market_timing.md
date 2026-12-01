---
title: "Can You Beat a Time Traveller? Just DCA vs. 5 Market Timers"
sort: 9
collapse_code: true
---

# Can You Beat a Time Traveller? I Pitted "Just DCA" Against 5 Market Timers (With Real Dividends, 1980–2026)

**Author:** [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/) · **Dataset:** `VFINX` Unadjusted NAV & Dividend Records (January 1980–November 2026, 11,824 Trading Days, 188 Dividend Payouts)

## Key Takeaways (TL;DR)

**1. No, you cannot beat a Time Traveller, but blind monthly DCA gets remarkably close.** Across `46+` years of `VFINX` (`Jan 1980–Nov 2026`, dividends swept into monthly Day 1 buys), the median annualized gap between knowing every future low and investing `$1,000` on the first trading day of every month is just **`1.19% to 1.69% per year`** over 30 years.

**2. Realistic dip-buying rules lost 100.0% of the time over 10 to 30 years.** Take away future foresight, and both the **Rule-Based `-10%` Buyer** (trailing by `0.82% to 1.39% per year` over 10Y) and the **80/20 Warchest** (trailing by `0.22% to 0.37% per year` over 10Y) lost to Just DCA in every single rolling 10, 15, 20, and 30-year window at both `0%` and `3%` cash yield, plus all 4 non-overlapping decades since 1986.

**3. Nailing "every 5% bottom" is nearly impossible and barely pays.** Even with `3%` interest on cash, the crystal-ball **Professional Trader** has to guess **13 consecutive exact bottoms right over 15 years (`30` in a row over 30 years)** just to earn a median `$2k` (`0.22% per year` over 15Y; `0.17% per year` over 30Y), while still losing `55.1%` (`10Y`) and `70.9%` (`30Y`) of windows at `0%` cash yield.

**4. Even Peak-Only investing crushed staying in cash, and starting right before a crash recovers fast.** Leaving cash in a `3%` savings account yielded `$580.1k` over 30 years versus `$1.14M` for **Only Buys at the Peak**. Meanwhile, starting monthly DCA on the exact `2007` and `2022` peaks recovered to profit roughly twice as fast as the market itself, and even turned the `2000–2010` Lost Decade positive (`+4.9%` vs. `-15.2%`).

---

## Study Design & How the Simulation Works

After seeing that `-10%` pullbacks are basically an annual tax in equities ([Part 1](/DS_finance/market_crashing_part1.html) and [Intra-Year Drawdowns](/DS_finance/intrayear_drawdowns.html)), the next question newer investors always ask is whether they should hoard cash for dips, keep an 80/20 "warchest" on the side, or just blindly DCA every month no matter what. Most internet stories (like *"Bob, the World's Worst Market Timer"*) only test **one** cherry-picked 30-year window. Depending on whether you started right before a crash or right after one, one lucky window can tell you literally whatever story you want.

To test this properly across **nearly 47 years** without fudging dividends, I reconstructed **VFINX's actual unadjusted daily share price** from its adjusted close and `188` quarterly dividend payout records (`January 1980–November 2026`). Why simulate every trading day instead of monthly closes? Real timers do not sit on their hands until month-end if crashes like Black Monday (`October 19, 1987`) or `October 27, 1997` drop `10%+` mid-month and bounce, and daily bars let dividends accrue on their exact ex-dividend dates. For **every strategy including Just DCA**, paid dividends sit in cash earning the stated cash yield until that strategy's next buy day, so Just DCA genuinely buys only once a month on the 1st trading day instead of making extra mid-month dividend trades. Across **563 complete months** (`January 1980–November 2026`), simulating **all rolling 5Y (`503`), 10Y (`443`), 15Y (`383`), 20Y (`323`), and 30Y (`203`) windows** at `0%`, `3%`, and `5%` cash yields shows how every approach performs without cherry-picking (with shifted case studies, warchest drawdown tests, `-5%` sensitivity checks, chronological timelines, and reproducibility scripts organized in the **Bonus Analyses Appendix** below).

---

## 1. Reconstructing Unadjusted Prices & Meet the 6 Strategies

Every single person receives the exact same **`$1,000` paycheck on the first trading day of every month** (`$120k` over 10 years), tested at `0%` idle cash, `3% p.a.` HYSA/T-bill yield, and a `5% p.a.` cash sensitivity check, with dividends held in cash until each strategy next buys. Across this stretch since 1980, unadjusted `VFINX` saw `54` drops of `5%+` and `20` drops of `10%+` from a prior peak.

The first person is the **True Time Traveller**. They know every future daily price inside that holding window in advance. Imagine prices over six months went `$100 -> $80 -> $110 -> $125 -> $130 -> $120`: in Month 1 (`$100`) they hold `$1,000` because `$80` comes next; in Month 2 (`$80`) they buy `$2k`; in Month 3 (`$110`) every future price is higher so they deploy `$1k` immediately; and in Months 4–5 they hoard `$2k` for Month 6 (`$120`).

![Strategy 1 Walkthrough: True Time Traveller](/assets/images/timing_vs_dca/05a1_method_time_traveller.png)

The second person is the **Professional Trader (`>=5%` Exact Bottoms)**. They cannot see every future price, but they have uncanny skill and hold all monthly cash and dividends until the exact bottom day of every `5%+` drop (`54` episodes since 1980). They skip shallow drops under `5%` (`$96` = `-4.0%`) and even skip `-6.7%` when a deeper bottom lies ahead, deploying everything strictly at the exact `$91` and `$84` bottoms.

![Strategy 2 Walkthrough: Professional Trader (>=5% Exact Bottoms)](/assets/images/timing_vs_dca/05a2_method_pro_trader.png)

The third person is the **Rule-Based `-10%` Buyer (No Foresight)**. Zero crystal ball: they save paychecks and dividends in cash and automatically deploy everything on the very first trading day `VFINX` drops `10%+` below its 52-week high (`$89` in Month 2 and `$88` in Month 5). While prices stay at least `10%` below high (Month 3 at `$82`), each new paycheck buys immediately on Day 1; once recovered above `-10%`, they resume holding cash.

![Strategy 3 Walkthrough: Rule-Based -10% Buyer](/assets/images/timing_vs_dca/05a3_method_rule10.png)

The fourth person uses a popular compromise: **80% DCA + 20% Warchest (`-10%` Dip)**. Every month they invest `$800` immediately on Day 1, park `$200` plus dividends in a warchest, and fire the entire reserve whenever `VFINX` sits `10%+` below its 52-week high (`$89` and `$88`). While prices stay `10%+` down across months (Month 3), both the `$800` slice and the `$200` slice fire on arrival.

![Strategy 4 Walkthrough: 80% DCA + 20% Warchest](/assets/images/timing_vs_dca/05a4_method_warchest.png)

The fifth person **Only Buys at the Peak**. Like the unluckiest investor alive, they hoard monthly paychecks and dividends in cash and deploy everything strictly on the exact peak day right before each `10%+` drop (`$100` before a `-15%` crash and `$112` before a `-13%` drop).

![Strategy 5 Walkthrough: Only Buys at the Peak](/assets/images/timing_vs_dca/05a5_method_peak_buyer.png)

The sixth person is **Just DCA (Benchmark)**. They ignore peaks, dips, and charts completely. Any mid-month dividends (`+$18` in Month 2, `+$28` in Month 5) simply wait in cash until the 1st trading day of the next month, when Just DCA sweeps `$1,000 + accumulated dividend cash` (`$1,018` in Month 3, `$1,028` in Month 6) into stocks in one monthly buy.

![Strategy 6 Walkthrough: Just DCA (1st Trading Day Monthly Sweep)](/assets/images/timing_vs_dca/05a6_method_just_dca.png)

![Meet the 6 Strategies: How Each One Actually Buys VFINX (Nov 2016-Nov 2026)](/assets/images/timing_vs_dca/05b_meet_the_5_investors.png)

In the recent November 2016–November 2026 decade (`0%` cash), look at panel 3 (**Rule-Based `-10%` Buyer**): without foresight, they missed the entire 2017 bull run, bought too early on the way down in 2022, finished at **`$255,063`** (trailing Just DCA's **`$265,328`**), and still ended the decade holding **`$21,335`** of stranded cash waiting for the next dip. Even the **80/20 Warchest** (panel 4) fired `36` times yet still finished behind (`$262,868` vs. `$265,328`).

```python
# scripts/common_vfinx.py
import os
import numpy as np
import pandas as pd

def get_episodes(px, dates, thresh):
    """Find peak and exact trough indices for all >=thresh peak-to-trough drops."""
    peaks, troughs, eps = set(), set(), []
    n = len(px)
    i = 0
    while i < n:
        pk_idx = i
        j = i + 1
        in_dd = False
        tr_idx = i
        min_dd = 0.0
        while j < n:
            if px[j] >= px[pk_idx]:
                if in_dd:
                    peaks.add(pk_idx)
                    troughs.add(tr_idx)
                    eps.append((dates[pk_idx], dates[tr_idx], min_dd * 100.0))
                    break
                pk_idx = j
            else:
                dd = px[j] / px[pk_idx] - 1.0
                if dd <= min_dd:
                    min_dd = dd
                    tr_idx = j
                if dd <= -thresh:
                    in_dd = True
            j += 1
        if j == n and in_dd:
            peaks.add(pk_idx)
            troughs.add(tr_idx)
            eps.append((dates[pk_idx], dates[tr_idx], min_dd * 100.0))
        i = j if j > i else i + 1
    return peaks, troughs, eps


def load_vfinx_data(start_date='1980-01-01', end_cm_date='2026-11-30'):
    """Load VFINX prices + dividends, reconstruct exact unadjusted NAV, and extract episodes."""
    sp = pd.read_csv(os.path.join(BASE_DIR, 'stock prices.csv'))
    dv = pd.read_csv(os.path.join(BASE_DIR, 'VFINX dividend.csv'))
    v = sp[sp['Ticker'] == 'VFINX'].dropna(subset=['Close']).sort_values('Date').reset_index(drop=True)
    dv['d'] = dv['Date'].str.slice(0, 10)
    div_map = dv.groupby('d')['Dividends'].sum().to_dict()

    adj = v['Close'].values
    dates_str = v['Date'].values
    unadj = adj.copy()
    cum_f = 1.0
    for t in range(len(adj) - 1, 0, -1):
        unadj[t] = adj[t] / cum_f
        if dates_str[t] in div_map:
            div_amt = div_map[dates_str[t]]
            p_prev = (adj[t - 1] / cum_f) + div_amt
            cum_f *= (p_prev - div_amt) / p_prev
    unadj[0] = adj[0] / cum_f

    v['Unadj'] = unadj
    v['Div'] = [div_map.get(d, 0.0) for d in dates_str]
    v['Date_dt'] = pd.to_datetime(v['Date'])
    v['h52w_u'] = v['Unadj'].rolling(252, min_periods=1).max()
    v['dd_52w_u'] = v['Unadj'] / v['h52w_u'] - 1.0
    v['ym'] = v['Date_dt'].dt.to_period('M')

    v_cm = v[(v['Date_dt'] >= start_date) & (v['Date_dt'] <= end_cm_date)].copy().reset_index(drop=True)
    m_indices = np.sort(v_cm.groupby('ym').head(1).index.values)

    unadj_c = v_cm['Unadj'].values
    dates = v_cm['Date_dt'].values
    pk10, tr10, eps10 = get_episodes(unadj_c, dates, 0.10)
    pk5, tr5, eps5 = get_episodes(unadj_c, dates, 0.05)

    return {
        'v_full': v, 'v_cm': v_cm, 'm_indices': m_indices,
        'unadj_c': unadj_c, 'adj_c': v_cm['Close'].values,
        'divs': v_cm['Div'].values, 'dd_u': v_cm['dd_52w_u'].values,
        'dates': dates, 'pk10': pk10, 'tr10': tr10, 'eps10': eps10,
        'pk5': pk5, 'tr5': tr5, 'eps5': eps5,
    }
```

---

## 2. How Often Does "Just DCA" Win?

![How Often Just DCA Outperforms Each Timing Strategy (Jan 1980-Nov 2026)](/assets/images/timing_vs_dca/06_dca_vs_timing_winrates.png)

Can you beat a **True Time Traveller**? **0.0%** across every horizon (turns out knowing the future is a slight edge). Give a **Professional Trader** crystal-ball foresight on exact `5%+` bottom days, and at `0%` cash Just DCA still beats them **`55.1%` of 10Y windows and `70.9%` of 30Y windows** (even at `3%` cash, where HYSA interest helped them win `65.0%` at 10Y and `100.0%` at 30Y, the dollar gap is tiny).

Take away that crystal ball so the dip buyer follows a real rule (**Rule-Based `-10%` Buyer**), and their win rate collapses completely: **Just DCA beat them 100.0% of the time** across every 10, 15, 20, and 30-year window at both `0%` and `3%` cash (`97.7%` at 10Y, `99.7%` at 15Y, and `100.0%` at 20–30Y even at `5%` cash!). Both the **80/20 Warchest** and **Peak Buyer** also lost **100.0% of the time** across 10–30 years (`98.6%` at 10Y and `100.0%` at 20–30Y for 80/20 at `5%` cash). Checking all four completely non-overlapping decades from Nov 1986 to Nov 2026 (`3%` cash) confirms **Just DCA won 4 out of 4 independent decades** against the Rule-Based `-10%` Buyer, 80/20 Warchest, and Peak Buyer.

```python
# scripts/common_vfinx.py
def run_window(data, s, yrs, cash_rate):
    """Simulate all 6 strategies over a single rolling window starting at monthly index s."""
    m_indices = data['m_indices']
    unadj_c = data['unadj_c']
    divs = data['divs']
    dd_u = data['dd_u']
    dates = data['dates']
    tr5, pk10 = data['tr5'], data['pk10']

    K = yrs * 12
    i0, i1 = m_indices[s], m_indices[s + K]
    cset = set(m_indices[s : s + K])
    daily_cf = (1.0 + cash_rate) ** (1.0 / 252.0)
    contrib = 1000.0

    # Just DCA: accumulate dividends in cash and deploy all available cash on 1st trading day of month
    sh_d, cash_d = 0.0, 0.0
    for d in range(i0, i1):
        cash_d *= daily_cf
        if divs[d] > 0 and sh_d > 0:
            cash_d += sh_d * divs[d]
        if d in cset:
            sh_d += (contrib + cash_d) / unadj_c[d]
            cash_d = 0.0
    dca_val = sh_d * unadj_c[i1] + cash_d * daily_cf

    # True Time Traveller: future minimum remaining close inside [i0, i1]
    win_u = unadj_c[i0 : i1 + 1]
    suf_min = np.minimum.accumulate(win_u[::-1])[::-1]
    sh_tt, cash_tt = 0.0, 0.0
    for off, d in enumerate(range(i0, i1)):
        cash_tt *= daily_cf
        if divs[d] > 0 and sh_tt > 0:
            cash_tt += sh_tt * divs[d]
        if d in cset:
            cash_tt += contrib
        if unadj_c[d] <= suf_min[off] and cash_tt > 0:
            sh_tt += cash_tt / unadj_c[d]
            cash_tt = 0.0
    tt_val = sh_tt * unadj_c[i1] + cash_tt * daily_cf

    def run_strat(trig_fn, dca_frac=0.0):
        sh, cash = 0.0, 0.0
        for d in range(i0, i1):
            cash *= daily_cf
            if divs[d] > 0 and sh > 0:
                cash += sh * divs[d]
            if d in cset:
                if dca_frac > 0:
                    sh += (contrib * dca_frac) / unadj_c[d]
                cash += contrib * (1.0 - dca_frac)
            if trig_fn(d) and cash > 0:
                sh += cash / unadj_c[d]
                cash = 0.0
        return sh * unadj_c[i1] + cash * daily_cf, cash

    p5_v, _ = run_strat(lambda d: d in tr5, 0.0)
    r10_v, r10_c = run_strat(lambda d: dd_u[d] <= -0.10, 0.0)
    w80_v, w80_c = run_strat(lambda d: dd_u[d] <= -0.10, 0.80)
    pk_v, pk_c = run_strat(lambda d: d in pk10, 0.0)

    return {
        'start_date': pd.Timestamp(dates[i0]),
        'end_date': pd.Timestamp(dates[i1]),
        'DCA': dca_val, 'TT': tt_val, 'Pro5': p5_v,
        'Rule10': r10_v, 'WC80': w80_v, 'Peak': pk_v,
        'r10_endc': r10_c, 'w80_endc': w80_c, 'pk_endc': pk_c,
    }
```

---

## 3. By How Much? Ending Wealth & Annualized IRR Gaps

![Median Total Wealth Difference: How Much Does Just DCA Beat Each Person](/assets/images/timing_vs_dca/09_avg_outperformance_by_horizon.png)

![Median Annualized Return Difference (IRR) by Horizon](/assets/images/timing_vs_dca/09b_avg_annualized_outperformance.png)

| Strategy (`10Y` Rolling, `N = 443`, `$120k` Put In) | `0%` Cash Median Val | Median Wealth Edge (`DCA` vs. Them) | `0%` Cash IRR Edge | `3%` Cash IRR Edge |
| :--- | :---: | :---: | :---: | :---: |
| **Just DCA (Benchmark)** | `$223,319` | `0.0%` | `0.00% p.a.` (`11.94%` IRR) | `0.00% p.a.` (`11.94%` IRR) |
| **True Time Traveller (Daily Lows)** | `$257,957` | `-10.5%` | `-2.06% p.a.` (`14.64%` IRR) | `-2.58% p.a.` (`15.00%` IRR) |
| **Professional Trader (`>=5%` Bottoms)** | `$217,484` | `+0.6%` | `+0.12% p.a.` (`11.44%` IRR) | `-0.31% p.a.` (`11.78%` IRR) |
| **Rule-Based `-10%` Buyer (No Foresight)** | `$204,690` | `+7.4%` | `+1.39% p.a.` (`10.30%` IRR) | `+0.82% p.a.` (`10.86%` IRR) |
| **80/20 Warchest (`-10%` Dip)** | `$218,241` | `+1.9%` | `+0.37% p.a.` (`11.51%` IRR) | `+0.22% p.a.` (`11.66%` IRR) |
| **Only Buys at the Peak (`>=10%` Tops)** | `$153,104` | `+35.7%` | `+5.89% p.a.` (`4.76%` IRR) | `+4.68% p.a.` (`6.18%` IRR) |

Over **30 years (`0%` cash)**, **Just DCA** earned **`9.27% p.a.`** vs. **`10.46% p.a.`** for a literal **Time Traveller**, a median gap of `1.19%` per year (`1.69% p.a.` at `3%` cash). Meanwhile, the crystal-ball **Professional Trader** earned within `0.04%–0.17%` per year of Just DCA over three decades (congratulations on timing 54 dips for an extra 0.1% a year). Without foresight, the **Rule-Based `-10%` Buyer** trailed Just DCA by **`0.96%–1.19%` per year** (`20.0%–25.4%` ending wealth over 30Y), and the **80/20 Warchest** trailed by **`0.39%–0.49%` per year** (`7.7%–9.7%` ending wealth over 30Y).

![15-Year Rolling Ending Wealth and Full Outperformance Range](/assets/images/timing_vs_dca/07_dca_vs_timing_wealth_gap.png)

Zooming in on all **383 rolling 15-year windows (`$180,000` contributed)** shows both the median ending portfolio (`0%` solid top bar and `3%` hatched bottom bar on the left) and the full percentage outperformance range of Just DCA vs. each strategy (`0%` top bar and `3%` bottom bar on the right). Even with `3%` cash interest helping timers, both the **80/20 Warchest** (`3%` min `+0.3%`) and the **Rule-Based `-10%` Buyer** (`3%` min `+1.5%`) sit completely to the right of the `0%` tie line across every single 15-year window since 1980.

What about the **Professional Trader** edging ahead at `3%` cash yield (`$413k` vs. `$411k`, winning `64.2%` of 15-year windows while losing `58.7%` at `0%` cash)? Pulling off that result in real life requires nailing the exact daily bottom of every single `5%+` drop in a row cleanly: a median of **`13` consecutive exact crash bottoms** inside a 15-year window (`6` to `27` in a row) and **`30` consecutive exact bottoms** over 30 years (up to `36` in a row) without ever buying a day early or hesitating late. Even if you somehow guessed right `13` to `30` times in a row AND earned `3%` on waiting cash, the median payoff over 15 years is just **`$2k`** (`+1.9%`, or `0.22% p.a.`) and just **`0.17% p.a.`** over 30 years.

![Proof That Investing Generally Wins: Even Only Buys at the Peak Beat Cash](/assets/images/timing_vs_dca/15_peak_buyer_vs_cash_forever.png)

In fact, zooming out against doing nothing shows why simply getting invested beats waiting permanently on the sidelines. Saving `$1,000/month` into a `3%` savings account forever left a median of **`$139.8k`** after 10 years, **`$327.7k`** after 20 years, and **`$580.1k`** after 30 years. Even our cursed **Only Buys at the Peak** investor (`3%` cash while waiting) turned that into **`$164.8k`** after 10 years, **`$491.3k`** after 20 years, and **`$1.14M`** after 30 years (`1.96x` the savings account) despite buying strictly on exact market tops before `10%+` crashes.

```python
# scripts/common_vfinx.py & scripts/generate_story_charts.py
def solve_irr(end_val, K, monthly_contrib=1000.0):
    """Solve annualized money-weighted IRR (%) for K monthly deposits ending at end_val."""
    target = end_val / monthly_contrib
    lo, hi = -0.15, 0.15
    exps = np.arange(K, 0, -1, dtype=float)
    for _ in range(45):
        mid = 0.5 * (lo + hi)
        if np.sum((1.0 + mid) ** exps) < target:
            lo = mid
        else:
            hi = mid
    return ((1.0 + 0.5 * (lo + hi)) ** 12 - 1.0) * 100.0


def cash_forever_val(yrs, rate=0.03):
    K = yrs * 12
    return sum(1000.0 * (1.0 + rate) ** ((K - m) / 12.0) for m in range(K))
```

---

## 4. Two Common Beginner Fears: Peak Starts & Lost Decades

![Fear 1: Starting Investing Right on the Worst Possible Peak Day](/assets/images/timing_vs_dca/12a_peak_start_crash_overlay.png)

What if you start `$1,000/month` DCA on the **exact peak day** before a major crash? Notice how the grey dotted market price stays underwater for **`58` months** after the `October 9, 2007` GFC peak and **`23` months** after the `January 3, 2022` peak, whereas the dark navy Just DCA line climbs back into profit in less than half the time (**`23` months** after Oct 2007 and **`7` months** after Jan 2022). The exact same speedup held after the `Sep 2000` Dot-Com peak (`37` vs. `74` months) and `Feb 2020` COVID peak (`2` vs. `6` months), because new paychecks keep buying cheaper shares on the way down.

![Fear 2: What If We Hit Another Lost Decade (Sep 2000 to Sep 2010)](/assets/images/timing_vs_dca/12b_lost_decade_2000_2010.png)

And what if the market goes nowhere for ten straight years like **September 2000–September 2010**? `VFINX`'s unadjusted price fell **`29.0%`** across two back-to-back crashes, leaving a Day-1 `$120k` lump sum **down `-15.2%` (`$101.7k`)** even with dividends reinvested. Yet steady `$1,000/month` DCA accumulated cheap shares through `2001–2003` and `2008–2009` to finish positive at **`$125,864` (`+4.9%`)**, beating both the 80/20 Warchest (`$124,816` at `3%` cash) and Rule-Based `-10%` Buyer (`$121,278` at `3%` cash).

```python
# scripts/generate_main_charts.py (Peak-Start Recovery & Lost Decade)
v = data['v_full']
v_dt, u_all, adj_all, div_all = v['Date_dt'].values, v['Unadj'].values, v['Close'].values, v['Div'].values
m_all = set(v.groupby('ym').head(1).index.values)
peak_cases = [('Dot-Com\nSep 2000', '2000-09-01'), ('GFC Peak\nOct 2007', '2007-10-09'),
              ('COVID\nFeb 2020', '2020-02-19'), ('Rate-Hike\nJan 2022', '2022-01-03')]
ls_recs, dca_crash_recs = [], []
for _, pstr in peak_cases:
    s_idx = int(np.searchsorted(v_dt, np.datetime64(pstr)))
    ls_rec = next(((v['Date_dt'].iloc[d] - v['Date_dt'].iloc[s_idx]).days / 30.4375)
                  for d in range(s_idx + 1, len(v)) if adj_all[d] > adj_all[s_idx])
    start_ym = v['ym'].iloc[s_idx]
    sh, cd, contrib = 1000.0 / u_all[s_idx], 0.0, 1000.0
    dca_pcts, dca_mos = [0.0], [0.0]
    for d in range(s_idx + 1, len(v)):
        if div_all[d] > 0 and sh > 0:
            cd += sh * div_all[d]
        if d in m_all and v['ym'].iloc[d] > start_ym:
            sh += (1000.0 + cd) / u_all[d]
            cd = 0.0
            contrib += 1000.0
        dca_pcts.append(((sh * u_all[d] + cd) / contrib - 1.0) * 100.0)
        dca_mos.append((v['Date_dt'].iloc[d] - v['Date_dt'].iloc[s_idx]).days / 30.4375)
    dca_pcts, dca_mos = np.array(dca_pcts), np.array(dca_mos)
    t_idx = int(np.argmin(dca_pcts[dca_mos <= 36]))
    ls_recs.append(ls_rec)
    dca_crash_recs.append(next((dca_mos[k] for k in range(t_idx + 1, len(dca_pcts)) if dca_pcts[k] >= 0), dca_mos[-1]))

# Sep 2000 to Sep 2010 Lost Decade
i0_ld, i1_ld = int(np.searchsorted(v_dt, np.datetime64('2000-09-01'))), int(np.searchsorted(v_dt, np.datetime64('2010-09-01')))
cs_ld = set(idx for idx in m_all if i0_ld <= idx < i1_ld)
sh_d, cd, contrib_ld = 0.0, 0.0, 0.0
for d in range(i0_ld, i1_ld + 1):
    if d > i0_ld and div_all[d] > 0 and sh_d > 0:
        cd += sh_d * div_all[d]
    if d < i1_ld and d in cs_ld:
        sh_d += (1000.0 + cd) / u_all[d]
        cd = 0.0
        contrib_ld += 1000.0
```

## The Takeaway

Unless you own a working DeLorean, trying to outsmart monthly DCA by hoarding dry powder is mostly theatre. Even after accounting for actual unadjusted share prices, `188` historical dividend payouts swept monthly, and `3%–5%` cash interest rates across nearly `47` years, a literal **Time Traveller** only beats mindless `$1,000/month` DCA by **`1.19%–1.69%` per year** over 30 years. Even a **Professional Trader** who magically nails exact `5%+` dip bottoms must guess **`13` to `30` consecutive crash bottoms in a row** just to finish within `0.04%–0.17%` per year of Just DCA. Without a crystal ball, both the **Rule-Based `-10%` Buyer** and **80/20 Warchest** lost **100.0% of the time** over 10–30 years. Starting right before crashes breaks even roughly twice as fast with DCA, and even cursed peak-only timing nearly doubled a `3%` savings account over 30 years. Automate the monthly buy, sweep dividends into your next monthly contribution, keep your emergency cash separate, and go touch grass (with the deeper historical case studies, warchest drawdown tests, `-5%` sensitivity checks, and open-source scripts organized in the **Bonus Analyses Appendix** right below).

---

## Bonus Analyses, Case Studies, Warchest Tests & Methodology Appendix

Everything below compiles the deeper historical case studies and warchest drawdown checks shifted out of the main post for brevity, followed by bonus sensitivity checks (`-5%` triggers, drought lengths, chronological rolling timelines), daily simulation notes, and the full open-source code bundle.

### Bonus 1: Real Historical Case Studies (Why Timing Rules Break Down Without a Crystal Ball)

Looking at three real historical windows individually shows both the portfolio growth and the exact buys and idle cash piling up behind the scenes.

![Case Study 1: Rare 5-Year Peak-Buyer Win (Mar 1998 to Mar 2003)](/assets/images/timing_vs_dca/11a_case_study_1998_2003_peak_win.png)

In **Case Study 1 (March 1998–March 2003, `3%` cash, `$60k` put in)**, we see one of the rare `5.2%` of 5-year windows where **Only Buys at the Peak** beat Just DCA (`$52,680` vs. `$44,121`). Looking at the bottom panels makes the fluke obvious: the Peak Buyer made just `3` trades (`$5k`, `$12k`, and `$8k` at the 1998, 1999, and 2000 tops), and because no new peak arrived after 2000 before the window closed, they accidentally sat in `$37,397` of cash earning a risk-free `3%` while Just DCA kept buying down into 2002.

![Case Study 2: Bull Market Starves Crash Waiters (Nov 1990 to Nov 2000)](/assets/images/timing_vs_dca/11b_case_study_1990_2000_bull_starves.png)

In **Case Study 2 (November 1990–November 2000, `0%` cash, `$120k` put in)**, `VFINX` went nearly seven years (`Jan 1991–Oct 1997`) without a `-10%` correction from its 52-week high. That starved the **Rule-Based `-10%` Buyer** into hoarding an `$82k` pile of idle cash until October 1997 (averaging `$29,348` idle across the decade) before finishing way behind at **`$194,902`** vs. **`$323,410`** for Just DCA (and `$309,517` for the Professional Trader).

![Case Study 3: Best Crash Decade Ever (Apr 1999 to Apr 2009)](/assets/images/timing_vs_dca/11c_case_study_1999_2009_crash_decade.png)

In **Case Study 3 (April 1999–April 2009, `0%` cash, `$120k` put in)**, we look at the single most favorable crash decade in the entire dataset. Here, the crystal-ball **Professional Trader** made just `7` perfectly timed buys (including `$32k` at the Oct 2002 trough and `$23k` at the Mar 2009 trough) to beat Just DCA (`$104,913` vs. `$90,178`). Yet look at the bottom right panel for the realistic **Rule-Based `-10%` Buyer**: without knowing where the real bottom is, they made `66` buys, dumped `$61k` immediately on the first `-10%` drop in early 2008, rode the rest of the `-56.6%` crash down, and **still lost to Just DCA (`$84,410` vs. `$90,178`)**.

```python
# scripts/generate_case_studies.py
def trace_case(data, ym_str, yrs, cr, kinds):
    m_indices, unadj_c, divs, dd_u, dates = data['m_indices'], data['unadj_c'], data['divs'], data['dd_u'], data['dates']
    tr5, pk10 = data['tr5'], data['pk10']
    y, m = map(int, ym_str.split('-'))
    s = [idx for idx, mi in enumerate(m_indices) if pd.Timestamp(dates[mi]).year == y and pd.Timestamp(dates[mi]).month == m][0]
    K = yrs * 12
    i0, i1 = m_indices[s], m_indices[s + K]
    cs = set(m_indices[s : s + K])
    cf = (1 + cr) ** (1 / 252)
    out = {}
    for kind in kinds:
        sh, cash = 0.0, 0.0
        vals, cash_hist, buys = [], [], []
        for d in range(i0, i1 + 1):
            if d > i0:
                cash *= cf
                if divs[d] > 0 and sh > 0:
                    cash += sh * divs[d]
            if d < i1 and d in cs:
                if kind == 'DCA':
                    buys.append((dates[d], 1000.0 + cash, unadj_c[d])); sh += (1000.0 + cash) / unadj_c[d]; cash = 0.0
                else:
                    cash += 1000.0
            if d < i1:
                if kind == 'Peak' and d in pk10 and cash > 0:
                    buys.append((dates[d], cash, unadj_c[d])); sh += cash / unadj_c[d]; cash = 0.0
                elif kind == 'Pro5' and d in tr5 and cash > 0:
                    buys.append((dates[d], cash, unadj_c[d])); sh += cash / unadj_c[d]; cash = 0.0
                elif kind == 'Rule10' and dd_u[d] <= -0.10 and cash > 0:
                    buys.append((dates[d], cash, unadj_c[d])); sh += cash / unadj_c[d]; cash = 0.0
            vals.append((sh * unadj_c[d] + cash) / 1000.0)
            cash_hist.append(cash / 1000.0)
        out[kind] = {
            'vals': np.array(vals), 'cash': np.array(cash_hist), 'buys': buys,
            'end': vals[-1] * 1000.0, 'avg_cash': float(np.mean(cash_hist) * 1000.0), 'end_cash': float(cash),
        }
    return dates[i0 : i1 + 1], unadj_c[i0 : i1 + 1], K, out
```

### Bonus 2: Does an `80/20` Warchest Cushion Crashes? (Plus 16-Combo Grid Test)

A common belief is that even if holding a `20%` cash warchest lags slightly in returns, keeping cash on the side must soften the blow when markets crash. Watching an **80/20 Warchest (`3%` cash)** walk through the complete **2020–2023 double-crash cycle** (`$48k` put in across COVID and the 2022 bear market) shows why that fails in practice:

![Why an 80/20 Warchest Fails to Cushion Real Crashes (2020-2023)](/assets/images/timing_vs_dca/10a_warchest_2020_2023_walkthrough.png)

In **Step 1** (top panel), the green shaded area is your warchest cash waiting on the sidelines. The instant `VFINX` drops `10%` in late February 2020, your warchest empties straight into stocks, leaving `$0` cash shield when the market drops to `-34%` in March. In **Step 2** (bottom panel), because your cash went into stocks near the start of the slide, both Just DCA and 80/20 Warchest suffered the **exact same `-28.4%` maximum drawdown** (`-28.44%` vs. `-28.44%`), while Just DCA finished ahead (`$60,668` vs. `$60,484`).

![Across All Rolling Windows Since 1980: Max Portfolio Drawdowns](/assets/images/timing_vs_dca/10b_warchest_rolling_drawdowns.png)

The exact same non-protection held across all rolling windows since 1980 (`-19.2%` vs. `-19.2%` at 5Y, `-32.4%` vs. `-32.1%` at 10Y, `-45.9%` vs. `-45.6%` at 20Y). Even in the worst `10%` of crash windows, 80/20 saved under `1%` (`-44.0%` vs. `-43.8%` at 10Y; `-52.9%` vs. `-52.2%` at 20Y), clearing a 1 percentage point cushion in just `6.3%` of 10Y windows and `5.0%` of 20Y windows. Keeping a separate high-yield emergency fund outside your investment account gives you safety without dragging long-term returns (`-0.39%` p.a. over 30Y).

![Does ANY Warchest Split or Crash Trigger Beat 100% DCA](/assets/images/timing_vs_dca/14_warchest_grid_heatmap.png)

Testing a **16-combination grid** (`90/10`, `80/20`, `70/30`, `50/50` splits across `-5%`, `-10%`, `-15%`, `-20%` triggers) shows **not a single cell beat 100% Just DCA at the median** (`0%` or `3%` cash). Bigger cash slices or deeper triggers only widened the lag (up to `+10.73%` at `0%` cash and `+6.80%` at `3%` cash for `50/50` waiting on `-20%`). Plus, our backtest assumes you robotically fire cash at terrifying troughs like Aug 1982 (`-31.9%`), Oct 1987 (`-33.5%`), Oct 2002 (`-49.1%`), Mar 2009 (`-56.6%`), and Mar 2020 (`-34.1%`), whereas real humans usually freeze and keep waiting for `-30%` or `-40%` that never comes.

```python
# scripts/generate_main_charts.py (16-cell warchest grid)
m_indices, unadj_c, divs, dd_u = data['m_indices'], data['unadj_c'], data['divs'], data['dd_u']
K = 120
fracs = [0.90, 0.80, 0.70, 0.50]
trigs = [-0.05, -0.10, -0.15, -0.20]
dca_10 = results[0.0][10]['DCA'].values

for cr in (0.0, 0.03):
    cf = (1 + cr) ** (1 / 252)
    grid_edge = np.zeros((len(fracs), len(trigs)))
    grid_win = np.zeros((len(fracs), len(trigs)))
    for ri, fr in enumerate(fracs):
        for ci, tr in enumerate(trigs):
            vals_g = []
            for s in range(len(m_indices) - K):
                i0, i1 = m_indices[s], m_indices[s + K]
                cs = set(m_indices[s : s + K])
                sh, cash = 0.0, 0.0
                for d in range(i0, i1):
                    cash *= cf
                    if divs[d] > 0 and sh > 0:
                        cash += sh * divs[d]
                    if d in cs:
                        sh += (1000.0 * fr) / unadj_c[d]
                        cash += 1000.0 * (1.0 - fr)
                    if dd_u[d] <= tr and cash > 0:
                        sh += cash / unadj_c[d]
                        cash = 0.0
                vals_g.append(sh * unadj_c[i1] + cash * cf)
            vals_g = np.array(vals_g)
            grid_win[ri, ci] = (dca_10 > vals_g).mean() * 100
            grid_edge[ri, ci] = np.median(dca_10 / vals_g - 1.0) * 100
```

### Bonus 3: Time Near All-Time Highs & Multi-Year `-10%` Dip Droughts

Why does waiting for `-10%` hurt so badly even when idle cash earns `3%` to `5%` p.a.? Looking at where `VFINX` actually spent its `11,824` trading days from `1980-01-02` to `2026-11-30` makes the opportunity cost obvious:

![Bonus Insight #1: Why Cash Drag Hurts So Much (1980-2026)](/assets/images/timing_vs_dca/13_bonus_highs_and_droughts.png)

Across all `11,824` trading days since January 1980, `VFINX` spent **`64.7%`** of days within `5%` of a 52-week unadjusted high and **`14.1%`** between `-5%` and `-10%`. Combined, **`78.8%` of all trading days sat above a `-10%` buy trigger**, leaving only **`21.2%`** at `-10%` or deeper (and just **`8.0%`** deeper than `-20%`). Even more painful for crash waiters is how unevenly corrections arrive, with consecutive droughts without a single `-10%` dip stretching nearly seven years:

| Drought Rank | Start Date | End Date | Consecutive Years Without a `-10%` Dip |
| :---: | :--- | :--- | :---: |
| 1 | `1991-01-25` | `1997-10-24` | **6.75 years** |
| 2 | `2003-05-30` | `2008-01-07` | **4.61 years** |
| 3 | `2011-12-20` | `2015-08-21` | **3.67 years** |
| 4 | `2016-02-17` | `2018-02-07` | **1.97 years** |
| 5 | `2020-06-30` | `2022-02-18` | **1.64 years** |
| 6 | `2025-04-29` | `2026-11-19` | **1.56 years** |

```python
# scripts/generate_bonus_charts.py
v = data['v_full']
dd52 = v['dd_52w_u'].values
pct_near = (dd52 > -0.05).mean() * 100
pct_5_10 = ((dd52 <= -0.05) & (dd52 > -0.10)).mean() * 100
pct_10_20 = ((dd52 <= -0.10) & (dd52 > -0.20)).mean() * 100
pct_20p = (dd52 <= -0.20).mean() * 100

in_10 = dd52 <= -0.10
droughts, cur_start = [], None
for idx, flag in enumerate(in_10):
    if not flag:
        if cur_start is None:
            cur_start = idx
    elif cur_start is not None:
        droughts.append((v['Date_dt'].iloc[cur_start], v['Date_dt'].iloc[idx - 1],
                         (v['Date_dt'].iloc[idx - 1] - v['Date_dt'].iloc[cur_start]).days / 365.25))
        cur_start = None
if cur_start is not None:
    droughts.append((v['Date_dt'].iloc[cur_start], v['Date_dt'].iloc[-1],
                     (v['Date_dt'].iloc[-1] - v['Date_dt'].iloc[cur_start]).days / 365.25))
droughts.sort(key=lambda x: x[2], reverse=True)
top6 = droughts[:6]
```

### Bonus 4: Chronological 10-Year Rolling Timeline (`1990–2026` End Dates)

Single start-date backtests can make timing look far stronger or weaker depending on which crash landed near the finish line. Plotting all `443` rolling 10-year windows chronologically by window end date (`1990–2026`, `0%` cash yield) shows every historical decade side by side:

![Chronological 10-Year Rolling Performance (Jan 1980-Nov 2026)](/assets/images/timing_vs_dca/08_timing_over_time_10y.png)

Looking at the bottom panel (`Just DCA Wealth Edge (%)`), only the **True Time Traveller** (purple) stayed below `0%` across all `443` rolling decades. The **Professional Trader (`>=5%` Bottoms, pink)** briefly dipped below `0%` during heavy crash clusters ending around `2003–2011` and `2016–2017`, yet still finished behind Just DCA in `55.1%` of all 10-year windows at `0%` cash yield. Meanwhile, both the realistic **Rule-Based `-10%` Buyer** (blue) and **80/20 Warchest** (teal) never crossed below `0%` once across all `443` rolling decades, peaking around `2001` (`+69%` DCA wealth edge) after the nearly seven-year 1990s bull run starved crash waiters of entry points.

```python
# scripts/generate_main_charts.py (Chronological 10Y comparison)
rdf10_0 = results[0.0][10]
end_d = rdf10_0['end_date']
edge_by_strat = {
    k: (rdf10_0['DCA'] / rdf10_0[k] - 1.0) * 100.0
    for k in ['TT', 'Pro5', 'Rule10', 'WC80', 'Peak']
}
```

### Bonus 5: Sensitivity Check (Swapping `-10%` Triggers for `-5%` and Below)

A fair follow-up question is whether `-10%` is simply too picky, since `VFINX` only sits `10%+` below its 52-week high on `21.2%` of trading days. Relaxing the trigger to **`-5%` and below (`dd_u <= -0.05`)** catches `35.3%` of all trading days and cuts the longest waiting drought from `6.75` years down to just `1.60` years. Does swapping in **`Rule-Based -5%`** or **`80/20 Warchest (-5%)`** finally beat Just DCA?

![Sensitivity Check: Swapping -10% Triggers for -5% and Below](/assets/images/timing_vs_dca/16_minus5_vs_minus10_comparison.png)

Testing `-5%` across all rolling windows from January `1980` to November `2026` shrinks the annualized return drag to `0.00%–0.08%/yr`, because both strategies spend much more time invested instead of hoarding idle cash. Yet at **`0%` cash yield**, Just DCA still beat `Rule-Based -5%` in **`69.8%` (`5Y`)**, **`73.1%` (`10Y`)**, **`82.0%` (`15Y`)**, **`96.3%` (`20Y`)**, and **`100.0%` (`30Y`)** of windows (`66.0%`, `71.3%`, `78.3%`, `92.0%`, and `100.0%` against `80/20 (-5%)`). At **`3%` p.a. cash yield**, `Rule-Based -5%` still loses **`69.1%`** of 10-year windows and **`95.1%`** of 30-year windows to Just DCA, while `80/20 (-5%)` becomes a virtual coin flip (**`67.7%`** DCA wins at 10Y, **`52.2%`** at 30Y):

| Strategy (`3%` Cash Yield, `1980–2026`) | `10Y` DCA Win % | `30Y` DCA Win % | `10Y` Med IRR Gap | `30Y` Med IRR Gap | `10Y` Med Max DD |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Rule-Based `-10%` Buyer** | `100.0%` | `100.0%` | `+0.82%/yr` | `+0.96%/yr` | `-31.27%` |
| **Rule-Based `-5%` Buyer** | `69.1%` | `95.1%` | `+0.08%/yr` | `+0.02%/yr` | `-32.16%` |
| **80/20 Warchest (`-10%` Dip)** | `100.0%` | `100.0%` | `+0.22%/yr` | `+0.39%/yr` | `-32.08%` |
| **80/20 Warchest (`-5%` Dip)** | `67.7%` | `52.2%` | `+0.03%/yr` | `0.00%/yr` | `-32.31%` |
| **Just DCA (Benchmark)** | `Tie` | `Tie` | `0.00%/yr` | `0.00%/yr` | `-32.36%` |

Only in a sustained **`5%` p.a. cash yield** environment do `-5%` strategies edge ahead (`Rule-Based -5%` loses only `31.0%–47.6%`, `-0.04%` to `0.00%/yr` IRR gap; `80/20 -5%` loses `2.5%–49.7%`, `-0.02%` to `0.00%/yr`), while dropping the warchest trigger to `-5%` removes virtually all remaining crash protection (`-32.31%` vs. `-32.36%` `10Y` median max drawdown) because routine `5%` pullbacks empty your reserve before deeper bear markets unfold. Across the four completely non-overlapping decades from Nov 1986 to Nov 2026 (`3%` cash yield), Just DCA beat `Rule-Based -5%` in 3 out of 4 decades and landed within `$794` of `80/20 (-5%)` across every single decade:

| Independent Decade (`$120k` Put In, `3%` Cash) | Just DCA | Rule-Based `-10%` | Rule-Based `-5%` | 80/20 (`-10%`) | 80/20 (`-5%`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `1986-11` to `1996-11` | **`$264,419`** | `$218,761` | `$261,895` | `$247,537` | `$263,625` |
| `1996-11` to `2006-11` | `$161,017` | `$153,201` | `$161,135` | `$158,812` | **`$161,180`** |
| `2006-11` to `2016-11` | `$202,335` | `$199,693` | **`$204,710`** | `$201,366` | `$203,130` |
| `2016-11` to `2026-11` | **`$265,341`** | `$259,086` | `$261,303` | `$263,893` | `$264,581` |

```python
# scripts/generate_minus5_comparison.py
def run_minus5_window(data, s, yrs, cash_rate):
    """Simulate Just DCA plus -10% and -5% variants for Rule-Based Buyer and 80/20 Warchest."""
    m_indices = data['m_indices']
    unadj_c, divs, dd_u, dates = data['unadj_c'], data['divs'], data['dd_u'], data['dates']
    K = yrs * 12
    i0, i1 = m_indices[s], m_indices[s + K]
    cset = set(m_indices[s : s + K])
    daily_cf = (1.0 + cash_rate) ** (1.0 / 252.0)
    contrib = 1000.0

    sh_d, cash_d = 0.0, 0.0
    vd = []
    for d in range(i0, i1):
        cash_d *= daily_cf
        if divs[d] > 0 and sh_d > 0:
            cash_d += sh_d * divs[d]
        if d in cset:
            sh_d += (contrib + cash_d) / unadj_c[d]
            cash_d = 0.0
        vd.append(sh_d * unadj_c[d] + cash_d)
    cash_d *= daily_cf
    vd.append(sh_d * unadj_c[i1] + cash_d)
    ad = np.array(vd)
    dca_val = float(ad[-1])
    dca_mdd = float((ad / np.maximum.accumulate(ad) - 1.0).min() * 100.0)

    def sim_rule(thresh, dca_frac):
        sh, cash = 0.0, 0.0
        vals = []
        for d in range(i0, i1):
            cash *= daily_cf
            if divs[d] > 0 and sh > 0:
                cash += sh * divs[d]
            if d in cset:
                if dca_frac > 0:
                    sh += (contrib * dca_frac) / unadj_c[d]
                cash += contrib * (1.0 - dca_frac)
            if dd_u[d] <= -thresh and cash > 0:
                sh += cash / unadj_c[d]
                cash = 0.0
            vals.append(sh * unadj_c[d] + cash)
        cash *= daily_cf
        end_v = float(sh * unadj_c[i1] + cash)
        vals.append(end_v)
        av = np.array(vals)
        mdd = float((av / np.maximum.accumulate(av) - 1.0).min() * 100.0)
        return end_v, float(cash), mdd

    r10_v, r10_c, r10_mdd = sim_rule(0.10, 0.0)
    r5_v, r5_c, r5_mdd = sim_rule(0.05, 0.0)
    w10_v, w10_c, w10_mdd = sim_rule(0.10, 0.80)
    w5_v, w5_c, w5_mdd = sim_rule(0.05, 0.80)
    return {
        'DCA': dca_val, 'DCA_mdd': dca_mdd,
        'Rule10': r10_v, 'Rule10_mdd': r10_mdd,
        'Rule5': r5_v, 'Rule5_mdd': r5_mdd,
        'WC10': w10_v, 'WC10_mdd': w10_mdd,
        'WC5': w5_v, 'WC5_mdd': w5_mdd,
    }
```

### Bonus 6: Methodology Notes & Daily Simulation Mechanics

Everything in this study is reproducible from two raw CSV datasets (`stock prices.csv` and `VFINX dividend.csv`) and seven modular scripts in `scripts/`. Six core implementation rules guarantee an apples-to-apples daily simulation across all strategies:

1. **Unadjusted Price Reconstruction:** Public historical price files (adjusted close) bake dividend reinvestment into past prices, which would distort dip percentages and make uninvested cash dividends impossible to track separately. `load_vfinx_data()` backwards-reconstructs daily unadjusted `VFINX` share prices from adjusted `Close` plus every exact ex-dividend payout in `VFINX dividend.csv` (`188/188` payouts matched from `1980-01-02` to `2026-11-30`).
2. **Paired Same-Window Comparison & Monthly Dividend Cash Sweep:** Every strategy receives `$1,000` on the 1st trading day of each month (`563` complete calendar months, `Jan 1980` to `Nov 2026`) and runs side by side over identical `[i0, i1]` rolling windows. All strategies accumulate ex-dividend payouts in cash earning `(1 + r) ** (1 / 252)` daily; `Just DCA` sweeps `$1,000 + accumulated dividend cash` once on the 1st trading day of each month, while timing strategies sweep all cash when their trigger fires.
3. **Cash Interest Modeling:** Uninvested cash compounds daily at `(1 + r) ** (1 / 252)` for `r = 0%`, `3%`, and `5%` p.a. sensitivity checks.
4. **Episode Peak/Trough Detection:** `get_episodes()` identifies exact prior peaks and absolute lowest troughs across every completed `>=5%` (`54` episodes) and `>=10%` (`20` episodes) peak-to-trough decline.
5. **True Time Traveller (`TT`):** Uses backward suffix minima (`np.minimum.accumulate`) over remaining daily prices in each rolling window, buying immediately when no cheaper future day exists inside that window and hoarding cash otherwise.
6. **Annualized Return (IRR):** `solve_irr()` solves exact money-weighted monthly IRR (`%`) via bisection across all `K` monthly `$1,000` contributions in each window.

```python
# scripts/generate_method_charts.py (Strategy 6 Just DCA Day-1 monthly dividend sweep)
def make_05a6_just_dca():
    """Strategy 6: Just DCA showing Day-1 buys ONLY + dividends held in cash until next Month Day 1."""
    x = np.arange(1, 9)
    prices = np.array([100.0, 95.0, 89.0, 82.0, 96.0, 108.0, 112.0, 97.0])
    cash_end = np.array([0.0, 0.0, 18.0, 0.0, 0.0, 0.0, 28.0, 0.0])
    lbls_x = ['M1 D1\n(+$1k)', 'M2 D1\n(+$1k)', 'M2 D20\nEx-Div +$18', 'M3 D1\n(+$1k)',
              'M4 D1\n(+$1k)', 'M5 D1\n(+$1k)', 'M5 D20\nEx-Div +$28', 'M6 D1\n(+$1k)']
    steps = [
        ('buy', 1000.0, 'BUY $1,000\non M1 Day 1', (0, 23), (-0.18, -3.5)),
        ('buy', 1000.0, 'BUY $1,000\non M2 Day 1', (0, 23), (-0.18, -3.8)),
        ('div', 18.0,   'Ex-Div +$18:\nHeld in cash (no mid-mo trade)', (0, 26), (-0.18, -3.5)),
        ('buy', 1018.0, 'BUY $1,018 on M3 Day 1\n($1k paycheck + $18 div)', (0, -32), (0.19, -2.5)),
        ('buy', 1000.0, 'BUY $1,000\non M4 Day 1', (0, 23), (-0.18, -3.5)),
        ('buy', 1000.0, 'BUY $1,000\non M5 Day 1', (0, 23), (0.18, -3.8)),
        ('div', 28.0,   'Ex-Div +$28:\nHeld in cash until M6 D1', (0, 26), (-0.19, -3.8)),
        ('buy', 1028.0, 'BUY $1,028 on M6 Day 1\n($1k paycheck + $28 div)', (-14, -32), (0.18, 2.5)),
    ]
```

### Bonus 7: Reproducible Code & Datasets

Every chart, table figure, and sensitivity test on this page is generated directly from the two CSV datasets and seven modular Python scripts archived below. Place both CSV files inside a folder alongside a `scripts/` directory containing all `.py` files, then run `python scripts/run_all_charts.py` (plus `python scripts/generate_minus5_comparison.py` for the `-5%` vs. `-10%` sensitivity chart) to regenerate all `25` high-resolution PNG charts under `charts/`.

| File | Role | Link |
| :--- | :--- | :--- |
| `stock prices.csv` | Daily `VFINX` price history (`1980-01-02` to `2026-11-30`) | [Download CSV](/assets/code/timing_vs_dca/stock%20prices.csv) |
| `VFINX dividend.csv` | Quarterly `VFINX` dividend payouts (`188` records) | [Download CSV](/assets/code/timing_vs_dca/VFINX%20dividend.csv) |
| `scripts/run_all_charts.py` | Master entrypoint generating main, methodology, case-study, story & bonus charts | [View Script](/assets/code/timing_vs_dca/scripts/run_all_charts.py) |
| `scripts/common_vfinx.py` | Unadjusted NAV reconstruction, episode detector, rolling engine & IRR solver | [View Script](/assets/code/timing_vs_dca/scripts/common_vfinx.py) |
| `scripts/generate_method_charts.py` | Standalone toy methodology charts `05a1` through `05a6` | [View Script](/assets/code/timing_vs_dca/scripts/generate_method_charts.py) |
| `scripts/generate_main_charts.py` | Main rolling charts `05b`, `06`, `07`, `08`, `09`, `09b`, `10`, `12`, and `14` | [View Script](/assets/code/timing_vs_dca/scripts/generate_main_charts.py) |
| `scripts/generate_case_studies.py` | Split case studies `11a`, `11b`, and `11c` | [View Script](/assets/code/timing_vs_dca/scripts/generate_case_studies.py) |
| `scripts/generate_story_charts.py` | Story charts `10a`, `10b`, `12a`, `12b`, and `15` | [View Script](/assets/code/timing_vs_dca/scripts/generate_story_charts.py) |
| `scripts/generate_bonus_charts.py` | Bonus time-near-highs & `-10%` drought chart `13` | [View Script](/assets/code/timing_vs_dca/scripts/generate_bonus_charts.py) |
| `scripts/generate_minus5_comparison.py` | Standalone `-5%` vs. `-10%` sensitivity script & chart `16` | [View Script](/assets/code/timing_vs_dca/scripts/generate_minus5_comparison.py) |
| `scripts/README.md` | Usage notes for the script bundle | [View README](/assets/code/timing_vs_dca/scripts/README.md) |

```bash
python scripts/run_all_charts.py
python scripts/generate_minus5_comparison.py
```
