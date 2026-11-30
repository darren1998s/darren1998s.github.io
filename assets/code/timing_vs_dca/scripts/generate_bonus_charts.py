"""Generate Bonus Insight #1 chart (13_bonus_highs_and_droughts.png)."""

import os
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

from common_vfinx import (
    OUT_DIR, NAVY, SKY, AMBER, RED, TEAL,
    apply_chart_style, load_vfinx_data,
)


def main(data=None):
    apply_chart_style()
    if data is None:
        data = load_vfinx_data()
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

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(15.0, 5.8), gridspec_kw={'width_ratios': [1.0, 1.15]})
    cats = ['Within 5%\nof 52w High', '-5% to -10%\nPullback', '-10% to -20%\nCorrection', 'Deeper Than -20%\nBear Market']
    vals = [pct_near, pct_5_10, pct_10_20, pct_20p]
    bars = axL.bar(cats, vals, color=[NAVY, SKY, AMBER, RED], width=0.58)
    for b, val in zip(bars, vals):
        axL.text(b.get_x() + b.get_width()/2, val + 1.3, f'{val:.1f}%', ha='center', fontsize=10.5, fontweight='bold', color='#111827')
    axL.set_ylim(0, 82); axL.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    axL.set_ylabel('% of All Trading Days (1980 to 2026)', fontsize=10, fontweight='bold')
    axL.set_title(f'Where VFINX Spends Its Time\n{pct_near+pct_5_10:.1f}% of Days Are Above the -10% Trigger', fontsize=11.2, fontweight='bold')
    axL.grid(axis='y', alpha=0.7)

    y_d = list(range(len(top6)))[::-1]
    d_lbls = [f"{s.strftime('%b %Y')} to {e.strftime('%b %Y')}" for s, e, _ in top6]
    d_yrs = [yr for _, _, yr in top6]
    axR.barh(y_d, d_yrs, color=TEAL, height=0.56, alpha=0.9)
    for yp, yr in zip(y_d, d_yrs):
        axR.text(yr + 0.12, yp, f'{yr:.2f} yrs', va='center', fontsize=9.8, fontweight='bold', color=NAVY)
    axR.set_yticks(y_d); axR.set_yticklabels(d_lbls, fontsize=9.5, fontweight='bold')
    axR.set_xlim(0, 8.2); axR.set_xlabel('Consecutive Years Without a -10% Dip from 52w High', fontsize=10, fontweight='bold')
    axR.set_title('Longest Droughts Between -10% Dips\nCrash Waiters Often Sit Idle for Years', fontsize=11.2, fontweight='bold')
    axR.grid(axis='x', alpha=0.7)
    fig.suptitle('Bonus Insight #1: Why Cash Drag Hurts So Much (1980 to 2026)', fontsize=13.8, fontweight='bold', y=0.985)
    plt.tight_layout(rect=[0, 0.02, 1, 0.94])
    plt.savefig(os.path.join(OUT_DIR, '13_bonus_highs_and_droughts.png'), dpi=200)
    plt.close()
    print('Generated bonus chart (13).')


if __name__ == '__main__':
    main()
