---
title: "Why Index Funds Won't Make You Rich (Part 1): The Shovel & $1M Math"
sort: 4
collapse_code: true
---

# Why Passive Investing Won't Make You Rich (Part 1): The "Shovel" & $1M Math

**Author:** [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/) · **Original Thread:** [r/singaporefi (622 upvotes, Jan 2026)](https://www.reddit.com/r/singaporefi/comments/1qllx5d/if_youre_new_investments_wont_make_you_rich/)

## Executive Summary

Broad index funds (`VWRA`, `CSPX`) are built to deliver a reliable, modest retirement rather than a 3-year Lamborghini. In your first decade, **your savings rate ("the shovel") dwarfs your annual return**: saving **$500/month at 8% p.a.** beats **$200/month at 20% p.a.** for **13.7 years**, and under 2.5% inflation a nominal **$1,000,000** in Year 32.6 buys only **$447k** in today's purchasing power.

![Me yelling into the void that is the internet and this sub](/assets/images/investments_wont_make_you_rich/man_yells_at_cloud.png)

---

## 1. The "Shovel" Reality: Savings Rate Dominates Decade One

Investing is a **multiplier**, not an income **generator**: 10% on `$1,000` is `$100` (dinner for two), whereas 10% on `$100,000` is `$10,000`.

![The Shovel Reality: Principal Saved vs. Compounded Return](/assets/images/investments_wont_make_you_rich/shovel_vs_return.png)

After 10 years, **Investor A (`$500/mo @ 8% p.a.`)** holds **`$90,062`** (`66.6%` from principal saved), whereas **Investor B (`$200/mo @ 20% p.a.`)** holds **`$67,824`**. Even with Warren Buffett-level annual returns, Investor B stays **`$22,238` behind** at Year 10 and only catches up at **Year 13.7 (`$144,775`)**.

```python
import numpy as np

def simulate_monthly_dca(monthly_contrib: float, annual_rate: float, years: int, initial: float = 0.0):
    r_m = (1.0 + annual_rate) ** (1.0 / 12.0) - 1.0
    months = years * 12
    bal = np.zeros(months + 1)
    bal[0] = initial
    for m in range(1, months + 1):
        bal[m] = bal[m - 1] * (1.0 + r_m) + monthly_contrib
    return np.arange(months + 1) / 12.0, bal

t, b_500 = simulate_monthly_dca(500.0, 0.08, 25)
_, b_200 = simulate_monthly_dca(200.0, 0.20, 25)
cross = np.where((np.arange(len(t)) > 0) & (b_200 > b_500))[0][0]
print(f"Yr 10: $500@8%=${b_500[120]:,.0f} vs $200@20%=${b_200[120]:,.0f} | Crossover: Yr {t[cross]:.2f} (${b_200[cross]:,.0f})")
```

---

## 2. Exact Time-to-$1M & Real Purchasing Power (`$10,000` Start)

$$T(C, R) = \frac{1}{12} \cdot \frac{\ln\!\left(\dfrac{F + C/r_m}{P_0 + C/r_m}\right)}{\ln(1 + r_m)}$$

![The $1 Million Reality Check: Horizon, Funding Mix and Purchasing Power](/assets/images/investments_wont_make_you_rich/time_to_1m_and_inflation.png)

| Monthly Deposit | 8.0% Nominal Years | Total Principal | Real Value of $1M (2.5% Inflation) | 5.5% Real / Conservative Years |
| :--- | :---: | :---: | :---: | :---: |
| **$0/mo** | **59.8 yrs** | $10,000 | **$228,196** | 86.0 yrs |
| **$250/mo** | **39.7 yrs** | $129,164 | **$375,002** | 51.8 yrs |
| **$500/mo** | **32.6 yrs** | $205,570 | **$447,153** | 41.3 yrs |
| **$1,000/mo** | **25.3 yrs** | $313,070 | **$535,994** | 30.9 yrs |
| **$3,000/mo** | **14.6 yrs** | $536,002 | **$697,127** | 16.8 yrs |

Notice why the curve plateaus: going from `$0 → $500/mo` saves **27.2 years**, whereas jumping from `$3,000 → $5,000/mo` saves only **4.0 years** (14.6 → 10.6 yrs). Meanwhile, `8.0%` nominal minus `2.5%` inflation equals **`5.37%` real**, meaning the `5.5%` curve closely tracks inflation-adjusted reality (`~41 years` at `$500/mo` for `$1M` in today's purchasing power).

*Next: [Part 2: Chasing 58% Returns & Volatility Drag](/DS_finance/investing_math_part2.html).*
