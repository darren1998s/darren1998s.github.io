---
title: "Lump Sum vs. DCA (Part 2): Peace-of-Mind Tax & Crash Cushions"
sort: 3
collapse_code: true
---

# Lump Sum vs. Dollar-Cost Averaging (Part 2): The Peace-of-Mind Tax & Crash Cushions

**Author:** [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/) · **Companion:** [Part 1 — Win Rates & Horizon Convergence](/DS_finance/lump_sum_vs_dca_part1.html)

## Executive Summary

Pairing every historical start month against itself reveals an algebraic identity: once DCA finishes deploying at month $D$, future market compounding cancels out, locking in a **scale-invariant median wealth cost of ~4.2% for 12-month DCA** (`~0.23% p.a.` over 20 years). In exchange, 12-month DCA cuts severe early 24-month crash drawdowns from **-44.9% down to -32.1%**.

---

## 1. The Scale-Invariant Paired Wealth Drag

$$\frac{W_{\text{DCA}, i}}{W_{\text{LS}, i}} = \frac{W_{\text{DCA}, i}(D) \cdot (P_H / P_D)}{(P_D / P_0) \cdot (P_H / P_D)} = \frac{W_{\text{DCA}, i}(D)}{P_D / P_0}$$

![Paired terminal wealth difference and amortized annualized CAGR gap across horizons](/assets/images/lump_sum_vs_dca/fig3_paired_wealth_cost.png)

| DCA Schedule (3% Cash) | Median Paired Wealth Gap ($\Delta W$) | 5th Pct (Bull Miss) | 95th Pct (Crash Save) | Amortized Gap @ 20Y |
| :--- | :---: | :---: | :---: | :---: |
| **3-Month DCA** | **−1.0%** | −4.6% | +5.0% | **−0.05% p.a.** |
| **6-Month DCA** | **−1.8% to −2.0%** | −7.8% | +9.0% | **−0.09% p.a.** |
| **12-Month DCA** | **−4.2%** | −12.9% | +14.9% | **−0.23% p.a.** |
| **18-Month DCA** | **−6.4%** | −17.6% | +19.2% | **−0.36% p.a.** |

Because the `~4.2%` terminal drag does **not** compound after Year 1, dividing it across a 20-year hold amortizes to just **`-0.23%` per year**—a tiny behavioral insurance premium if phasing in keeps you from panic-selling.

```python
for H in [2, 10, 20]:
    hm = H * 12
    n_win = len(m_px) - hm
    for D in [3, 6, 12, 18]:
        rel_w, cagr_diff = [], []
        for i in range(n_win):
            ls_w, dca_w = sim_window(m_px.values[i : i + hm + 1], D, 0.03)
            rel_w.append((dca_w / ls_w - 1.0) * 100.0)
            cagr_diff.append(((dca_w ** (1.0 / H) - 1.0) - (ls_w ** (1.0 / H) - 1.0)) * 100.0)
        print(f"{H}Y | {D:2d}M DCA | Med dW={np.median(rel_w):+.2f}% | Med dCAGR={np.median(cagr_diff):+.2f}%/yr")
```

---

## 2. When DCA Earns Its Keep: Crash Episodes & Early Drawdowns

![Timeline of 12M DCA wealth advantage over Lump Sum and historical T-bill rates](/assets/images/lump_sum_vs_dca/fig4_crash_protection_timeline.png)

![First 24-month max drawdown cushion and 4 peak-entry crash case studies](/assets/images/lump_sum_vs_dca/fig5_drawdown_and_crash_episodes.png)

| Peak Entry Episode | 2Y Lump Sum | 2Y 6M DCA | 2Y 12M DCA | 12M Paired Advantage (`3% / ^IRX`) | 2Y Max DD: LS $\rightarrow$ 12M DCA |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Dot-Com Peak (`2000-04`)** | −21.7% | −19.5% | **−14.7%** | **+9.0%** / +10.4% | −32.7% $\rightarrow$ **−27.4%** |
| **GFC Peak (`2007-10`)** | −29.0% | −23.9% | **−20.6%** | **+11.7%** / +11.6% | −53.1% $\rightarrow$ **−47.8%** |
| **COVID-19 Shock (`2020-02`)** | +42.7% | **+59.0%** | +46.5% | **+2.6%** / +1.6% | −25.1% $\rightarrow$ **−5.9%** |
| **2022 Rate-Hike Bear (`2022-01`)** | 0.0% | +10.4% | **+18.0%** | **+18.0%** / +16.8% | −23.5% $\rightarrow$ **−9.0%** |

**Takeaway:** Across 391 two-year windows, 12-month DCA cuts the median 24-month max drawdown from **−12.7% to −8.5%** (and the worst 5% crash from **−44.9% to −32.1%**). If you're confident Lump Sum won't make you panic, Lump Sum wins ~75% of the time; if not, a **fixed 6-to-12-month DCA** (with waiting cash in HYSA/T-bills) is a mathematically cheap behavioral hedge.
