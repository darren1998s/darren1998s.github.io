"""Compare -5% and below triggers vs current -10% triggers for Rule-Based Buyer and 80/20 Warchest."""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

from common_vfinx import (
    OUT_DIR, NAVY, SKY, TEAL, AMBER, SLATE,
    apply_chart_style, load_vfinx_data, solve_irr,
)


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
        'start_date': pd.Timestamp(dates[i0]),
        'end_date': pd.Timestamp(dates[i1]),
        'DCA': dca_val, 'DCA_mdd': dca_mdd,
        'Rule10': r10_v, 'Rule10_c': r10_c, 'Rule10_mdd': r10_mdd,
        'Rule5': r5_v,   'Rule5_c': r5_c,   'Rule5_mdd': r5_mdd,
        'WC10': w10_v,   'WC10_c': w10_c,   'WC10_mdd': w10_mdd,
        'WC5': w5_v,     'WC5_c': w5_c,     'WC5_mdd': w5_mdd,
    }


def main(data=None):
    apply_chart_style()
    if data is None:
        data = load_vfinx_data()

    horizons = [5, 10, 15, 20, 30]
    cash_rates = [0.0, 0.03, 0.05]
    m_indices = data['m_indices']

    res = {cr: {} for cr in cash_rates}
    irrs = {cr: {} for cr in cash_rates}
    for cr in cash_rates:
        for yrs in horizons:
            K = yrs * 12
            df = pd.DataFrame([run_minus5_window(data, s, yrs, cr) for s in range(len(m_indices) - K)])
            res[cr][yrs] = df
            irrs[cr][yrs] = {
                k: np.array([solve_irr(v, K) for v in df[k]])
                for k in ['DCA', 'Rule10', 'Rule5', 'WC10', 'WC5']
            }

    # Frequency of days & max drought stats for -5% vs -10%
    dd_full = data['v_full']['dd_52w_u'].values
    dt_full = data['v_full']['Date_dt'].values
    pct_below_5 = (dd_full <= -0.05).mean() * 100.0
    pct_below_10 = (dd_full <= -0.10).mean() * 100.0

    def max_drought(thresh):
        best_yrs = 0.0
        cur_start = None
        for d, dd in zip(dt_full, dd_full):
            if dd > -thresh:
                if cur_start is None:
                    cur_start = d
                else:
                    yrs_d = (pd.Timestamp(d) - pd.Timestamp(cur_start)).days / 365.25
                    if yrs_d > best_yrs:
                        best_yrs = yrs_d
            else:
                cur_start = None
        return best_yrs

    print('\n=== -5% vs -10% TRIGGER COMPARISON (VFINX Jan 1980 to Nov 2026) ===')
    print(f'Trading days <= -5%:  {pct_below_5:.1f}%  | Longest drought without -5% dip:  {max_drought(0.05):.2f} yrs')
    print(f'Trading days <= -10%: {pct_below_10:.1f}%  | Longest drought without -10% dip: {max_drought(0.10):.2f} yrs')

    for cr in cash_rates:
        print(f'\n--- Cash Yield: {int(cr*100)}% p.a. ---')
        for yrs in horizons:
            df = res[cr][yrs]
            ir = irrs[cr][yrs]
            print(f'  {yrs:2d}Y (n={len(df):3d}):', end='')
            for k in ['Rule10', 'Rule5', 'WC10', 'WC5']:
                wr = (df['DCA'] > df[k]).mean() * 100.0
                we = (df['DCA'] / df[k] - 1.0).median() * 100.0
                ie = np.median(ir['DCA'] - ir[k])
                print(f'  {k}: DCA_win={wr:5.1f}%, med_edge={we:+5.2f}%, irr_gap={ie:+5.2f}%/yr |', end='')
            print()

    # Non-overlapping 10Y decades (1986-2026) at 3% cash
    df10_3 = res[0.03][10]
    non_ov_idx = [len(df10_3) - 1 - 120 * k for k in range(3, -1, -1)]
    print('\n--- Non-overlapping 4 Decades (3% Cash) ---')
    for idx_d in non_ov_idx:
        row = df10_3.iloc[idx_d]
        print(f"  {row['start_date'].strftime('%Y-%m')}..{row['end_date'].strftime('%Y-%m')}: "
              f"DCA=${row['DCA']:,.0f} | R10=${row['Rule10']:,.0f} | R5=${row['Rule5']:,.0f} | WC10=${row['WC10']:,.0f} | WC5=${row['WC5']:,.0f}")

    # Rolling MDD summary at 3% cash
    print('\n--- Portfolio Max Drawdown (3% Cash): Just DCA vs Rule(-10%) vs Rule(-5%) vs WC(-10%) vs WC(-5%) ---')
    for yrs in [5, 10, 20]:
        df = res[0.03][yrs]
        print(f"  {yrs:2d}Y Med MDD:  DCA={df['DCA_mdd'].median():.2f}% | R10={df['Rule10_mdd'].median():.2f}% | R5={df['Rule5_mdd'].median():.2f}% | WC10={df['WC10_mdd'].median():.2f}% | WC5={df['WC5_mdd'].median():.2f}%"
              f"  || Worst 10%: DCA={np.percentile(df['DCA_mdd'], 10):.2f}% | WC10={np.percentile(df['WC10_mdd'], 10):.2f}% | WC5={np.percentile(df['WC5_mdd'], 10):.2f}%")

    # Generate 3-panel comparison visual: 16_minus5_vs_minus10_comparison.png
    fig, axes = plt.subplots(1, 3, figsize=(16.2, 5.8))

    # Panel 1: Just DCA Win Rate across 5Y..30Y at 3% cash yield (grouped bars = zero overlap)
    ax1 = axes[0]
    x = np.arange(len(horizons)); bw = 0.20
    WC5_COL = '#6366F1'
    series_1 = [
        ('Rule10', SKY,     'Rule-Based -10%'),
        ('Rule5',  AMBER,   'Rule-Based -5%'),
        ('WC10',   TEAL,    '80/20 WC (-10%)'),
        ('WC5',    WC5_COL, '80/20 WC (-5%)'),
    ]
    for i_s, (k, c, lbl) in enumerate(series_1):
        off = (i_s - 1.5) * bw
        wrs_3 = [(res[0.03][y]['DCA'] > res[0.03][y][k]).mean() * 100.0 for y in horizons]
        bars1 = ax1.bar(x + off, wrs_3, width=bw * 0.90, color=c, alpha=0.90, label=lbl)
        for b, wv in zip(bars1, wrs_3):
            ax1.text(b.get_x() + b.get_width() / 2, wv + 1.2, f'{wv:.0f}%', ha='center', va='bottom', fontsize=6.8, fontweight='bold', color=c, rotation=90)
    ax1.axhline(50, color=SLATE, ls=':', lw=1.1)
    ax1.set_xticks(x); ax1.set_xticklabels([f'{y}Y' for y in horizons], fontsize=9.2, fontweight='bold')
    ax1.set_ylim(0, 118); ax1.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    ax1.set_ylabel('How Often Just DCA Wins (%)', fontsize=9.6, fontweight='bold')
    ax1.set_title('1) DCA Win Rate (3% Cash Yield)\nRule -5% Loses 95% (30Y); 80/20 -5% Virtually Ties (52%)', fontsize=10.1, fontweight='bold')
    ax1.legend(loc='lower right', fontsize=7.8, frameon=True); ax1.grid(axis='y', alpha=0.7)

    # Panel 2: Median Annualized Return Lag (IRR edge vs Just DCA at 3% cash)
    ax2 = axes[1]
    for i_s, (k, c, lbl) in enumerate(series_1):
        off = (i_s - 1.5) * bw
        gaps = [np.median(irrs[0.03][y]['DCA'] - irrs[0.03][y][k]) for y in horizons]
        bars = ax2.bar(x + off, gaps, width=bw * 0.90, color=c, alpha=0.90, label=lbl)
        for b, gv in zip(bars, gaps):
            gv_d = 0.0 if abs(gv) < 0.005 else gv
            ax2.text(b.get_x() + b.get_width() / 2, max(gv_d, 0.0) + 0.03, f'{gv_d:+.2f}%' if gv_d != 0 else '0.00%', ha='center', va='bottom', fontsize=6.8, fontweight='bold', color=c, rotation=90)
    ax2.axhline(0, color='#111827', lw=1.2)
    ax2.set_xticks(x); ax2.set_xticklabels([f'{y}Y' for y in horizons], fontsize=9.2, fontweight='bold')
    ax2.set_ylim(0, 1.55); ax2.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=1))
    ax2.set_ylabel('Median Yearly Lag vs. Just DCA (%/yr)', fontsize=9.6, fontweight='bold')
    ax2.set_title('2) Annualized IRR Drag (3% Cash Yield)\n-5% Shrinks Lag to 0.00-0.08%/yr (Tiny Cushion)', fontsize=10.2, fontweight='bold')
    ax2.legend(loc='upper right', fontsize=7.8, frameon=True); ax2.grid(axis='y', alpha=0.7)

    # Panel 3: Max Drawdown Cushion (5Y, 10Y, 20Y at 3% cash)
    ax3 = axes[2]
    mh = [5, 10, 20]; x3 = np.arange(3); bw3 = 0.24
    for i_m, (col_key, c, lbl) in enumerate([
        ('DCA_mdd',  NAVY,    'Just DCA (100% Invested)'),
        ('WC10_mdd', TEAL,    '80/20 Warchest (-10% Trigger)'),
        ('WC5_mdd',  WC5_COL, '80/20 Warchest (-5% Trigger)'),
    ]):
        off = (i_m - 1.0) * bw3
        vals = [res[0.03][y][col_key].median() for y in mh]
        bars = ax3.bar(x3 + off, vals, width=bw3 * 0.90, color=c, alpha=0.90, label=lbl)
        for b, v in zip(bars, vals):
            ax3.text(b.get_x() + b.get_width() / 2, v - 1.2, f'{v:.1f}%', ha='center', va='top', fontsize=7.6, fontweight='bold', color=c)
    ax3.set_xticks(x3); ax3.set_xticklabels(['5-Year', '10-Year', '20-Year'], fontsize=9.2, fontweight='bold')
    ax3.set_ylim(-54, 0); ax3.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    ax3.set_ylabel('Median Max Portfolio Drawdown (%)', fontsize=9.6, fontweight='bold')
    ax3.set_title('3) Crash Cushion Check (Median Max DD)\n-5% Empties Even Earlier (<0.1% Difference)', fontsize=10.4, fontweight='bold')
    ax3.legend(loc='lower left', fontsize=7.8, frameon=True); ax3.grid(axis='y', alpha=0.7)

    fig.suptitle('Sensitivity Check: Swapping -10% Triggers for -5% and Below (3% Cash Yield)', fontsize=13.5, fontweight='bold', y=0.985)
    fig.text(0.01, 0.01, f'Source: VFINX (Jan 1980 to Nov 2026; dividends held in cash until each strategy next buys). -5% deploys on {pct_below_5:.1f}% of days: Rule -5% loses 95% (30Y), 80/20 -5% ties (52%) at 3% cash.', fontsize=8.1, color=SLATE)
    plt.tight_layout(rect=[0, 0.035, 1, 0.94])
    plt.savefig(os.path.join(OUT_DIR, '16_minus5_vs_minus10_comparison.png'), dpi=200)
    plt.close()
    print('Saved 16_minus5_vs_minus10_comparison.png')


if __name__ == '__main__':
    main()
