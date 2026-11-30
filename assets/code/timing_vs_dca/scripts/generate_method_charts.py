"""Generate toy-example methodology charts (05a1, 05a2, 05a3) illustrating all 6 strategies."""

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from matplotlib.patches import Patch

from common_vfinx import (
    OUT_DIR, NAVY, PURPLE, PINK, SKY, TEAL, RED, SLATE, AMBER,
    apply_chart_style,
)


def make_05a1_time_traveller():
    """Toy 6-month walkthrough of True Time Traveller ($100 -> $80 -> $110 -> $125 -> $130 -> $120)."""
    months = np.arange(1, 7)
    prices = np.array([100.0, 80.0, 110.0, 125.0, 130.0, 120.0])
    cash_end = np.array([1.0, 0.0, 0.0, 1.0, 2.0, 0.0])
    actions = [
        ('hold', 0.0, 'Hold $1k\n($80 coming next)', (0, 24)),
        ('buy',  2.0, 'BUY $2k at $80\n(Exact dip bottom!)', (0, -34)),
        ('buy',  1.0, 'BUY $1k at $110\n(All future months higher)', (0, -34)),
        ('hold', 0.0, 'Hold $1k\n($120 coming in M6)', (0, 22)),
        ('hold', 0.0, 'Hold $2k\n(Still waiting for $120)', (-8, 20)),
        ('buy',  3.0, 'BUY $3k at $120\n(Deploys hoarded cash)', (-14, -34)),
    ]

    fig, ax = plt.subplots(figsize=(13.6, 5.4))

    ax_c = ax.twinx()
    ax_c.bar(months, cash_end, width=0.42, color=PURPLE, alpha=0.18, edgecolor=PURPLE, lw=1.0, zorder=0)
    for m, c_k in zip(months, cash_end):
        if c_k > 0:
            ax_c.text(m, c_k + 0.08, f'${c_k:.0f}k cash\nwaiting', ha='center', va='bottom', fontsize=8.0, color=PURPLE, fontweight='bold')
    ax_c.set_ylim(0, 4.3)
    ax_c.set_yticks([0, 1, 2, 3])
    ax_c.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}k'))
    ax_c.set_ylabel('Cash Waiting on Sidelines ($k)', fontsize=9.8, fontweight='bold', color=PURPLE)

    ax.plot(months, prices, color='#64748B', lw=2.3, zorder=2)
    for m, px, (act, amt, lbl, off) in zip(months, prices, actions):
        if act == 'buy':
            ax.scatter([m], [px], color=PURPLE, edgecolor='white', lw=1.6, s=90 + amt * 95, zorder=5)
            box_col, txt_col = '#F3E8FF', PURPLE
        else:
            ax.scatter([m], [px], color='white', edgecolor=PURPLE, lw=2.0, s=95, zorder=4)
            box_col, txt_col = '#F8FAFC', SLATE
        ax.annotate(
            lbl, xy=(m, px), xytext=off, textcoords='offset points',
            ha='center', va='center', fontsize=8.4, fontweight='bold', color=txt_col,
            bbox=dict(boxstyle='round,pad=0.25', facecolor=box_col, edgecolor=txt_col, alpha=0.95),
            arrowprops=dict(arrowstyle='->', color=txt_col, lw=1.0),
            zorder=6,
        )
        px_offs = {1: (-0.16, -4.5), 2: (0.16, -4.0), 3: (-0.16, 4.0), 4: (0.16, -5.0), 5: (0.16, -4.8), 6: (0.17, 3.2)}
        dx_p, dy_p = px_offs[m]
        ax.text(m + dx_p, px + dy_p, f'${px:.0f}', ha='center', va='center', fontsize=8.4, color='#1F2937', fontweight='bold')

    ax.set_xticks(months)
    ax.set_xticklabels([f'Month {m}\n(+$1k Paycheck)' for m in months], fontsize=9.3, fontweight='bold')
    ax.set_xlim(0.45, 6.55)
    ax.set_ylim(54, 152)
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}'))
    ax.set_ylabel('Share Price ($)', fontsize=10, fontweight='bold')
    ax.grid(True, alpha=0.7)

    handles = [
        plt.Line2D([0], [0], color='#64748B', lw=2.3, label='Share Price ($)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=PURPLE, markeredgecolor='white', markersize=10, label='Time Traveller BUY (size = cash deployed)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='white', markeredgecolor=PURPLE, markeredgewidth=2, markersize=8, label='Paycheck Held in Cash (cheaper day ahead)'),
        Patch(facecolor=PURPLE, alpha=0.18, edgecolor=PURPLE, label='Cash Waiting at Month-End ($k, right axis)'),
    ]
    ax.legend(handles=handles, loc='upper left', fontsize=8.4, frameon=True, facecolor='white')

    ax.set_title('Strategy 1 Walkthrough: How the True Time Traveller Operates Over 6 Months', fontsize=12.6, fontweight='bold', pad=10)
    fig.text(0.01, 0.01, 'Toy example ($1,000/mo paycheck): Buys immediately when no future day in the window is cheaper (Month 3 at $110); hoards cash whenever a dip lies ahead.', fontsize=8.4, color=SLATE)
    plt.tight_layout(rect=[0, 0.035, 1, 0.98])
    plt.savefig(os.path.join(OUT_DIR, '05a1_method_time_traveller.png'), dpi=200)
    plt.close()


def _build_crash_toy_series():
    """Create a 5-month daily toy crash path (20 trading days/month = 101 days) hitting -11% mid-M2 and -30% mid-M3."""
    anchors_x = [0, 10, 20, 29, 34, 40, 48, 54, 60, 70, 80, 90, 100]
    anchors_p = [100.0, 98.0, 96.0, 89.0, 85.0, 82.0, 75.0, 70.0, 84.0, 89.0, 94.0, 96.5, 98.0]
    days = np.arange(0, 101)
    px = np.interp(days, anchors_x, anchors_p)
    dd = px / 100.0 - 1.0
    paydays = [0, 20, 40, 60, 80]
    return days, px, dd, paydays


def make_05a2_dip_timers():
    """Compare Strategies 2, 3, and 4 on the exact same daily toy crash path (-11% mid-M2, -30% mid-M3)."""
    days, px, dd, paydays = _build_crash_toy_series()
    cset = set(paydays)
    trough_day = int(np.argmin(px))

    def sim_toy(mode):
        sh, cash = 0.0, 0.0
        buys, ch = [], []
        for d in days[:-1]:
            if d in cset:
                if mode == 'WC80':
                    buys.append((d, 800.0, px[d], 'dca'))
                    sh += 800.0 / px[d]
                    cash += 200.0
                else:
                    cash += 1000.0
            if mode == 'Pro5' and d == trough_day and cash > 0:
                buys.append((d, cash, px[d], 'dip')); sh += cash / px[d]; cash = 0.0
            elif mode == 'Rule10' and dd[d] <= -0.10 and cash > 0:
                buys.append((d, cash, px[d], 'dip')); sh += cash / px[d]; cash = 0.0
            elif mode == 'WC80' and dd[d] <= -0.10 and cash > 0:
                buys.append((d, cash, px[d], 'wc')); sh += cash / px[d]; cash = 0.0
            ch.append(cash)
        ch.append(cash)
        return buys, np.array(ch)

    fig, axes = plt.subplots(3, 1, figsize=(14.2, 9.2), sharex=True)
    cfgs = [
        ('Pro5',   PINK, '2. Professional Trader (>=5% Exact Bottoms, Crystal Ball)',
         'Skips the -11% day and keeps hoarding paychecks until the exact -30% crash bottom (Month 3, Day 15)'),
        ('Rule10', SKY,  '3. Rule-Based -10% Buyer (Real Life, Zero Foresight)',
         'Fires ALL cash the instant -10% hits (M2 Day 10 at $89), deploys M3 & M4 paychecks while still <= -10%, then holds cash once recovered'),
        ('WC80',   TEAL, '4. 80% DCA + 20% Warchest (-10% Dip Compromise)',
         'Always invests $800 on Day 1; empties the $400 warchest at -10% (M2 Day 10), leaving $0 shield left when prices hit $70'),
    ]

    for ax, (mode, col, title, sub) in zip(axes, cfgs):
        buys, ch = sim_toy(mode)
        ax.plot(days, px, color='#64748B', lw=2.0, zorder=2)
        ax.axhline(90.0, color='#94A3B8', ls=':', lw=1.2, zorder=1)
        ax.axhspan(65, 90, color='#FEE2E2', alpha=0.22, zorder=0)
        ax.text(99.2, 90.6, '-10% trigger level ($90)', ha='right', va='bottom', fontsize=7.8, color=SLATE, style='italic')

        ax_c = ax.twinx()
        ax_c.fill_between(days, ch / 1000.0, 0, color=col, alpha=0.16, zorder=0)
        ax_c.set_ylim(0, 3.8); ax_c.set_yticks([0, 1, 2, 3])
        ax_c.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}k'))
        ax_c.set_ylabel('Cash Waiting ($k)', fontsize=8.8, color=col)

        if mode == 'WC80':
            reg = [b for b in buys if b[3] == 'dca']
            wc = [b for b in buys if b[3] == 'wc']
            ax.scatter([b[0] for b in reg], [b[2] for b in reg], color=NAVY, s=42, alpha=0.75, zorder=4, label='$800 regular monthly DCA (5x)')
            ax.scatter([b[0] for b in wc], [b[2] for b in wc], color=col, edgecolor='white', lw=1.0,
                       s=[180 if b[1] > 250 else 85 for b in wc], zorder=5, label='Warchest firing while >=10% down')
            ax.legend(loc='upper right', fontsize=8.0, frameon=True, facecolor='white')
        else:
            sz = [70 + b[1] / 12.0 for b in buys]
            ax.scatter([b[0] for b in buys], [b[2] for b in buys], color=col, edgecolor='white', lw=1.2, s=sz, zorder=5)

        if mode == 'Pro5':
            ax.annotate('Skips -11% ($89)\nwaits for real bottom', xy=(29, 89), xytext=(22, 72.5),
                        ha='center', fontsize=8.2, color=SLATE, fontweight='bold',
                        bbox=dict(boxstyle='round,pad=0.2', facecolor='white', edgecolor='#CBD5E1'),
                        arrowprops=dict(arrowstyle='->', color=SLATE, lw=0.9))
            ax.annotate('BUY ALL $3,000\nat exact bottom ($70)', xy=(54, 70), xytext=(69, 71.5),
                        ha='center', fontsize=8.5, color=col, fontweight='bold',
                        bbox=dict(boxstyle='round,pad=0.22', facecolor='#FDF2F8', edgecolor=col),
                        arrowprops=dict(arrowstyle='->', color=col, lw=1.1))
            ax.text(85, 76, 'M5 ($94): Holds $2k\nfor next bottom', ha='center', fontsize=8.0, color=col, fontweight='bold')
        elif mode == 'Rule10':
            ax.annotate('1st day <= -10%:\nFIRES ALL $2,000 ($89)', xy=(29, 89), xytext=(14, 73),
                        ha='center', fontsize=8.3, color=col, fontweight='bold',
                        bbox=dict(boxstyle='round,pad=0.22', facecolor='#F0F9FF', edgecolor=col),
                        arrowprops=dict(arrowstyle='->', color=col, lw=1.1))
            ax.annotate('M3 ($82) still <= -10%:\n$1k paycheck buys Day 1', xy=(40, 82), xytext=(47, 99.5),
                        ha='center', fontsize=8.0, color=col, fontweight='bold',
                        bbox=dict(boxstyle='round,pad=0.2', facecolor='#F0F9FF', edgecolor=col),
                        arrowprops=dict(arrowstyle='->', color=col, lw=0.9))
            ax.annotate('M4 ($84) still <= -10%:\n$1k buys Day 1', xy=(60, 84), xytext=(69, 71.5),
                        ha='center', fontsize=8.0, color=col, fontweight='bold',
                        bbox=dict(boxstyle='round,pad=0.2', facecolor='#F0F9FF', edgecolor=col),
                        arrowprops=dict(arrowstyle='->', color=col, lw=0.9))
            ax.text(87, 76, 'M5 ($94 > $90):\nBack to holding $1k', ha='center', fontsize=8.0, color=col, fontweight='bold')
        else:
            ax.annotate('$400 warchest fires\nat -10% ($0 left!)', xy=(29, 89), xytext=(14, 73),
                        ha='center', fontsize=8.2, color=col, fontweight='bold',
                        bbox=dict(boxstyle='round,pad=0.22', facecolor='#ECFDF5', edgecolor=col),
                        arrowprops=dict(arrowstyle='->', color=col, lw=1.1))
            ax.annotate('M3 & M4: $800+$200\nfire on arrival ($0 shield)', xy=(40, 82), xytext=(51, 99.5),
                        ha='center', fontsize=8.0, color=col, fontweight='bold',
                        bbox=dict(boxstyle='round,pad=0.2', facecolor='#ECFDF5', edgecolor=col),
                        arrowprops=dict(arrowstyle='->', color=col, lw=0.9))
            ax.annotate('', xy=(60, 84), xytext=(54, 96.5),
                        arrowprops=dict(arrowstyle='->', color=col, lw=0.9))
            ax.text(85, 76, 'M5 ($94): $800 DCA\n+ $200 refills warchest', ha='center', fontsize=8.0, color=NAVY, fontweight='bold')

        ax.set_ylim(65, 108)
        ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}'))
        ax.set_ylabel('Price ($)', fontsize=9.5, fontweight='bold')
        ax.set_title(f'{title}\n{sub}', fontsize=10.3, fontweight='bold', loc='left', pad=5)
        ax.grid(True, alpha=0.7)

    axes[-1].set_xticks([0, 20, 29, 40, 54, 60, 80, 100])
    axes[-1].set_xticklabels([
        'M1 D1\n($100 Peak)', 'M2 D1\n($96, -4%)', 'M2 D10\n($89, -11%)',
        'M3 D1\n($82, -18%)', 'M3 D15\n($70 Bot)', 'M4 D1\n($84, -16%)',
        'M5 D1\n($94, -6%)', 'End\n($98)'
    ], fontsize=8.4, fontweight='bold')
    fig.suptitle('Strategies 2, 3, & 4 on the Exact Same Crash: Why Daily Data Matters (No Crystal Ball vs. Crystal Ball)', fontsize=13.0, fontweight='bold', y=0.985)
    fig.text(0.01, 0.008, 'Toy 5-month daily simulation ($1,000 paycheck every Month Day 1). Pink shading highlights days >=10% below the $100 high where Rules 3 and 4 deploy cash immediately.', fontsize=8.3, color=SLATE)
    plt.tight_layout(rect=[0, 0.025, 1, 0.96])
    plt.savefig(os.path.join(OUT_DIR, '05a2_method_dip_timers.png'), dpi=200)
    plt.close()


def make_05a3_peak_vs_dca():
    """Compare Strategy 5 (Only Buys at the Peak + cash dividends) vs Strategy 6 (Just DCA + DRIP) on a 6-month toy cycle."""
    anchors_x = [0, 20, 29, 40, 51, 57, 60, 80, 87, 100, 110]
    anchors_p = [92.0, 96.0, 100.0, 88.0, 85.0, 88.0, 95.0, 105.0, 110.0, 97.0, 99.0]
    days = np.arange(0, 111)
    px = np.interp(days, anchors_x, anchors_p)
    paydays = {0, 20, 40, 60, 80, 100}
    exdiv_day = 57
    peaks = {29, 87}

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(15.0, 5.5), sharey=True)

    # Panel L: Peak Buyer
    sh, cash = 0.0, 0.0
    buys_p, ch_p = [], []
    for d in days[:-1]:
        if d == exdiv_day:
            cash += 25.0
        if d in paydays:
            cash += 1000.0
        if d in peaks and cash > 0:
            buys_p.append((d, cash, px[d]))
            sh += cash / px[d]
            cash = 0.0
        ch_p.append(cash)
    ch_p.append(cash)
    ch_p = np.array(ch_p)

    axL.plot(days, px, color='#64748B', lw=2.0, zorder=2)
    axL_c = axL.twinx()
    axL_c.fill_between(days, ch_p / 1000.0, 0, color=RED, alpha=0.16, zorder=0)
    axL_c.set_ylim(0, 3.9); axL_c.set_yticks([0, 1, 2, 3])
    axL_c.set_yticklabels([]); axL_c.tick_params(axis='y', length=0)
    axL.scatter([b[0] for b in buys_p], [b[2] for b in buys_p], color=RED, edgecolor='white', lw=1.3, s=[140, 205], zorder=5)
    axL.scatter([exdiv_day], [px[exdiv_day]], color=AMBER, marker='D', s=65, zorder=5)
    axL.annotate('Exact Peak #1 ($100)\nBUYS $2,000 right\nbefore -15% drop', xy=(29, 100), xytext=(22, 111.5),
                 ha='center', fontsize=8.2, fontweight='bold', color=RED,
                 bbox=dict(boxstyle='round,pad=0.22', facecolor='#FEF2F2', edgecolor=RED),
                 arrowprops=dict(arrowstyle='->', color=RED, lw=1.0))
    axL.annotate('Ex-Div Day (+$25):\nDividend sits in CASH', xy=(57, 88), xytext=(45, 79.0),
                 ha='center', fontsize=8.0, fontweight='bold', color=AMBER,
                 bbox=dict(boxstyle='round,pad=0.2', facecolor='#FFFBEB', edgecolor=AMBER),
                 arrowprops=dict(arrowstyle='->', color=AMBER, lw=0.9))
    axL.annotate('Exact Peak #2 ($110)\nBUYS $3,025 right\nbefore -12% drop', xy=(87, 110), xytext=(86, 94.0),
                 ha='center', fontsize=8.2, fontweight='bold', color=RED,
                 bbox=dict(boxstyle='round,pad=0.22', facecolor='#FEF2F2', edgecolor=RED),
                 arrowprops=dict(arrowstyle='->', color=RED, lw=1.0))
    axL.text(101, 82.5, 'M6 ($97):\nHolds $1k cash', ha='center', fontsize=8.0, color=RED, fontweight='bold')
    axL.set_title('5. Only Buys at the Peak (>=10% Exact Tops)\nHoards paychecks & dividends, then buys ONLY on exact tops', fontsize=10.6, fontweight='bold', loc='left', pad=8)
    axL.set_ylabel('Share Price ($)', fontsize=10, fontweight='bold')
    axL.grid(True, alpha=0.7)

    # Panel R: Just DCA
    axR.plot(days, px, color='#64748B', lw=2.0, zorder=2)
    pd_list = sorted(paydays)
    axR.scatter(pd_list, [px[d] for d in pd_list], color=NAVY, edgecolor='white', lw=1.1, s=85, zorder=5, label='$1,000 buy on every Month Day 1 (6x)')
    axR.scatter([exdiv_day], [px[exdiv_day]], color=TEAL, marker='D', s=75, zorder=5, label='Ex-Div Day: +$25 reinvested immediately (DRIP)')
    axR.annotate('Buys automatically\nMonth 1..6 Day 1\n($0 cash ever held!)', xy=(20, 96), xytext=(22, 111.5),
                 ha='center', fontsize=8.3, fontweight='bold', color=NAVY,
                 bbox=dict(boxstyle='round,pad=0.22', facecolor='#EFF6FF', edgecolor=NAVY),
                 arrowprops=dict(arrowstyle='->', color=NAVY, lw=1.0))
    axR.annotate('Ex-Div Day (+$25):\nBuys shares on the spot!', xy=(57, 88), xytext=(55, 79.0),
                 ha='center', fontsize=8.1, fontweight='bold', color=TEAL,
                 bbox=dict(boxstyle='round,pad=0.2', facecolor='#ECFDF5', edgecolor=TEAL),
                 arrowprops=dict(arrowstyle='->', color=TEAL, lw=1.0))
    axR.annotate('Also buys the -12% dip\nin Month 6 ($97) calmly', xy=(100, 97), xytext=(89, 85.0),
                 ha='center', fontsize=8.1, fontweight='bold', color=NAVY,
                 bbox=dict(boxstyle='round,pad=0.2', facecolor='#EFF6FF', edgecolor=NAVY),
                 arrowprops=dict(arrowstyle='->', color=NAVY, lw=1.0))
    axR.legend(loc='upper right', fontsize=8.0, frameon=True, facecolor='white')
    axR.set_title('6. Just DCA (Zero-Effort Benchmark)\nIgnores charts completely: invests Day 1 every month + instant DRIP', fontsize=10.6, fontweight='bold', loc='left', pad=8)
    axR.grid(True, alpha=0.7)

    for ax in (axL, axR):
        ax.set_ylim(75, 118.5)
        ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'${x:.0f}'))
        ax.set_xticks([0, 20, 40, 60, 80, 100])
        ax.set_xticklabels(['M1 D1', 'M2 D1', 'M3 D1', 'M4 D1', 'M5 D1', 'M6 D1'], fontsize=8.8, fontweight='bold')

    fig.suptitle('Strategies 5 & 6 Walkthrough: Peak-Only Timing (Plus Cash Dividends) vs. Automated Just DCA', fontsize=13.2, fontweight='bold', y=0.985)
    fig.text(0.01, 0.01, 'Toy 6-month cycle ($1,000/mo paycheck + $25 quarterly dividend). Red shading on left shows idle cash waiting for tops; Just DCA holds $0 cash at all times.', fontsize=8.3, color=SLATE)
    plt.tight_layout(rect=[0, 0.03, 1, 0.94])
    plt.savefig(os.path.join(OUT_DIR, '05a3_method_peak_vs_dca.png'), dpi=200)
    plt.close()


def main():
    apply_chart_style()
    plt.rcParams['text.parse_math'] = False
    make_05a1_time_traveller()
    make_05a2_dip_timers()
    make_05a3_peak_vs_dca()
    print('Methodology example charts (05a1, 05a2, 05a3) generated successfully!')


if __name__ == '__main__':
    main()
