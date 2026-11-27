---
title: "Why Passive Investing Won't Make You Rich (And Why You Should Still Do It)"
sort: 7
collapse_code: true
---

# Why Passive Investing Won't Make You Rich (And Why You Should Still Do It)

**Author:** [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/)  
**Original Thread:** [r/singaporefi — "If you're new, investments won't make you rich (probably). But you should still do it anyway"](https://www.reddit.com/r/singaporefi/comments/1qllx5d/if_youre_new_investments_wont_make_you_rich/) (622 upvotes, Jan 2026)

---

## Executive Summary

Every January, gyms fill up with resolutioners chasing rapid transformations—and personal finance feeds fill up with TikTok and YouTube promises that the stock market is a fast-track ticket to "firing your boss" in three years.

When I published this post on `r/singaporefi` in January 2026, my goal was to cut through the noise with simple compounding arithmetic. Even if a post like this feels like yelling into the internet void two weeks later, the math stays stubbornly true:

![Me yelling into the void that is the internet and this sub](/assets/images/investments_wont_make_you_rich/man_yells_at_cloud.png)
*The annual January personal-finance cycle on Reddit: trying to shout realistic compounding math over social-media "get rich quick" hype.*

In this portfolio case study, I expand the original `r/singaporefi` write-up with reproducible Python simulations, closed-form compounding equations, an inflation purchasing-power audit, and a Monte Carlo volatility-drag experiment:

1. **Savings Rate Beats Return in Decade One:** Saving **$500/month at 8% p.a.** produces **$90,062** after 10 years (**66.6%** from your own principal), handily beating a Buffett-like **$200/month at 20% p.a.** (**$67,824**). The 20% investor does not overtake the 8% saver until **Year 13.7 ($144,775)**.
2. **The $1 Million Horizon & Purchasing Power Reality:** Starting from **$10,000** at **8% nominal**, reaching **$1,000,000** takes **59.8 years** with no added savings, **39.7 years** at **$250/month**, and **32.6 years** at **$500/month**. Under **2.5% annual inflation**, however, that nominal $1M in Year 32.6 is worth only **$447,153 in today's purchasing power**.
3. **Chasing "Get Rich Quick" Returns Triggers Ruin:** Turning $10,000 into $1,000,000 in 10 years with no extra deposits requires a **58.49% CAGR**—nearly triple the **best 10-year S&P 500 window in the past century (+21.28%)**. Monte Carlo geometric Brownian motion simulations show that chasing high arithmetic returns via high volatility ($\sigma = 65\%\text{–}95\%$) turns **median 10-year CAGR negative** via variance drag ($-\frac{1}{2}\sigma^2$), leaving **52% to 75% of investors below their starting principal**.

---

## 1. Defining Terms: "Rich" vs. "Enough"

Most disagreements about investing start with an unstated definition:

- **"Rich" (Social Media Definition):** Buying a Lamborghini, flashing a Rolex, or retiring in 3–5 years off a small starting stake.
- **"Wealthy" / Financially Independent (FI):** Accumulating **enough** productive assets to sustain your standard of living without needing active labour—typically achieved over 15 to 35 years.

Broad, low-cost index funds (such as `VWRA` or `CSPX` for Singapore investors) are engineered for the second goal, not the first. If your target is a yacht by 30 on an ordinary salary, index funds are mathematically the wrong instrument—and any instrument claiming to reliably get you there carries catastrophic downside risk.

---

## 2. The "Shovel" Reality: Savings Rate Dominates Returns Early On

Investing is a **multiplier**, not an income **generator**:

- A **10% return** on **$1,000** is **$100** (dinner for two).
- A **10% return** on **$100,000** is **$10,000** (a long-haul holiday).

Obsessing over squeezing an extra 1%–2% of annualised alpha when your portfolio is small misses the primary lever. In the first decade, your **"shovel"**—active income minus spending, i.e. monthly cash flow into the portfolio—drives almost all wealth accumulation.

![The Shovel Reality: Principal Saved vs. Compounded Return](/assets/images/investments_wont_make_you_rich/shovel_vs_return.png)
*Left: First 10 years comparing $500/month at 8% p.a. against $200/month at 20% p.a., with dashed lines showing cumulative principal contributed. Right: Extending the simulation to 20 years reveals the exact crossover at Year 13.7 ($144,775).*

With effective monthly compounding ($r_m = (1 + R)^{1/12} - 1$) and end-of-month contributions $C$:

$$V_m = C \cdot \frac{(1 + r_m)^m - 1}{r_m}$$

- **Investor A ($500/mo @ 8% p.a.):** After 10 years ($m = 120$), accumulates **$90,062**, of which **$60,000 (66.6%)** is pure principal saved and **$30,062 (33.4%)** is investment growth.
- **Investor B ($200/mo @ 20% p.a.):** After 10 years, accumulates **$67,824** ($24,000 principal + $43,824 growth)—still **$22,238 behind** Investor A despite earning Warren Buffett-level annual returns.
- **Crossover Point:** Investor B only pulls ahead in **Month 164 (Year 13.7)** at **$144,775**—and doing so requires sustaining **20% p.a. for nearly 14 consecutive years** without a major blow-up.

### 10-Year Portfolio Sensitivity Grid ($0 Starting Capital)

Scanning across both monthly savings and annual returns confirms how much faster moving **across columns** (growing your shovel) builds Year-10 wealth than chasing higher **rows** (return):

| Annual Return \ Monthly Savings | $200/mo | $350/mo | $500/mo | $750/mo | $1,000/mo | $1,500/mo |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **5% p.a.** | $30.9k | $54.0k | $77.2k | $115.8k | $154.4k | $231.5k |
| **8% p.a.** | $36.0k | $63.0k | **$90.1k** | $135.1k | $180.1k | $270.2k |
| **10% p.a.** | $40.0k | $70.0k | $99.9k | $149.9k | $199.9k | $299.8k |
| **12% p.a.** | $44.4k | $77.7k | $111.0k | $166.4k | $221.9k | $332.9k |
| **15% p.a.** | $52.0k | $91.0k | $130.0k | $195.0k | $260.0k | $390.0k |
| **20% p.a.** | **$67.8k** | $118.7k | $169.6k | $254.3k | $339.1k | $508.7k |

Notice that raising monthly savings from **$200 to $500/month** at a plain **8% index return** ($36.0k → **$90.1k**) generates **+$22.3k more** than jumping from **8% to 20% p.a.** at $200/month ($36.0k → **$67.8k**).

```python
import numpy as np

def simulate_monthly_dca(monthly_contrib: float, annual_rate: float, years: int, initial: float = 0.0):
    """Simulate end-of-month DCA with effective monthly compounding."""
    r_m = (1.0 + annual_rate) ** (1.0 / 12.0) - 1.0
    months = years * 12
    balances = np.zeros(months + 1)
    principals = np.zeros(months + 1)
    balances[0] = principals[0] = initial

    for m in range(1, months + 1):
        balances[m] = balances[m - 1] * (1.0 + r_m) + monthly_contrib
        principals[m] = principals[m - 1] + monthly_contrib

    return np.arange(months + 1) / 12.0, balances, principals

t, bal_500_8, prin_500 = simulate_monthly_dca(500.0, 0.08, 25)
_, bal_200_20, prin_200 = simulate_monthly_dca(200.0, 0.20, 25)

cross_idx = np.where((np.arange(len(t)) > 0) & (bal_200_20 > bal_500_8))[0][0]
print(f"Yr 10 | $500@8%: ${bal_500_8[120]:,.0f} vs $200@20%: ${bal_200_20[120]:,.0f}")
print(f"Crossover: Year {t[cross_idx]:.2f} at ${bal_200_20[cross_idx]:,.0f}")
```

---

## 3. The Math of Reaching $1,000,000 (and Why It Plateaus)

Suppose you start with **$10,000** ($P_0$) and add $C$ every month until reaching target wealth $F = \$1,000,000$ at effective monthly rate $r_m = (1 + R)^{1/12} - 1$. Solving the future-value of an annuity equation for time in years $T$ gives:

$$T(C, R) = \frac{1}{12} \cdot \frac{\ln\!\left(\dfrac{F + C/r_m}{P_0 + C/r_m}\right)}{\ln(1 + r_m)}$$

In the original Reddit post, simulating in integer 1-year steps produced a staircase curve showing a sharp early drop in timeline followed by a long plateau. Re-plotting with exact continuous/monthly compounding—and overlaying **5.5% p.a.** (conservative / SGD-strengthening / inflation-adjusted proxy), **8.0% p.a.** (historical nominal benchmark), and **10.0% p.a.** (optimistic)—explains both *why* the plateau happens and what **$1M is actually worth** when you arrive.

![The $1 Million Reality Check: Horizon, Funding Mix and Purchasing Power](/assets/images/investments_wont_make_you_rich/time_to_1m_and_inflation.png)
*Left: Exact years to reach $1,000,000 from $10,000 starting capital across monthly contributions up to $5,000. Right: Breakdown of principal contributed vs. compounded growth at 8% nominal, alongside the real purchasing power of that $1M under 2.5% annual inflation.*

### Exact Time-to-$1M & Real Purchasing Power ($10,000 Start)

| Monthly Contribution | 8.0% Nominal Years *(Int-Yr Step)* | Total Principal Contributed | Compounding Share of $1M | Real Value of $1M (2.5% Inflation) | 5.5% Conservative / Real Years |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **$0/mo** *(Scenario A)* | **59.8 yrs** *(60 yrs)* | $10,000 | 99.0% | **$228,196** | 86.0 yrs |
| **$250/mo** *(Scenario B)* | **39.7 yrs** *(41 yrs)* | $129,164 | 87.1% | **$375,002** | 51.8 yrs |
| **$500/mo** *(Scenario C)* | **32.6 yrs** *(33 yrs)* | $205,570 | 79.4% | **$447,153** | 41.3 yrs |
| **$1,000/mo** | **25.3 yrs** *(26 yrs)* | $313,070 | 68.7% | **$535,994** | 30.9 yrs |
| **$2,000/mo** | **18.3 yrs** *(19 yrs)* | $448,912 | 55.1% | **$636,622** | 21.5 yrs |
| **$3,000/mo** | **14.6 yrs** *(15 yrs)* | $536,002 | 46.4% | **$697,127** | 16.8 yrs |
| **$5,000/mo** | **10.6 yrs** *(11 yrs)* | $644,895 | 35.5% | **$770,060** | 11.8 yrs |

Three takeaways jump straight out of the math:

1. **Why the Curve Plateaus:** Moving from $0/mo to $500/mo cuts **27.2 years** off the timeline (59.8 → 32.6 yrs). Moving from $3,000/mo to $5,000/mo (+$2,000/mo extra) only saves **4.0 years** (14.6 → 10.6 yrs). Logarithmic compounding means early contributions buy decades of growth, whereas once the horizon shrinks below 15 years, you end up funding **$536k–$645k** of the million out of pocket.
2. **The 5.5% Curve Is Effectively the Inflation-Adjusted Curve:** An **8.0% nominal** return minus **2.5% inflation** yields a real return of $(1.08/1.025) - 1 = \mathbf{5.37\%\text{ p.a.}}$—nearly identical to the post's **5.5% conservative** scenario. That means hitting **$1,000,000 in today's purchasing power** at $500/month takes **~41 years**, not 32.6 years.
3. **Why "$1M Might Not Be Enough":** At 2.5% inflation, a nominal $1M milestone reached after 32.6 years buys only **$447k** of today's goods—confirming the Singapore-specific reality that $1M nominal is a solid *foundation*, not a luxury finish line.

```python
def years_to_target(initial: float, monthly_contrib: float, annual_rate: float, target: float = 1_000_000.0):
    """Exact closed-form years to reach target wealth under effective monthly compounding."""
    r_m = (1.0 + annual_rate) ** (1.0 / 12.0) - 1.0
    if monthly_contrib == 0:
        return np.log(target / initial) / np.log(1.0 + annual_rate)
    n_months = np.log((target + monthly_contrib / r_m) / (initial + monthly_contrib / r_m)) / np.log(1.0 + r_m)
    return n_months / 12.0

for c in [0, 250, 500, 1000, 2000, 3000, 5000]:
    yrs = years_to_target(10_000.0, c, 0.08)
    real_val = 1_000_000.0 / (1.025 ** yrs)
    print(f"+${c:>4d}/mo -> {yrs:5.2f} yrs | Real $1M (2.5% infl): ${real_val:,.0f}")
```

---

## 4. The "Get Rich Quick" Math: Why Chasing 58.5% Leads to Ruin

What if you refuse to wait 33 years and want **$10,000** to become **$1,000,000** in **10 years** with zero extra deposits? The required Compound Annual Growth Rate (CAGR) is:

$$\text{CAGR}_{\text{req}} = \left(\frac{1{,}000{,}000}{10{,}000}\right)^{1/10} - 1 = 100^{0.1} - 1 = \mathbf{58.49\%\text{ p.a.}}$$

Even adding **$500/month** for 10 years still demands a **44.20% CAGR**; adding **$1,500/month** still demands **29.90% CAGR**.

### Empirical Reality: 100 Years of Rolling 10-Year S&P 500 Returns (1926–2025)

How realistic are 20%+ annualised 10-year returns in broad equities? Across **1,081 rolling 10-year windows** of the S&P 500 from January 1926 to December 2025 (from [LazyPortfolioETF](https://www.lazyportfolioetf.com/etf/spdr-sp-500-spy-rolling-returns/)):

![SPDR S&P 500 100-Year Rolling 10-Year Returns](/assets/images/investments_wont_make_you_rich/spy_100y_rolling_10y.png)
*Empirical 10-year rolling annualized returns of the S&P 500 from Jan 1926 to Dec 2025: Median +10.63%, Best +21.28% (Jun 1949–May 1959), Worst -5.38% (Sep 1929–Aug 1939), with 58 negative windows out of 1,081 (5.37%).*

Even the single luckiest 10-year entry point in a century (**+21.28% p.a.**) falls almost **37 percentage points short** of the **58.49% p.a.** needed to 100x $10,000 in a decade.

### The Volatility Drag Proof (Monte Carlo Simulation)

To achieve a shot at 58.5% p.a., speculators abandon diversified equities for **0DTE options, high leverage, or concentrated micro-caps/crypto**. That introduces massive return volatility $\sigma$—and under geometric compounding, volatility directly destroys median growth via **variance drag**:

$$g_{\text{median}} = \mu - \frac{1}{2}\sigma^2$$

Notice the $-\frac{1}{2}\sigma^2$ penalty: when volatility doubles, the drag **quadruples**. Running **10,000 Monte Carlo log-normal paths** over 10 years starting from **$10,000** reveals why "high expected return" gambles statistically wipe people out:

![Required CAGR and Volatility Drag 10-Year Terminal Wealth](/assets/images/investments_wont_make_you_rich/cagr_and_volatility_drag.png)
*Left: Required CAGR to hit $1,000,000 across horizons versus 100-year S&P 500 rolling 10-year benchmarks. Right: Simulated 10-year terminal wealth distributions ($N = 10{,}000$ paths, log scale; boxes = 25th–75th percentile, whiskers = 10th–90th percentile).*

| Strategy Profile ($\mu$, $\sigma$) | Variance Drag ($-\frac{1}{2}\sigma^2$) | Median CAGR | Mean Terminal Wealth | **Median Terminal Wealth** | $P(\text{Loss} < \$10\text{k})$ | $P(\text{Ruin} < \$1\text{k})$ | $P(\ge \$1\text{M})$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Broad Index** ($\mu=8\%$, $\sigma=16\%$) | -1.28% | **+6.72%** | $22,178 | **$19,451** | **9.7%** | **0.0%** | 0.00% |
| **Concentrated Growth** ($\mu=12\%$, $\sigma=30\%$) | -4.50% | **+7.50%** | $33,888 | **$21,353** | 21.0% | 0.1% | 0.01% |
| **Speculative / Leverage** ($\mu=20\%$, $\sigma=65\%$) | **-21.13%** | **-1.13%** | $74,793 | **$9,278** | **51.6%** | **14.2%** | 1.23% |
| **Extreme Options / Crypto** ($\mu=25\%$, $\sigma=95\%$) | **-45.13%** | **-20.12%** | $178,976 | **$1,289** | **75.1%** | **46.4%** | **1.33%** |

Look closely at the bottom row (**Extreme Options / Crypto**):
- Its **arithmetic mean wealth ($178,976)** and **1.33% jackpot rate ($\ge$ $1M)** are the exact screenshots that go viral on TikTok and `r/wallstreetbets`.
- Meanwhile, **75.1% of participants lose money**, **46.4% lose over 90% of their capital**, and the **median investor walks away with $1,289** (-87.1%). Accepting "boring" 8% index returns is not settling—it is the mathematical filter that keeps $-\frac{1}{2}\sigma^2$ from liquidating your net worth.

```python
rng = np.random.default_rng(42)
n_paths, T = 10_000, 10.0
profiles = [
    ("Broad Index", 0.08, 0.16),
    ("Concentrated Growth", 0.12, 0.30),
    ("Speculative / Leverage", 0.20, 0.65),
    ("Extreme Options / Crypto", 0.25, 0.95),
]

for name, mu, sigma in profiles:
    z = rng.standard_normal(n_paths)
    terminal = 10_000.0 * np.exp((mu - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * z)
    print(
        f"{name:25s} | Med: ${np.median(terminal):8,.0f} | Mean: ${np.mean(terminal):9,.0f} "
        f"| P(<$10k): {np.mean(terminal < 10_000):5.1%} | P(<$1k): {np.mean(terminal < 1_000):5.1%} "
        f"| P(>=$1M): {np.mean(terminal >= 1_000_000):5.2%}"
    )
```

---

## 5. How People Actually Build Wealth & The Singapore FI Playbook

Surveys of multi-millionaires—such as the Spectrem Group research highlighted by [The Plain Bagel](https://youtu.be/H5jPJQ5cVGU?t=488) and [The Money Guy Millionaire Survey](https://moneyguy.com/article/millionaire-habits-revealed-2025-client-survey-data/)—consistently find that ultra-wealthy households did **not** get rich from a single lucky stock pick or crypto gamble. Instead, wealth came from:

1. **High-earning careers** (executive, medical, legal, engineering/tech) or **business ownership**
2. **A disciplined, automated savings program** (living below means and investing consistently)
3. **Time in broad markets**—using investments to **park, protect, and compound** the surplus generated by active work

For a Singaporean starting out today, the evidence-based pipeline is straightforward:

```mermaid
flowchart LR
    A["1. Build Safety Buffer\n(HYSA / SSB / T-Bills)"] --> B["2. Maximise Your 'Shovel'\n(Skills, Career & Savings Rate)"]
    B --> C["3. Automate Into Broad ETFs\n(e.g. VWRA / CSPX, 15% UCITS WHT)"]
    C --> D["4. Ignore Short-Term Noise\n(Absorb -20% to -50% Drawdowns)"]
    D --> E["5. Compound to 'Enough'\n(Financial Independence)"]
```

1. **Read the foundations first:** Start with the `r/singaporefi` [Starting Guide to FI](http://www.reddit.com/r/singaporefi/comments/j7f815/starting_guide_to_fi/) and my [2025 Semi-Detailed Guide to Financial Independence](https://www.reddit.com/r/singaporefi/comments/1mu8b2v/a_semidetailed_2025_guide_to_financial/).
2. **Secure short-term obligations first:** Keep emergency cash and near-term goals (BTO downpayment, wedding, tuition) in safe, liquid SGD instruments (high-yield savings accounts, Singapore Savings Bonds, or 6-month T-bills).
3. **Grow your savings rate without burning out:** Every extra dollar saved matters far more in Years 1–10 than chasing an extra 1% return. Balance aggressive saving with actually living your 20s and 30s.
4. **Buy broad, low-cost global/US index ETFs:** For Singapore-based investors, Ireland-domiciled accumulating UCITS ETFs like `VWRA` (FTSE All-World) and `CSPX` (S&P 500) halve US dividend withholding tax from 30% to 15% and automatically reinvest dividends. *(For a quantitative test of why even concentrated mega-cap "winner-picking" struggles to beat broad indexing on risk-adjusted returns, see my companion [S&P 500 Top-N Winner-Picking Backtest](/DS_files/reddit_analysis.html).)*
5. **Stay invested:** Volatility is the fee you pay for positive real compounding over decades.

---

## 6. Key Limitations & Final Takeaway

- **Constant-Return Simplification:** Simulations above use fixed annualised returns (5.5%, 8%, 10%) for clarity. Real equity paths experience sequence-of-returns risk—a severe crash near retirement hurts far more than a crash in Year 3 when your portfolio is still small and monthly contributions buy cheap shares.
- **Currency & Inflation Assumptions:** The 2.5% inflation benchmark reflects a reasonable long-run developed-market baseline, while the 5.5% curve approximates both a conservative balanced portfolio and a realistic after-inflation equity return (or SGD appreciation drag against USD assets).
- **Bottom Line:** Passive index investing will probably never turn $10,000 into a Lamborghini in five years. What it *will* do—with extraordinarily high historical probability—is convert consistent career savings into financial independence and peace of mind.
