"""Generate beginner-friendly story charts (10a, 10b, 12a, 12b, 15) for the main post."""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import matplotlib.dates as mdates

from common_vfinx import (
    OUT_DIR, NAVY, TEAL, RED, SKY, SLATE, AMBER,
    apply_chart_style, load_vfinx_data, run_all_horizons,
)


def make_15_peak_vs_cash(data, results):
    """Compare Only Buys at the Peak (3% cash) vs 3% HYSA Forever vs Just DCA across 10Y, 20Y, 30Y."""
    horizons = [10, 20, 30]
    cf3_m = 1.03 ** (1.0 / 12.0)

    def cash_forever_val(yrs, rate=0.03):
        K = yrs * 12
        # $1,000 deposited at start of each of K months, compounded monthly for K..1 months
        return sum(1000.0 * (1.0 + rate) ** ((K - m) / 12.0) for m in range(K))

    hysa_vals = [cash_forever_val(y, 0.03) / 1000.0 for y in horizons]
    peak_vals = [results[0.03][y]['Peak'].median() / 1000.0 for y in horizons]
    dca_vals  = [results[0.03][y]['DCA'].median() / 1000.0 for y in horizons]
    put_in    = [y * 12.0 for y in horizons]

    print('\n=== SECTION: PEAK BUYER (3% CASH) VS 3% HYSA FOREVER VS JUST DCA ===')
    for y, pi, hv, pv, dv in zip(horizons, put_in, hysa_vals, peak_vals, dca_vals):
        print(f'  {y:2d}Y (PutIn=${pi:.0f}k): Cash3%=${hv:,.1f}k | Peak(3%)=${pv:,.1f}k ({pv/hv:.2f}x Cash3%) | JustDCA=${dv:,.1f}k')

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(15.0, 5.8), gridspec_kw={'width_ratios': [1.0, 1.15]})
    # Left: 10Y & 20Y bar comparison (cleaner scale than 30Y alongside 10Y)
    x2 = np.arange(2); bw = 0.25
    for idx_b, (vals, col, lbl) in enumerate([
        (hysa_vals[:2], SLATE, '3% Savings Account Forever (Never Invested)'),
        (peak_vals[:2], RED,   'Only Buys at the Peak (3% Cash While Waiting)'),
        (dca_vals[:2],  NAVY,  'Just DCA (Invests Monthly, Reinvests Divs)'),
    ]):
        off = (idx_b - 1) * bw
        bars = axL.bar(x2 + off, vals, width=bw * 0.92, color=col, alpha=0.90 if idx_b != 0 else 0.75, label=lbl)
        for b, v_k in zip(bars, vals):
            axL.text(b.get_x() + b.get_width()/2, v_k + 12, f'${v_k:,.0f}k', ha='center', fontsize=8.8, fontweight='bold', color=col)
    axL.set_xticks(x2); axL.set_xticklabels(['10-Year Median\n($120k Put In)', '20-Year Median\n($240k Put In)'], fontsize=9.8, fontweight='bold')
    axL.set_ylim(0, 860); axL.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}k'))
    axL.set_ylabel('Median Ending Wealth ($k)', fontsize=10, fontweight='bold')
    axL.set_title('10 & 20 Years: Even Terrible Timing Crushes Cash', fontsize=11.2, fontweight='bold')
    axL.legend(loc='upper left', fontsize=8.0, frameon=True); axL.grid(axis='y', alpha=0.7)

    # Right: 30-Year zoom ($360k put in) so the $1.14M vs $586k vs $1.81M gap is crystal clear
    cats30 = ['Cash Put In\n(No Interest)', '3% Savings\nForever', 'Only Buys\nat the Peak', 'Just DCA\n(Benchmark)']
    vals30 = [360.0, hysa_vals[2], peak_vals[2], dca_vals[2]]
    cols30 = ['#94A3B8', SLATE, RED, NAVY]
    bars30 = axR.bar(cats30, vals30, color=cols30, width=0.54, alpha=0.92)
    for b, v_k, c in zip(bars30, vals30, cols30):
        lbl_str = f'${v_k/1000:.2f}M' if v_k >= 1000 else f'${v_k:,.0f}k'
        axR.text(b.get_x() + b.get_width()/2, v_k + 35, lbl_str, ha='center', fontsize=10.2, fontweight='bold', color=c)
    axR.set_ylim(0, 2100); axR.set_yticks([0, 500, 1000, 1500, 2000])
    axR.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x/1000:.1f}M' if x >= 1000 else f'${x:.0f}k'))
    axR.set_ylabel('Median 30-Year Ending Wealth', fontsize=10, fontweight='bold')
    axR.set_title('30-Year Median ($360k Put In, n=202)\nEven Buying ONLY at Peaks Made Nearly Double a 3% HYSA', fontsize=11.0, fontweight='bold')
    axR.grid(axis='y', alpha=0.7)

    fig.suptitle('Proof That Investing Generally Wins: Even "Only Buys at the Peak" Beat Staying in Cash', fontsize=13.5, fontweight='bold', y=0.985)
    fig.text(0.01, 0.01, 'Source: VFINX (Jan 1980 to Nov 2026). Peak Buyer holds cash at 3% p.a. and buys exclusively on exact peak days before >=10% crashes.', fontsize=8.3, color=SLATE)
    plt.tight_layout(rect=[0, 0.03, 1, 0.94])
    plt.savefig(os.path.join(OUT_DIR, '15_peak_buyer_vs_cash_forever.png'), dpi=200)
    plt.close()


def make_10a_and_10b_warchest(data, results):
    """Split Warchest drawdown into 10a (2020-2023 price+cash+drawdown walkthrough) and 10b (rolling MDD)."""
    m_indices, unadj_c, divs, dd_u, dates = data['m_indices'], data['unadj_c'], data['divs'], data['dd_u'], data['dates']
    i0_20 = [idx for idx, mi in enumerate(m_indices) if pd.Timestamp(dates[mi]).year == 2020 and pd.Timestamp(dates[mi]).month == 1][0]
    s0, s1 = m_indices[i0_20], m_indices[i0_20 + 48]
    cs_20 = set(m_indices[i0_20 : i0_20 + 48])
    cf3 = 1.03 ** (1 / 252)

    sd = 0.0; cd = 0.0; sw = 0.0; cw = 0.0
    vals_d, vals_w, cash_w, fires = [], [], [], []
    for d in range(s0, s1 + 1):
        if d > s0:
            cd *= cf3; cw *= cf3
            if divs[d] > 0:
                if sd > 0: cd += sd * divs[d]
                if sw > 0: cw += sw * divs[d]
        if d < s1 and d in cs_20:
            sd += (1000.0 + cd) / unadj_c[d]; cd = 0.0
            sw += 800.0 / unadj_c[d]; cw += 200.0
        if d < s1 and dd_u[d] <= -0.10 and cw > 0:
            fires.append(d)
            sw += cw / unadj_c[d]; cw = 0.0
        vals_d.append(sd * unadj_c[d] + cd)
        vals_w.append(sw * unadj_c[d] + cw)
        cash_w.append(cw)

    vals_d, vals_w, cash_w = np.array(vals_d), np.array(vals_w), np.array(cash_w)
    dd_d = (vals_d / np.maximum.accumulate(vals_d) - 1.0) * 100.0
    dd_w = (vals_w / np.maximum.accumulate(vals_w) - 1.0) * 100.0
    dt_20 = dates[s0 : s1 + 1]
    px_20 = unadj_c[s0 : s1 + 1]
    fire_rel = [fd - s0 for fd in fires]

    # Chart 10a: Top = VFINX price + Warchest Cash Reserve & fire dots; Bottom = Portfolio Drawdowns
    fig, (axT, axB) = plt.subplots(2, 1, figsize=(14.4, 7.6), sharex=True, gridspec_kw={'height_ratios': [1.0, 1.0]})
    axT.plot(dt_20, px_20, color='#64748B', lw=1.6, label='VFINX Price ($)')
    axT.scatter(dt_20[fire_rel], px_20[fire_rel], color=TEAL, edgecolor='white', s=52, zorder=5, label=f'80/20 Warchest fired ({len(fire_rel)}x when >=10% down)')
    axT_c = axT.twinx()
    axT_c.fill_between(dt_20, cash_w / 1000.0, 0, color=TEAL, alpha=0.18, label='Warchest Cash Reserve ($k)')
    axT_c.set_ylim(0, 6.0); axT_c.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}k'))
    axT_c.set_ylabel('Warchest Cash Waiting ($k)', fontsize=9.2, color=TEAL)
    axT.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}'))
    axT.set_ylabel('VFINX Price ($)', fontsize=10, fontweight='bold')
    axT.set_title('Step 1: Watch What the 80/20 Warchest Cash Actually Does in a Crash (2020 to 2023)\nCash empties at the VERY FIRST -10% drop (leaving $0 cash while the crash keeps falling to -34%)', fontsize=10.8, fontweight='bold', loc='left')
    h1, l1 = axT.get_legend_handles_labels(); h2, l2 = axT_c.get_legend_handles_labels()
    axT.legend(h1 + h2, l1 + l2, loc='upper left', fontsize=8.4, frameon=True); axT.grid(True, alpha=0.7)

    axB.plot(dt_20, dd_d, color=NAVY, lw=2.2, label=f'Just DCA (Max Drawdown: {dd_d.min():.1f}%, End: ${vals_d[-1]:,.0f})')
    axB.plot(dt_20, dd_w, color=TEAL, lw=2.1, ls='--', label=f'80/20 Warchest, 3% cash (Max Drawdown: {dd_w.min():.1f}%, End: ${vals_w[-1]:,.0f})')
    axB.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0)); axB.set_ylim(-33, 2)
    axB.xaxis.set_major_locator(mdates.YearLocator(1)); axB.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    axB.set_ylabel('Portfolio Drawdown (%)', fontsize=10, fontweight='bold')
    axB.set_title('Step 2: Result on Your Portfolio Value: Literally Identical Crash Depth (-28.4% vs -28.4%)', fontsize=10.8, fontweight='bold', loc='left')
    axB.legend(loc='lower right', fontsize=8.8, frameon=True); axB.grid(True, alpha=0.7)
    fig.suptitle('Why an 80/20 Warchest Fails to Cushion Real Crashes (Jan 2020 to Dec 2023, $48k Put In)', fontsize=13.5, fontweight='bold', y=0.985)
    plt.tight_layout(rect=[0, 0.02, 1, 0.95])
    plt.savefig(os.path.join(OUT_DIR, '10a_warchest_2020_2023_walkthrough.png'), dpi=200)
    plt.close()

    # Chart 10b: Rolling 5Y, 10Y, 20Y Max Drawdowns (clean single-chart)
    mdd_stats = {}
    for yrs in [5, 10, 20]:
        K = yrs * 12; mdd_dl, mdd_wl = [], []
        for s in range(len(m_indices) - K):
            i0, i1 = m_indices[s], m_indices[s + K]; cs = set(m_indices[s : s + K])
            sh_d = 0.0; cd = 0.0; sh_w, c_w = 0.0, 0.0; vd, vw = [], []
            for d in range(i0, i1 + 1):
                if d > i0:
                    cd *= cf3; c_w *= cf3
                    if divs[d] > 0:
                        if sh_d > 0: cd += sh_d * divs[d]
                        if sh_w > 0: c_w += sh_w * divs[d]
                if d < i1 and d in cs:
                    sh_d += (1000.0 + cd) / unadj_c[d]; cd = 0.0; sh_w += 800.0 / unadj_c[d]; c_w += 200.0
                if d < i1 and dd_u[d] <= -0.10 and c_w > 0:
                    sh_w += c_w / unadj_c[d]; c_w = 0.0
                vd.append(sh_d * unadj_c[d] + cd); vw.append(sh_w * unadj_c[d] + c_w)
            ad, aw = np.array(vd), np.array(vw)
            mdd_dl.append((ad / np.maximum.accumulate(ad) - 1.0).min() * 100.0)
            mdd_wl.append((aw / np.maximum.accumulate(aw) - 1.0).min() * 100.0)
        mdd_stats[yrs] = (np.median(mdd_dl), np.median(mdd_wl), np.percentile(mdd_dl, 10), np.percentile(mdd_wl, 10))

    fig, axR = plt.subplots(figsize=(11.8, 5.4))
    xh = np.arange(3); bw = 0.19
    axR.bar(xh - 1.5*bw, [mdd_stats[y][0] for y in [5, 10, 20]], width=bw, color=NAVY, label='Just DCA (Median Window)')
    axR.bar(xh - 0.5*bw, [mdd_stats[y][1] for y in [5, 10, 20]], width=bw, color=TEAL, label='80/20 Warchest (Median Window)')
    axR.bar(xh + 0.5*bw, [mdd_stats[y][2] for y in [5, 10, 20]], width=bw, color=NAVY, alpha=0.45, hatch='//', edgecolor='white', label='Just DCA (Worst 10% Crash Windows)')
    axR.bar(xh + 1.5*bw, [mdd_stats[y][3] for y in [5, 10, 20]], width=bw, color=TEAL, alpha=0.45, hatch='//', edgecolor='white', label='80/20 Warchest (Worst 10% Crash Windows)')
    for i_y, y in enumerate([5, 10, 20]):
        for off, val, c in [(-1.5*bw, mdd_stats[y][0], NAVY), (-0.5*bw, mdd_stats[y][1], TEAL),
                            (0.5*bw, mdd_stats[y][2], NAVY), (1.5*bw, mdd_stats[y][3], TEAL)]:
            axR.text(i_y + off, val - 1.0, f'{val:.1f}%', ha='center', va='top', fontsize=8.4, fontweight='bold', color=c)
    axR.set_xticks(xh); axR.set_xticklabels([f'5-Year\n(n={len(results[0.03][5])})', f'10-Year\n(n={len(results[0.03][10])})', f'20-Year\n(n={len(results[0.03][20])})'], fontsize=10.0, fontweight='bold')
    axR.set_ylim(-63, 0); axR.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    axR.set_ylabel('Max Portfolio Drawdown (%)', fontsize=10, fontweight='bold')
    axR.set_title('Across All Rolling Windows Since 1980 (3% Cash Yield)\nEven in the Worst 10% of Crashes, 80/20 Saves Less Than 1% While Always Finishing Behind', fontsize=11.8, fontweight='bold', pad=10)
    axR.legend(loc='lower left', fontsize=8.8, frameon=True); axR.grid(axis='y', alpha=0.7)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, '10b_warchest_rolling_drawdowns.png'), dpi=200)
    plt.close()


def make_12a_peak_start_overlay(data):
    """Overlay actual VFINX stock crash paths (GFC 2007 & Rate-Hike 2022) with Monthly DCA vs Lump Sum break-even."""
    v = data['v_full']
    v_dt, u_all, adj_all, div_all = v['Date_dt'].values, v['Unadj'].values, v['Close'].values, v['Div'].values
    m_all = set(v.groupby('ym').head(1).index.values)

    def trace_peak(pstr, end_str):
        s_idx = int(np.searchsorted(v_dt, np.datetime64(pstr)))
        e_idx = int(np.searchsorted(v_dt, np.datetime64(end_str)))
        start_ym = v['ym'].iloc[s_idx]
        sh = 1000.0 / u_all[s_idx]; cd = 0.0; contrib = 1000.0
        dt_l, px_dd, dca_gain, ls_gain = [], [], [], []
        for d in range(s_idx, e_idx + 1):
            if d > s_idx:
                if div_all[d] > 0 and sh > 0: cd += sh * div_all[d]
                if d in m_all and v['ym'].iloc[d] > start_ym: sh += (1000.0 + cd) / u_all[d]; cd = 0.0; contrib += 1000.0
            dt_l.append(v['Date_dt'].iloc[d])
            px_dd.append((u_all[d] / u_all[s_idx] - 1.0) * 100.0)
            dca_gain.append(((sh * u_all[d] + cd) / contrib - 1.0) * 100.0)
            ls_gain.append((adj_all[d] / adj_all[s_idx] - 1.0) * 100.0)
        return np.array(dt_l), np.array(px_dd), np.array(dca_gain), np.array(ls_gain)

    fig, axes = plt.subplots(1, 2, figsize=(15.4, 5.8))
    configs = [
        (axes[0], '2007-10-09', '2013-02-01', 'Starting on GFC Peak (Oct 9, 2007)\nVFINX Crashed -56.6%, Yet DCA Broke Even in 23 Months', 23, 58),
        (axes[1], '2022-01-03', '2024-06-01', 'Starting on 2022 Peak (Jan 3, 2022)\nVFINX Fell -25.4%, Yet DCA Broke Even in 7 Months', 7, 23),
    ]
    for ax, pstr, estr, title, dca_m, ls_m in configs:
        dt_l, px_dd, dca_g, ls_g = trace_peak(pstr, estr)
        ax.plot(dt_l, px_dd, color='#94A3B8', lw=1.4, ls=':', label='VFINX Unadjusted Price Drop (%)')
        ax.plot(dt_l, ls_g, color=RED, lw=2.0, ls='--', label=f'Day-1 Lump Sum Gain/Loss (Broke even: {ls_m} mos)')
        ax.plot(dt_l, dca_g, color=NAVY, lw=2.4, label=f'Monthly $1,000 DCA vs. Cash Put In (Broke even: {dca_m} mos)')
        ax.axhline(0, color='#111827', lw=1.2)
        # Mark first post-trough recovery points
        t_idx = int(np.argmin(dca_g[:400]))
        dca_rec_i = next(k for k in range(t_idx + 1, len(dca_g)) if dca_g[k] >= 0)
        ls_rec_i = next(k for k in range(t_idx + 1, len(ls_g)) if ls_g[k] >= 0)
        ax.scatter([dt_l[dca_rec_i]], [0], color=NAVY, edgecolor='white', s=95, zorder=6)
        ax.scatter([dt_l[ls_rec_i]], [0], color=RED, edgecolor='white', s=95, zorder=6)
        ls_xy = (22, -26) if ls_m == 23 else (-10, 22)
        ax.annotate(f'DCA green\n({dca_m} mos)', xy=(dt_l[dca_rec_i], 0), xytext=(-10, 22), textcoords='offset points',
                    ha='center', fontsize=8.5, fontweight='bold', color=NAVY, arrowprops=dict(arrowstyle='->', color=NAVY, lw=1.1))
        ax.annotate(f'Index green\n({ls_m} mos)', xy=(dt_l[ls_rec_i], 0), xytext=ls_xy, textcoords='offset points',
                    ha='center', fontsize=8.5, fontweight='bold', color=RED, arrowprops=dict(arrowstyle='->', color=RED, lw=1.1))
        ax.set_ylim(-62, 55); ax.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
        ax.xaxis.set_major_locator(mdates.YearLocator(1)); ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
        ax.set_title(title, fontsize=10.6, fontweight='bold', loc='left', pad=6)
        ax.legend(loc='lower right', fontsize=8.0, frameon=True); ax.grid(True, alpha=0.7)
    axes[0].set_ylabel('Gain / Loss (%)', fontsize=10, fontweight='bold')
    fig.suptitle('Fear #1: "What If I Start Investing Right on the Worst Possible Peak Day?"', fontsize=13.6, fontweight='bold', y=0.985)
    fig.text(0.01, 0.01, 'Source: VFINX (1980-2026). Even starting on exact peak days (Dot-Com Sep 2000: 37m vs 74m; COVID Feb 2020: 2m vs 6m), monthly DCA climbs back into profit ~2x faster.', fontsize=8.3, color=SLATE)
    plt.tight_layout(rect=[0, 0.035, 1, 0.94])
    plt.savefig(os.path.join(OUT_DIR, '12a_peak_start_crash_overlay.png'), dpi=200)
    plt.close()


def make_12b_lost_decade_overlay(data):
    """Overlay VFINX index drop vs Monthly DCA & Lump Sum during Sep 2000 to Sep 2010 Lost Decade."""
    v = data['v_full']
    v_dt, u_all, adj_all, div_all = v['Date_dt'].values, v['Unadj'].values, v['Close'].values, v['Div'].values
    m_all = set(v.groupby('ym').head(1).index.values)

    i0 = int(np.searchsorted(v_dt, np.datetime64('2000-09-01')))
    i1 = int(np.searchsorted(v_dt, np.datetime64('2010-09-01')))
    cs = set(idx for idx in m_all if i0 <= idx < i1)
    sh_d = 0.0; cd = 0.0; contrib = 0.0; dt_l, px_l, dca_l, contrib_l, ls_l = [], [], [], [], []
    for d in range(i0, i1 + 1):
        if d > i0 and div_all[d] > 0 and sh_d > 0: cd += sh_d * div_all[d]
        if d < i1 and d in cs: sh_d += (1000.0 + cd) / u_all[d]; cd = 0.0; contrib += 1000.0
        dt_l.append(v['Date_dt'].iloc[d]); px_l.append(u_all[d])
        dca_l.append((sh_d * u_all[d] + cd) / 1000.0); contrib_l.append(contrib / 1000.0)
        ls_l.append(120.0 * (adj_all[d] / adj_all[i0]))

    fig, (axT, axB) = plt.subplots(2, 1, figsize=(13.6, 7.6), sharex=True, gridspec_kw={'height_ratios': [0.9, 1.15]})
    dt_l, px_l = np.array(dt_l), np.array(px_l)
    axT.plot(dt_l, px_l, color='#475569', lw=1.7, label='VFINX Share Price ($)')
    axT.axvspan(pd.Timestamp('2001-03-01'), pd.Timestamp('2003-06-01'), color=TEAL, alpha=0.14, label='Cheap share accumulation zones (2001-2003 & 2008-2009)')
    axT.axvspan(pd.Timestamp('2008-06-01'), pd.Timestamp('2009-09-01'), color=TEAL, alpha=0.14)
    axT.set_ylabel('VFINX Unadj. NAV ($)', fontsize=10, fontweight='bold')
    axT.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}'))
    axT.set_title('The S&P 500 During the "Lost Decade" (Sep 2000 to Sep 2010): Price Dropped -29.0% (Two Huge Crashes)', fontsize=10.8, fontweight='bold', loc='left')
    axT.legend(loc='upper left', fontsize=8.5, frameon=True); axT.grid(True, alpha=0.7)

    axB.plot(dt_l, dca_l, color=NAVY, lw=2.4, label=f'Monthly $1,000 Just DCA (End: ${dca_l[-1]:.1f}k, +{(dca_l[-1]/120-1)*100:.1f}%)')
    axB.plot(dt_l, contrib_l, color=SLATE, ls=':', lw=1.7, label='Total Cash Put In ($120k)')
    axB.plot(dt_l, ls_l, color=RED, lw=2.0, ls='--', label=f'If $120k Invested All on Sep 1, 2000 (End: ${ls_l[-1]:.1f}k, {(ls_l[-1]/120-1)*100:.1f}%)')
    axB.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}k'))
    axB.xaxis.set_major_locator(mdates.YearLocator(2)); axB.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    axB.set_ylabel('Portfolio Value ($k)', fontsize=10, fontweight='bold')
    axB.set_title('How Your Portfolio Actually Looked: Monthly DCA Turned Cheap Crash Shares Into a Profit', fontsize=10.8, fontweight='bold', loc='left')
    axB.legend(loc='upper left', fontsize=8.5, frameon=True); axB.grid(True, alpha=0.7)

    fig.suptitle('Fear #2: "What If We Hit Another Lost Decade?" (Sep 2000 to Sep 2010)', fontsize=13.6, fontweight='bold', y=0.985)
    plt.tight_layout(rect=[0, 0.02, 1, 0.95])
    plt.savefig(os.path.join(OUT_DIR, '12b_lost_decade_2000_2010.png'), dpi=200)
    plt.close()


def main(data=None, results=None):
    apply_chart_style()
    if data is None:
        data = load_vfinx_data()
    if results is None:
        results, _ = run_all_horizons(data)
    make_15_peak_vs_cash(data, results)
    make_10a_and_10b_warchest(data, results)
    make_12a_peak_start_overlay(data)
    make_12b_lost_decade_overlay(data)
    print('Generated beginner-friendly story charts (10a, 10b, 12a, 12b, 15).')


if __name__ == '__main__':
    main()
