"""Generate split historical case-study charts (11a, 11b, 11c) showing growth + buys/idle cash."""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import matplotlib.dates as mdates
from matplotlib.gridspec import GridSpec

from common_vfinx import (
    OUT_DIR, NAVY, PINK, SKY, RED, SLATE,
    apply_chart_style, load_vfinx_data,
)

META = {
    'DCA':    (NAVY, 'Just DCA (Benchmark)',                  '-'),
    'Pro5':   (PINK, 'Professional Trader (>=5% Bottoms)',    '-'),
    'Rule10': (SKY,  'Rule-Based -10% Buyer (No Foresight)', '-.'),
    'Peak':   (RED,  'Only Buys at the Peak (>=10% Tops)',    '-'),
}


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
                    if kind == 'DCA':
                        sh += (sh * divs[d]) / unadj_c[d]
                    else:
                        cash += sh * divs[d]
            if d < i1 and d in cs:
                if kind == 'DCA':
                    buys.append((dates[d], 1000.0, unadj_c[d])); sh += 1000.0 / unadj_c[d]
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


def plot_split_case(data, ym_str, yrs, cr, kinds, fname, suptitle, subtitle_top):
    dt, px, K, res = trace_case(data, ym_str, yrs, cr, kinds)
    n_s = len(kinds)
    fig = plt.figure(figsize=(15.4 if n_s == 3 else 14.2, 8.6))
    gs = GridSpec(2, n_s, height_ratios=[1.12, 1.0], hspace=0.33, wspace=0.18 if n_s == 3 else 0.16)

    axT = fig.add_subplot(gs[0, :])
    for kind in kinds:
        col, lbl, ls = META[kind]
        axT.plot(dt, res[kind]['vals'], color=col, lw=2.3, ls=ls, label=f"{lbl} (End: ${res[kind]['end']:,.0f})")
    axT.plot(dt, np.linspace(1, K, len(dt)), color=SLATE, ls=':', lw=1.5, label=f'Total Cash Contributed (${K:,}k)')
    axT.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}k'))
    axT.xaxis.set_major_locator(mdates.YearLocator(2 if yrs >= 8 else 1)); axT.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    axT.set_ylabel('Portfolio Value ($k)', fontsize=10.2, fontweight='bold')
    axT.set_title(f'1) Portfolio Growth Over Time  |  {subtitle_top}', fontsize=11.4, fontweight='bold', loc='left', pad=6)
    axT.legend(loc='upper left', fontsize=8.8, frameon=True); axT.grid(True, alpha=0.7)

    px_min, px_max = px.min() * 0.84, px.max() * 1.14
    max_cash = max([res[k]['cash'].max() for k in kinds] + [10.0]) * 1.18
    for idx_k, kind in enumerate(kinds):
        ax = fig.add_subplot(gs[1, idx_k])
        col, lbl, _ = META[kind]
        buys, ch = res[kind]['buys'], res[kind]['cash']
        ax.plot(dt, px, color='#94A3B8', lw=1.35, zorder=1)
        ax_c = ax.twinx()
        ax_c.fill_between(dt, ch, 0, color=col, alpha=0.16, zorder=0); ax_c.set_ylim(0, max_cash)
        ax_c.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}k')); ax_c.tick_params(axis='y', labelsize=8.0, colors=SLATE)
        if idx_k < n_s - 1:
            ax_c.set_yticklabels([]); ax_c.tick_params(axis='y', length=0)
        else:
            ax_c.set_ylabel('Idle Cash Waiting ($k)', fontsize=8.6, color=SLATE)
        if buys:
            sizes = np.clip(np.array([b[1] for b in buys]) / (320.0 if K == 120 else 160.0), 16, 200)
            ax.scatter([b[0] for b in buys], [b[2] for b in buys], color=col, edgecolor='white', lw=0.65, s=sizes, alpha=0.92, zorder=4)
            if kind != 'DCA':
                placed_dts = []
                for b_dt, b_amt, b_px in sorted(buys, key=lambda x: x[1], reverse=True)[:3]:
                    near = any(abs((pd.Timestamp(b_dt) - pd.Timestamp(p)).days) < 180 for p in placed_dts)
                    if kind == 'Peak':
                        ox, oy = (0, 15)
                    elif b_amt >= 50000:
                        ox, oy = (-24, 15)
                    elif near:
                        ox, oy = (12, 16)
                    else:
                        ox, oy = (0, -19)
                    placed_dts.append(b_dt)
                    ax.annotate(f'${b_amt/1000:.0f}k', xy=(b_dt, b_px), xytext=(ox, oy), textcoords='offset points',
                                ha='center', fontsize=7.8, fontweight='bold', color=col,
                                bbox=dict(boxstyle='round,pad=0.10', facecolor='white', edgecolor='none', alpha=0.82),
                                arrowprops=dict(arrowstyle='-', color=col, lw=0.8))
        ax.set_ylim(px_min, px_max); ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}'))
        ax.xaxis.set_major_locator(mdates.YearLocator(2 if yrs >= 8 else 1)); ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
        if idx_k == 0: ax.set_ylabel('VFINX Unadj. NAV ($)', fontsize=9.6, fontweight='bold')
        else: ax.set_yticklabels([])
        ax.grid(True, alpha=0.7)
        ax.set_title(f"2) {lbl.split(' (')[0]}: {len(buys)} Buys", fontsize=10.4, fontweight='bold', loc='left', pad=5)
        ax.text(0.02, 0.87, f"Avg Idle Cash: ${res[kind]['avg_cash']:,.0f}\nEnd Cash: ${res[kind]['end_cash']:,.0f}",
                transform=ax.transAxes, fontsize=8.0, fontweight='bold', color=col,
                bbox=dict(boxstyle='round,pad=0.25', facecolor='white', edgecolor=col, alpha=0.92))

    fig.suptitle(suptitle, fontsize=13.6, fontweight='bold', y=0.975)
    fig.text(0.01, 0.01, f'Source: VFINX unadjusted NAV + dividends ({int(cr*100)}% cash yield). Dot size = dollars deployed per buy; shaded area = idle cash waiting.', fontsize=8.3, color=SLATE)
    fig.subplots_adjust(left=0.06, right=0.94, top=0.90, bottom=0.07)
    plt.savefig(os.path.join(OUT_DIR, fname), dpi=200)
    plt.close()


def main(data=None):
    apply_chart_style()
    if data is None:
        data = load_vfinx_data()
    plot_split_case(data, '1998-03', 5, 0.03, ['Peak', 'DCA'], '11a_case_study_1998_2003_peak_win.png',
                    'Case Study 1: Rare 5-Year Peak-Buyer Win (Mar 1998 to Mar 2003, $60k Put In, 3% Cash Yield)',
                    'After the 2000 top, Peak Buyer accidentally stayed in 3% cash while Just DCA kept buying down')
    plot_split_case(data, '1990-11', 10, 0.0, ['DCA', 'Pro5', 'Rule10'], '11b_case_study_1990_2000_bull_starves.png',
                    'Case Study 2: Bull Market Starves Crash Waiters (Nov 1990 to Nov 2000, $120k Put In, 0% Cash Yield)',
                    'Nearly 7 years without a -10% dip left Rule-Based -10% Buyer holding cash until Oct 1997')
    plot_split_case(data, '1999-04', 10, 0.0, ['Pro5', 'DCA', 'Rule10'], '11c_case_study_1999_2009_crash_decade.png',
                    'Case Study 3: Best Crash Decade Ever (Apr 1999 to Apr 2009, $120k Put In, 0% Cash Yield)',
                    'Crystal ball Pro Trader won by timing bottoms, yet realistic Rule-Based -10% STILL lost to Just DCA')
    print('Generated split case-study charts (11a, 11b, 11c).')


if __name__ == '__main__':
    main()
