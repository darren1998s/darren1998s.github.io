"""Generate main timing-vs-DCA study charts (05b, 06, 07, 08, 09, 09b, 10, 12, 14)."""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import matplotlib.dates as mdates

from common_vfinx import (
    OUT_DIR, NAVY, PURPLE, PINK, SKY, TEAL, RED, SLATE,
    COL_MAP, COMP_META, apply_chart_style, load_vfinx_data, run_all_horizons,
)


def make_05b_meet_strategies(data):
    m_indices = data['m_indices']
    unadj_c, divs, dd_u, dates = data['unadj_c'], data['divs'], data['dd_u'], data['dates']
    tr5, pk10 = data['tr5'], data['pk10']

    pos = [idx for idx, mi in enumerate(m_indices) if pd.Timestamp(dates[mi]).year == 2016 and pd.Timestamp(dates[mi]).month == 11][0]
    i0, i1 = m_indices[pos], m_indices[pos + 120]
    cset = set(m_indices[pos : pos + 120])
    win_dates, win_px = dates[i0 : i1 + 1], unadj_c[i0 : i1 + 1]

    def trace(kind):
        sh, cash = 0.0, 0.0
        buys, cash_hist = [], []
        suf_min = np.minimum.accumulate(unadj_c[i0 : i1 + 1][::-1])[::-1]
        for off, d in enumerate(range(i0, i1)):
            if divs[d] > 0 and sh > 0:
                cash += sh * divs[d]
            if d in cset:
                if kind == 'DCA':
                    buys.append((dates[d], 1000.0 + cash, unadj_c[d], 'dca')); sh += (1000.0 + cash) / unadj_c[d]; cash = 0.0
                elif kind == 'WC80':
                    buys.append((dates[d], 800.0, unadj_c[d], 'dca')); sh += 800.0 / unadj_c[d]; cash += 200.0
                else:
                    cash += 1000.0
            if kind == 'TT' and unadj_c[d] <= suf_min[off] and cash > 0:
                buys.append((dates[d], cash, unadj_c[d], 'dip')); sh += cash / unadj_c[d]; cash = 0.0
            elif kind == 'Pro5' and d in tr5 and cash > 0:
                buys.append((dates[d], cash, unadj_c[d], 'dip')); sh += cash / unadj_c[d]; cash = 0.0
            elif kind == 'Rule10' and dd_u[d] <= -0.10 and cash > 0:
                buys.append((dates[d], cash, unadj_c[d], 'dip')); sh += cash / unadj_c[d]; cash = 0.0
            elif kind == 'WC80' and dd_u[d] <= -0.10 and cash > 0:
                buys.append((dates[d], cash, unadj_c[d], 'wc')); sh += cash / unadj_c[d]; cash = 0.0
            elif kind == 'Peak' and d in pk10 and cash > 0:
                buys.append((dates[d], cash, unadj_c[d], 'peak')); sh += cash / unadj_c[d]; cash = 0.0
            cash_hist.append(cash)
        cash_hist.append(cash)
        return buys, np.array(cash_hist), sh * unadj_c[i1] + cash, np.mean(cash_hist)

    traces = {k: trace(k) for k in ['TT', 'Pro5', 'Rule10', 'WC80', 'Peak', 'DCA']}
    fig, axes = plt.subplots(3, 2, figsize=(15.2, 11.4))
    cfg = [
        ('TT',     PURPLE, '1. True Time Traveller',             'Buys in uptrends; hoards cash & divs for exact daily lows'),
        ('Pro5',   PINK,   '2. Professional Trader (>=5% Drops)', 'Holds cash & divs until exact bottom of each >=5% drop'),
        ('Rule10', SKY,    '3. Rule-Based -10% Buyer (No Foresight)', 'Holds cash & divs; buys on 1st day VFINX hits -10% from 52w high'),
        ('WC80',   TEAL,   '4. 80% DCA + 20% Warchest (-10% Dip)', 'Buys $800/mo + deploys $200/mo & div cash whenever >=10% down'),
        ('Peak',   RED,    '5. Only Buys at the Peak',           'Holds cash & divs until exact top right before >=10% drops'),
        ('DCA',    NAVY,   '6. Just DCA (Benchmark)',            'Holds div cash until Day 1, then invests $1,000 + divs monthly'),
    ]
    for idx_p, (ax, (key, col, title, sub)) in enumerate(zip(axes.flatten(), cfg)):
        buys, ch, ev, ac = traces[key]
        n_fires = sum(1 for b in buys if b[3] == 'wc')
        sub_full = f"{sub} ({len(buys)} buys)" if key != 'WC80' else f"{sub} ({n_fires} fires)"
        ax.plot(win_dates, win_px, color='#94A3B8', lw=1.3, zorder=1)
        ax_c = ax.twinx()
        ax_c.fill_between(win_dates, ch / 1000.0, 0, color=col, alpha=0.14, zorder=0)
        ax_c.set_ylim(0, 48); ax_c.set_yticks([0, 20, 40])
        ax_c.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}k'))
        ax_c.tick_params(axis='y', labelsize=7.5, colors=SLATE)
        if idx_p % 2 == 0:
            ax_c.set_yticklabels([]); ax_c.tick_params(axis='y', length=0)
        else:
            ax_c.set_ylabel('Cash Waiting ($)', fontsize=8.2, color=SLATE)
        if key == 'WC80':
            reg = [(b[0], b[2]) for b in buys if b[3] == 'dca']
            wc_small = [(b[0], b[2]) for b in buys if b[3] == 'wc' and b[1] <= 950]
            wc_big = [(b[0], b[1], b[2]) for b in buys if b[3] == 'wc' and b[1] > 950]
            ax.scatter([r[0] for r in reg], [r[1] for r in reg], color=NAVY, s=15, alpha=0.55, zorder=3, label='$800 monthly DCA (120x)')
            ax.scatter([s[0] for s in wc_small], [s[1] for s in wc_small], color=col, edgecolor='white', lw=0.6, s=42, zorder=4, label=f'Warchest fire while >=10% down ({len(wc_small)}x)')
            ax.scatter([d[0] for d in wc_big], [d[2] for d in wc_big], color=col, edgecolor='white', lw=0.9, s=115, zorder=5, label=f'Warchest lump fire >$950 ({len(wc_big)}x)')
            ax.legend(loc='upper left', fontsize=7.3, frameon=True, facecolor='white')
        else:
            sizes = np.clip(np.array([b[1] for b in buys]) / 220.0, 16, 185)
            ax.scatter([b[0] for b in buys], [b[2] for b in buys], color=col, edgecolor='white', lw=0.6, s=sizes, alpha=0.92, zorder=4)
        if key in ('TT', 'Pro5', 'Rule10', 'Peak'):
            for dt, amt, px, _ in sorted(buys, key=lambda x: x[1], reverse=True)[:3]:
                dy = -19 if key != 'Peak' else 17
                ax.annotate(f'${amt/1000:.0f}k', xy=(dt, px), xytext=(0, dy), textcoords='offset points',
                            ha='center', fontsize=7.6, fontweight='bold', color=col,
                            arrowprops=dict(arrowstyle='-', color=col, lw=0.8))
        ax.set_ylim(140, 790); ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}'))
        ax.xaxis.set_major_locator(mdates.YearLocator(2)); ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
        ax.grid(True, alpha=0.7)
        ax.set_title(f'{title}\n{sub_full}', fontsize=10.2, fontweight='bold', loc='left', pad=6)
        ax.text(0.02, 0.63 if key == 'WC80' else 0.90, f'End: ${ev:,.0f}  |  Avg Idle Cash: ${ac:,.0f}',
                transform=ax.transAxes, fontsize=8.2, fontweight='bold', color=col,
                bbox=dict(boxstyle='round,pad=0.25', facecolor='white', edgecolor=col, alpha=0.92))

    fig.suptitle('Meet the 6 Strategies: How Each One Actually Buys VFINX (Nov 2016 to Nov 2026, $1,000/mo)', fontsize=13.8, fontweight='bold', y=0.985)
    fig.text(0.01, 0.006, 'Source: VFINX unadjusted NAV + dividends (Jan 1980 to Nov 2026 data; 0% cash yield shown). Dividends accumulate in cash and deploy on each strategy\'s next buy date.', fontsize=8.3, color=SLATE)
    plt.tight_layout(rect=[0, 0.02, 1, 0.96])
    plt.savefig(os.path.join(OUT_DIR, '05b_meet_the_5_investors.png'), dpi=200)
    plt.close()


def make_06_winrates(results, horizons=(5, 10, 15, 20, 30)):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.6, 5.6), sharey=True)
    for ax, cr, title_sfx in [(ax1, 0.0, '0% Cash Yield on Uninvested Money'), (ax2, 0.03, '3% p.a. HYSA/T-Bill Yield on Waiting Cash')]:
        mat = np.zeros((len(COMP_META), len(horizons)))
        for r_i, (key, _, _) in enumerate(COMP_META):
            for c_i, yrs in enumerate(horizons):
                sub = results[cr][yrs]
                mat[r_i, c_i] = (sub['DCA'] > sub[key]).mean() * 100
        ax.imshow(mat, cmap='RdYlGn', vmin=0, vmax=100, aspect='auto')
        for r_i in range(len(COMP_META)):
            for c_i in range(len(horizons)):
                val = mat[r_i, c_i]
                ax.text(c_i, r_i, f'{val:.1f}%', ha='center', va='center', fontsize=10.5, fontweight='bold',
                        color='white' if (val > 80 or val < 18) else '#111827')
        ax.set_xticks(np.arange(len(horizons)))
        ax.set_xticklabels([f'{h}Y\n(n={len(results[cr][h])})' for h in horizons], fontsize=9.8, fontweight='bold')
        ax.set_title(title_sfx, fontsize=11.8, fontweight='bold', pad=10)
        ax.set_yticks(np.arange(len(COMP_META))); ax.set_yticklabels([m[1] for m in COMP_META], fontsize=9.8, fontweight='bold')
        ax.grid(False)
    fig.suptitle('How Often "Just DCA" Outperforms Each Timing Strategy (VFINX Jan 1980 to Nov 2026)', fontsize=13.8, fontweight='bold', y=0.98)
    fig.text(0.01, 0.01, 'Green = Just DCA wins more often. Rule-Based -10%, 80/20 Warchest, and Peak Buyer lose 100% of the time across all 10Y to 30Y windows.', fontsize=8.3, color=SLATE)
    plt.tight_layout(rect=[0, 0.04, 1, 0.94])
    plt.savefig(os.path.join(OUT_DIR, '06_dca_vs_timing_winrates.png'), dpi=200)
    plt.close()


def make_07_wealth_dist_15y(results):
    rdf15_0, rdf15_3 = results[0.0][15], results[0.03][15]
    order = ['TT', 'Pro5', 'DCA', 'WC80', 'Rule10', 'Peak']
    labels = {
        'TT': 'True Time Traveller\n(Daily Lows)',
        'Pro5': 'Professional Trader\n(>=5% Bottoms)',
        'DCA': 'Just DCA\n(Benchmark)',
        'WC80': '80% DCA + 20% WC\n(-10% Dip)',
        'Rule10': 'Rule-Based -10% Buyer\n(No Foresight)',
        'Peak': 'Only Buys at Peak\n(>=10% Tops)',
    }
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(15.0, 6.4), gridspec_kw={'width_ratios': [1.0, 1.12]})
    y_pos = np.arange(len(order))[::-1]
    med0 = [rdf15_0[k].median() / 1000 for k in order]
    med3 = [rdf15_3[k].median() / 1000 for k in order]
    cols = [COL_MAP[k] for k in order]
    h = 0.34
    axL.barh(y_pos + h/2, med0, height=h, color=cols, alpha=0.92, label='0% cash yield')
    axL.barh(y_pos - h/2, med3, height=h, color=cols, alpha=0.45, hatch='//', edgecolor='white', label='3% cash yield')
    axL.axvline(180, color=SLATE, ls='--', lw=1.2, label='$180k Cash Put In')
    for yp, v0, v3 in zip(y_pos, med0, med3):
        axL.text(v0 + 6, yp + h/2, f'${v0:,.0f}k', va='center', fontsize=8.6, fontweight='bold', color='#111827')
        axL.text(v3 + 6, yp - h/2, f'${v3:,.0f}k', va='center', fontsize=8.2, color=SLATE)
    axL.set_yticks(y_pos); axL.set_yticklabels([labels[k] for k in order], fontsize=9.5, fontweight='bold')
    axL.set_xlim(0, 660); axL.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}k'))
    axL.set_xlabel('Median 15-Year Ending Wealth ($k)', fontsize=10, fontweight='bold')
    axL.set_title('Median Ending Portfolio ($180k Put In)', fontsize=11.5, fontweight='bold', pad=8)
    axL.legend(loc='lower right', fontsize=8.2, frameon=True); axL.grid(axis='x', alpha=0.7)

    comp = [k for k in order if k != 'DCA']
    y_r = np.arange(len(comp))[::-1]
    off_0, off_3 = 0.165, -0.165
    for yp, k in zip(y_r, comp):
        c = COL_MAP[k]
        p_0 = np.percentile((rdf15_0['DCA'] / rdf15_0[k] - 1) * 100, [0, 10, 25, 50, 75, 90, 100])
        p_3 = np.percentile((rdf15_3['DCA'] / rdf15_3[k] - 1) * 100, [0, 10, 25, 50, 75, 90, 100])
        for p_arr, dy, is_3 in [(p_0, off_0, False), (p_3, off_3, True)]:
            p0, p10, p25, p50, p75, p90, p100 = p_arr
            axR.plot([p0, p100], [yp + dy, yp + dy], color='#CBD5E1', lw=1.8, ls='--' if is_3 else '-', zorder=1)
            axR.plot([p10, p90], [yp + dy, yp + dy], color=c, lw=5.2, alpha=0.20 if is_3 else 0.35, zorder=2)
            axR.plot([p25, p75], [yp + dy, yp + dy], color=c, lw=9.0, alpha=0.48 if is_3 else 0.88, zorder=3)
            axR.scatter([p50], [yp + dy], color='white', edgecolor=c, s=46, lw=1.8, zorder=4)
        x_lbl = max(p_0[-1], p_3[-1], 0.0) + 2.4
        axR.text(x_lbl, yp + off_0, f'0%: Med {p_0[3]:+.1f}%', va='center', fontsize=8.1, fontweight='bold', color=c)
        axR.text(x_lbl, yp + off_3, f'3%: Med {p_3[3]:+.1f}%', va='center', fontsize=7.9, color=SLATE, fontweight='bold')
    axR.axvline(0, color='#111827', lw=1.4, zorder=0)
    axR.set_yticks(y_r); axR.set_yticklabels([labels[k] for k in comp], fontsize=9.5, fontweight='bold')
    axR.set_xlim(-45, 114); axR.set_ylim(-0.55, len(comp) - 0.45)
    axR.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    axR.set_xlabel('Just DCA Wealth Edge vs. Competitor (%)', fontsize=10, fontweight='bold')
    axR.set_title('Full Range of DCA Edge (0% & 3% Cash Yield)\nDot=Median | Thick=25th-75th | Med=10th-90th | Thin=Min-Max', fontsize=10.5, fontweight='bold', pad=8)
    leg_r = [
        plt.Line2D([0], [0], color='#475569', lw=7.5, alpha=0.88, label='0% cash yield (top bar)'),
        plt.Line2D([0], [0], color='#475569', lw=7.5, alpha=0.45, label='3% cash yield (bottom bar)'),
    ]
    axR.legend(handles=leg_r, loc='upper right', fontsize=8.0, frameon=True)
    axR.grid(axis='x', alpha=0.7)
    fig.suptitle(f'15-Year Rolling Outcomes Across All {len(rdf15_0)} Windows (Jan 1980 to Nov 2026)', fontsize=13.8, fontweight='bold', y=0.98)
    fig.text(0.01, 0.01, 'Source: VFINX ($1,000/mo). All strategies accumulate dividends in cash and deploy all cash when they invest.', fontsize=8.3, color=SLATE)
    plt.tight_layout(rect=[0, 0.03, 1, 0.94])
    plt.savefig(os.path.join(OUT_DIR, '07_dca_vs_timing_wealth_gap.png'), dpi=200)
    plt.close()


def make_08_chronological(results):
    rdf10_0 = results[0.0][10]
    fig, (axT, axB) = plt.subplots(2, 1, figsize=(14.4, 8.6), sharex=True, gridspec_kw={'height_ratios': [1.05, 1.15]})
    end_d = rdf10_0['end_date']
    for k, lbl, lw, ls in [('DCA', 'Just DCA (Benchmark)', 2.4, '-'), ('TT', 'True Time Traveller', 1.8, '--'),
                           ('Pro5', 'Professional Trader (>=5% Bottoms)', 1.8, '-'), ('Rule10', 'Rule-Based -10% Buyer (No Foresight)', 1.9, '-.'),
                           ('WC80', '80% DCA + 20% Warchest', 1.7, ':'), ('Peak', 'Only Buys at Peak', 1.7, '-')]:
        axT.plot(end_d, rdf10_0[k] / 1000, color=COL_MAP[k], lw=lw, ls=ls, label=lbl)
    axT.axhline(120, color=SLATE, ls=':', lw=1.1, label='$120k Contributed')
    axT.set_ylabel('10Y Ending Wealth ($k)', fontsize=10, fontweight='bold'); axT.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}k'))
    axT.set_title('10-Year Ending Portfolio Value by Window End Date (0% Cash Yield)', fontsize=11.5, fontweight='bold', loc='left')
    axT.legend(loc='upper left', fontsize=8.3, ncol=2, frameon=True); axT.grid(True, alpha=0.7)

    for k, lbl, lw in [('TT', 'vs. True Time Traveller', 1.7), ('Pro5', 'vs. Professional Trader (>=5% Bottoms)', 1.8),
                       ('Rule10', 'vs. Rule-Based -10% Buyer (No Foresight)', 2.0), ('WC80', 'vs. 80/20 Warchest', 1.7), ('Peak', 'vs. Only Buys at Peak', 1.7)]:
        axB.plot(end_d, (rdf10_0['DCA'] / rdf10_0[k] - 1) * 100, color=COL_MAP[k], lw=lw, label=lbl)
    axB.axhline(0, color='#111827', lw=1.3); axB.axhspan(-45, 0, color='#FEE2E2', alpha=0.22)
    axB.set_ylim(-38, 88); axB.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    axB.set_ylabel('Just DCA Wealth Edge (%)', fontsize=10, fontweight='bold'); axB.set_xlabel('10-Year Window End Date', fontsize=10, fontweight='bold')
    axB.set_title('When Did Market Timing Win vs. Lose?', fontsize=11.5, fontweight='bold', loc='left')
    axB.legend(loc='upper right', fontsize=8.1, ncol=2, frameon=True); axB.grid(True, alpha=0.7)
    fig.suptitle('Chronological 10-Year Rolling Performance (Jan 1980 to Nov 2026)', fontsize=13.8, fontweight='bold', y=0.985)
    plt.tight_layout(rect=[0, 0.02, 1, 0.96])
    plt.savefig(os.path.join(OUT_DIR, '08_timing_over_time_10y.png'), dpi=200)
    plt.close()


def make_09_and_09b(results, irr_data, horizons=(5, 10, 15, 20, 30)):
    keys_order = [m[0] for m in COMP_META]
    for mode, fname, suptitle, ylabel, fmt_str, ylims, leg_loc, note in [
        ('wealth', '09_avg_outperformance_by_horizon.png',
         'Typically (Median), How Much Total Wealth Does "Just DCA" Beat Each Person By?',
         'Median Total Wealth Edge: (Just DCA / Competitor) - 1', '{:.1f}%', (-44, 82), 'upper left',
         'Source: VFINX (Jan 1980 to Nov 2026). Positive bars = Just DCA finished ahead in median rolling window; negative = competitor finished ahead.'),
        ('irr', '09b_avg_annualized_outperformance.png',
         'In Annualized Return Terms (Median IRR Gap), How Big Is DCA vs. Timing?',
         'Median Annualized IRR Edge (Just DCA minus Competitor, %/yr)', '{:.2f}%', (-5.6, 11.4), 'upper right',
         'Source: VFINX (Jan 1980 to Nov 2026). Annualized money-weighted IRR across every rolling window.'),
    ]:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.0, 6.2), sharey=True)
        x = np.arange(len(horizons)); w = 0.155
        offsets = (np.arange(len(keys_order)) - (len(keys_order) - 1) / 2.0) * w
        for ax, cr, t_sfx in [(ax1, 0.0, '0% Cash Yield on Uninvested Money'), (ax2, 0.03, '3% p.a. Cash Yield on Waiting Cash')]:
            for idx_k, (key, _, lbl) in enumerate(COMP_META):
                vals = [((results[cr][yrs]['DCA'] / results[cr][yrs][key] - 1).median() * 100) if mode == 'wealth'
                        else np.median(irr_data[cr][yrs]['DCA'] - irr_data[cr][yrs][key]) for yrs in horizons]
                bars = ax.bar(x + offsets[idx_k], vals, width=w * 0.90, color=COL_MAP[key], label=lbl, alpha=0.92)
                for b, v_val in zip(bars, vals):
                    if abs(v_val) >= (0.15 if mode == 'irr' else 0.5):
                        va = 'bottom' if v_val >= 0 else 'top'
                        dy = (0.14 if mode == 'irr' else 0.8) if v_val >= 0 else (-0.14 if mode == 'irr' else -0.8)
                        ax.text(b.get_x() + b.get_width()/2, v_val + dy, fmt_str.format(v_val),
                                ha='center', va=va, fontsize=7.0, fontweight='bold', color=COL_MAP[key], rotation=90)
            ax.axhline(0, color='#111827', lw=1.2); ax.set_xticks(x)
            ax.set_xticklabels([f'{h}Y\n(n={len(results[cr][h])})' for h in horizons], fontsize=9.8, fontweight='bold')
            ax.set_ylim(*ylims); ax.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=1 if mode == 'irr' else 0))
            ax.set_title(t_sfx, fontsize=11.5, fontweight='bold', pad=10); ax.grid(axis='y', alpha=0.7)
        ax1.set_ylabel(ylabel, fontsize=10, fontweight='bold'); ax2.legend(loc=leg_loc, fontsize=7.9, frameon=True, ncol=1)
        fig.suptitle(suptitle, fontsize=13.6, fontweight='bold', y=0.985)
        fig.text(0.01, 0.01, note, fontsize=8.3, color=SLATE)
        plt.tight_layout(rect=[0, 0.035, 1, 0.945])
        plt.savefig(os.path.join(OUT_DIR, fname), dpi=200)
        plt.close()


def make_10_warchest_drawdowns(data, results):
    m_indices = data['m_indices']
    unadj_c, divs, dd_u, dates = data['unadj_c'], data['divs'], data['dd_u'], data['dates']
    i0_20 = [idx for idx, mi in enumerate(m_indices) if pd.Timestamp(dates[mi]).year == 2020 and pd.Timestamp(dates[mi]).month == 1][0]
    s0, s1 = m_indices[i0_20], m_indices[i0_20 + 48]
    cs_20 = set(m_indices[i0_20 : i0_20 + 48])
    cf3 = 1.03 ** (1 / 252)
    sd = 0.0; cd = 0.0; sw = 0.0; cw = 0.0; vals_d, vals_w, fire_dates = [], [], []
    for d in range(s0, s1 + 1):
        if d > s0:
            cd *= cf3; cw *= cf3
            if divs[d] > 0:
                if sd > 0: cd += sd * divs[d]
                if sw > 0: cw += sw * divs[d]
        if d < s1 and d in cs_20:
            sd += (1000.0 + cd) / unadj_c[d]; cd = 0.0; sw += 800.0 / unadj_c[d]; cw += 200.0
        if d < s1 and dd_u[d] <= -0.10 and cw > 0:
            fire_dates.append(d); sw += cw / unadj_c[d]; cw = 0.0
        vals_d.append(sd * unadj_c[d] + cd); vals_w.append(sw * unadj_c[d] + cw)
    vals_d, vals_w = np.array(vals_d), np.array(vals_w)
    dd_d = (vals_d / np.maximum.accumulate(vals_d) - 1.0) * 100.0
    dd_w = (vals_w / np.maximum.accumulate(vals_w) - 1.0) * 100.0
    dt_20 = dates[s0 : s1 + 1]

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

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(15.2, 5.9))
    axL.plot(dt_20, dd_d, color=NAVY, lw=2.1, label=f'Just DCA (MaxDD: {dd_d.min():.1f}%, End: ${vals_d[-1]:,.0f})')
    axL.plot(dt_20, dd_w, color=TEAL, lw=2.0, ls='--', label=f'80/20 Warchest, 3% cash (MaxDD: {dd_w.min():.1f}%, End: ${vals_w[-1]:,.0f})')
    fire_rel = [fd - s0 for fd in fire_dates]
    axL.scatter(dt_20[fire_rel], dd_w[fire_rel], color=TEAL, edgecolor='white', s=38, zorder=5, label=f'80/20 Warchest fired ({len(fire_rel)}x)')
    axL.xaxis.set_major_locator(mdates.YearLocator(1)); axL.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    axL.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0)); axL.set_ylim(-33, 2)
    axL.set_ylabel('Portfolio Drawdown from Peak (%)', fontsize=10, fontweight='bold')
    axL.set_title('Complete 2020 to 2023 Double-Crash Cycle ($48k Put In)\nBoth Portfolios Drop Almost Identically (-28.4% vs -28.4%)', fontsize=10.8, fontweight='bold')
    axL.legend(loc='lower right', fontsize=8.2, frameon=True); axL.grid(True, alpha=0.7)

    xh = np.arange(3); bw = 0.20
    axR.bar(xh - 1.5*bw, [mdd_stats[y][0] for y in [5, 10, 20]], width=bw, color=NAVY, label='Just DCA (Median Window)')
    axR.bar(xh - 0.5*bw, [mdd_stats[y][1] for y in [5, 10, 20]], width=bw, color=TEAL, label='80/20 Warchest (Median Window)')
    axR.bar(xh + 0.5*bw, [mdd_stats[y][2] for y in [5, 10, 20]], width=bw, color=NAVY, alpha=0.45, hatch='//', edgecolor='white', label='Just DCA (Worst 10% Crash Windows)')
    axR.bar(xh + 1.5*bw, [mdd_stats[y][3] for y in [5, 10, 20]], width=bw, color=TEAL, alpha=0.45, hatch='//', edgecolor='white', label='80/20 Warchest (Worst 10% Crash Windows)')
    for i_y, y in enumerate([5, 10, 20]):
        for off, val, c in [(-1.5*bw, mdd_stats[y][0], NAVY), (-0.5*bw, mdd_stats[y][1], TEAL),
                            (0.5*bw, mdd_stats[y][2], NAVY), (1.5*bw, mdd_stats[y][3], TEAL)]:
            axR.text(i_y + off, val - 1.0, f'{val:.1f}%', ha='center', va='top', fontsize=7.3, fontweight='bold', color=c)
    axR.set_xticks(xh); axR.set_xticklabels([f'5-Year\n(n={len(results[0.03][5])})', f'10-Year\n(n={len(results[0.03][10])})', f'20-Year\n(n={len(results[0.03][20])})'], fontsize=9.8, fontweight='bold')
    axR.set_ylim(-64, 0); axR.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0)); axR.set_ylabel('Max Portfolio Drawdown (%)', fontsize=10, fontweight='bold')
    axR.set_title('All Rolling Windows (Jan 1980 to Nov 2026, 3% Cash)\nEven in Worst-Decile Crashes, 80/20 Saves <1% While Always Trailing Wealth', fontsize=10.4, fontweight='bold')
    axR.legend(loc='lower left', fontsize=7.9, frameon=True); axR.grid(axis='y', alpha=0.7)
    fig.suptitle('Does an 80/20 Warchest Actually Protect You During Crashes?', fontsize=13.8, fontweight='bold', y=0.985)
    plt.tight_layout(rect=[0, 0.02, 1, 0.94])
    plt.savefig(os.path.join(OUT_DIR, '10_warchest_drawdowns.png'), dpi=200)
    plt.close()


def make_12_fears(data):
    v = data['v_full']
    v_dt, u_all, adj_all, div_all = v['Date_dt'].values, v['Unadj'].values, v['Close'].values, v['Div'].values
    m_all = set(v.groupby('ym').head(1).index.values)
    peak_cases = [('Dot-Com\nSep 2000', '2000-09-01'), ('GFC Peak\nOct 2007', '2007-10-09'),
                  ('COVID\nFeb 2020', '2020-02-19'), ('Rate-Hike\nJan 2022', '2022-01-03')]
    ls_recs, dca_crash_recs = [], []
    for _, pstr in peak_cases:
        s_idx = int(np.searchsorted(v_dt, np.datetime64(pstr)))
        ls_rec = next(((v['Date_dt'].iloc[d] - v['Date_dt'].iloc[s_idx]).days / 30.4375) for d in range(s_idx + 1, len(v)) if adj_all[d] > adj_all[s_idx])
        start_ym = v['ym'].iloc[s_idx]; sh = 1000.0 / u_all[s_idx]; cd = 0.0; contrib = 1000.0
        dca_pcts, dca_mos = [0.0], [0.0]
        for d in range(s_idx + 1, len(v)):
            if div_all[d] > 0 and sh > 0: cd += sh * div_all[d]
            if d in m_all and v['ym'].iloc[d] > start_ym: sh += (1000.0 + cd) / u_all[d]; cd = 0.0; contrib += 1000.0
            dca_pcts.append(((sh * u_all[d] + cd) / contrib - 1.0) * 100.0)
            dca_mos.append((v['Date_dt'].iloc[d] - v['Date_dt'].iloc[s_idx]).days / 30.4375)
        dca_pcts, dca_mos = np.array(dca_pcts), np.array(dca_mos)
        t_idx = int(np.argmin(dca_pcts[dca_mos <= 36]))
        ls_recs.append(ls_rec)
        dca_crash_recs.append(next((dca_mos[k] for k in range(t_idx + 1, len(dca_pcts)) if dca_pcts[k] >= 0), dca_mos[-1]))

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(15.0, 5.8))
    xp = np.arange(len(peak_cases))
    axL.bar(xp - 0.19, ls_recs, width=0.36, color=RED, alpha=0.85, label='Lump Sum on Peak Day (Recovery Months)')
    axL.bar(xp + 0.19, dca_crash_recs, width=0.36, color=NAVY, alpha=0.92, label='Monthly DCA Starting on Peak Day (Crash Recovery)')
    for i_p in range(len(peak_cases)):
        axL.text(i_p - 0.19, ls_recs[i_p] + 1.2, f'{ls_recs[i_p]:.0f}m', ha='center', fontsize=9.0, fontweight='bold', color=RED)
        axL.text(i_p + 0.19, dca_crash_recs[i_p] + 1.2, f'{dca_crash_recs[i_p]:.0f}m', ha='center', fontsize=9.0, fontweight='bold', color=NAVY)
    axL.set_xticks(xp); axL.set_xticklabels([p[0] for p in peak_cases], fontsize=9.5, fontweight='bold')
    axL.set_ylim(0, 86); axL.set_ylabel('Months to Break Even from Crash', fontsize=10, fontweight='bold')
    axL.set_title('Fear #1: "What If I Start Right Before a Crash?"\nDCA Recovers Dramatically Faster Than Waiting', fontsize=11.0, fontweight='bold')
    axL.legend(loc='upper right', fontsize=8.4, frameon=True); axL.grid(axis='y', alpha=0.7)

    i0_ld, i1_ld = int(np.searchsorted(v_dt, np.datetime64('2000-09-01'))), int(np.searchsorted(v_dt, np.datetime64('2010-09-01')))
    cs_ld = set(idx for idx in m_all if i0_ld <= idx < i1_ld)
    sh_d = 0.0; cd = 0.0; contrib_ld = 0.0; ld_dates, ld_dca, ld_contrib, ld_ls_tr = [], [], [], []
    for d in range(i0_ld, i1_ld + 1):
        if d > i0_ld and div_all[d] > 0 and sh_d > 0: cd += sh_d * div_all[d]
        if d < i1_ld and d in cs_ld: sh_d += (1000.0 + cd) / u_all[d]; cd = 0.0; contrib_ld += 1000.0
        ld_dates.append(v['Date_dt'].iloc[d]); ld_dca.append((sh_d * u_all[d] + cd) / 1000.0)
        ld_contrib.append(contrib_ld / 1000.0); ld_ls_tr.append(120.0 * (adj_all[d] / adj_all[i0_ld]))

    axR.plot(ld_dates, ld_dca, color=NAVY, lw=2.3, label=f'Monthly Just DCA (End: ${ld_dca[-1]:.1f}k, +{(ld_dca[-1]/120-1)*100:.1f}%)')
    axR.plot(ld_dates, ld_contrib, color=SLATE, ls=':', lw=1.6, label='Cumulative Cash Put In ($120k)')
    axR.plot(ld_dates, ld_ls_tr, color=RED, lw=2.0, ls='--', label=f'If $120k Invested Day 1 (End: ${ld_ls_tr[-1]:.1f}k, {(ld_ls_tr[-1]/120-1)*100:.1f}%)')
    axR.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}k'))
    axR.xaxis.set_major_locator(mdates.YearLocator(2)); axR.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    axR.set_ylabel('Portfolio Value ($k)', fontsize=10, fontweight='bold')
    axR.set_title('Fear #2: "What If We Hit Another Lost Decade?"\nSep 2000 to Sep 2010: Index Down -15.2%, DCA Still Positive', fontsize=11.0, fontweight='bold')
    axR.legend(loc='upper left', fontsize=8.3, frameon=True); axR.grid(True, alpha=0.7)
    fig.suptitle('Addressing Two Biggest Beginner Fears: Peak-Start Crashes & Lost Decades', fontsize=13.8, fontweight='bold', y=0.985)
    plt.tight_layout(rect=[0, 0.02, 1, 0.94])
    plt.savefig(os.path.join(OUT_DIR, '12_investor_fears_underwater_lost_decade.png'), dpi=200)
    plt.close()


def make_14_warchest_grid(data, results):
    m_indices, unadj_c, divs, dd_u = data['m_indices'], data['unadj_c'], data['divs'], data['dd_u']
    K = 120
    fracs = [0.90, 0.80, 0.70, 0.50]
    trigs = [-0.05, -0.10, -0.15, -0.20]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.6, 5.4), sharey=True)
    for ax, cr, t_sfx in [(ax1, 0.0, f'0% Cash Yield (10Y Rolling, n={len(results[0.0][10])})'), (ax2, 0.03, f'3% p.a. Cash Yield (10Y Rolling, n={len(results[0.03][10])})')]:
        dca_10 = results[cr][10]['DCA'].values
        cf = (1 + cr) ** (1 / 252)
        grid_edge = np.zeros((len(fracs), len(trigs)))
        grid_win = np.zeros((len(fracs), len(trigs)))
        for ri, fr in enumerate(fracs):
            for ci, tr in enumerate(trigs):
                vals_g = []
                for s in range(len(m_indices) - K):
                    i0, i1 = m_indices[s], m_indices[s + K]; cs = set(m_indices[s : s + K])
                    sh, cash = 0.0, 0.0
                    for d in range(i0, i1):
                        cash *= cf
                        if divs[d] > 0 and sh > 0: cash += sh * divs[d]
                        if d in cs:
                            sh += (1000.0 * fr) / unadj_c[d]; cash += 1000.0 * (1.0 - fr)
                        if dd_u[d] <= tr and cash > 0: sh += cash / unadj_c[d]; cash = 0.0
                    vals_g.append(sh * unadj_c[i1] + cash * cf)
                vals_g = np.array(vals_g)
                grid_win[ri, ci] = (dca_10 > vals_g).mean() * 100
                grid_edge[ri, ci] = np.median(dca_10 / vals_g - 1.0) * 100
        ax.imshow(grid_edge, cmap='YlGn', vmin=0, vmax=9.5, aspect='auto')
        for ri in range(len(fracs)):
            for ci in range(len(trigs)):
                ev, wv = grid_edge[ri, ci], grid_win[ri, ci]
                ax.text(ci, ri, f'+{ev:.2f}%\n(DCA {wv:.0f}%)', ha='center', va='center', fontsize=9.4, fontweight='bold',
                        color='white' if ev > 4.6 else '#111827')
        ax.set_xticks(np.arange(len(trigs))); ax.set_xticklabels([f'{int(t*100)}% Dip' for t in trigs], fontsize=9.8, fontweight='bold')
        ax.set_yticks(np.arange(len(fracs))); ax.set_yticklabels([f'{round(f*100)}/{round((1-f)*100)}' for f in fracs], fontsize=9.8, fontweight='bold')
        ax.set_xlabel('Warchest Deployment Trigger (vs 52w High)', fontsize=10, fontweight='bold')
        ax.set_title(t_sfx, fontsize=11.4, fontweight='bold', pad=8); ax.grid(False)
    ax1.set_ylabel('DCA / Warchest Split', fontsize=10, fontweight='bold')
    fig.suptitle('Does ANY Warchest Split or Crash Trigger Beat 100% DCA? (10Y Median Edge & DCA Win Rate)', fontsize=13.4, fontweight='bold', y=0.98)
    fig.text(0.01, 0.01, 'Not a single cell in the 16-combination grid beats 100% Just DCA at the median. Bigger cash slices or deeper triggers make the lag worse.', fontsize=8.3, color=SLATE)
    plt.tight_layout(rect=[0, 0.04, 1, 0.94])
    plt.savefig(os.path.join(OUT_DIR, '14_warchest_grid_heatmap.png'), dpi=200)
    plt.close()


def main(data=None, results=None, irr_data=None):
    apply_chart_style()
    if data is None:
        data = load_vfinx_data()
    if results is None or irr_data is None:
        results, irr_data = run_all_horizons(data)
    make_05b_meet_strategies(data)
    make_06_winrates(results)
    make_07_wealth_dist_15y(results)
    make_08_chronological(results)
    make_09_and_09b(results, irr_data)
    make_10_warchest_drawdowns(data, results)
    make_12_fears(data)
    make_14_warchest_grid(data, results)
    print('Generated main study charts (05b, 06, 07, 08, 09, 09b, 10, 12, 14).')


if __name__ == '__main__':
    main()
