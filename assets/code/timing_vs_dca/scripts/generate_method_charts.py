"""Generate 6 standalone toy-example methodology charts (05a1 to 05a6) in uniform visual style."""

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from matplotlib.patches import Patch

from common_vfinx import (
    OUT_DIR, NAVY, PURPLE, PINK, SKY, TEAL, RED, SLATE, AMBER,
    apply_chart_style,
)


def _style_standalone_walkthrough(
    ax, ax_c, x, cash_bars, bar_col, ymax_c, yticks_c,
    xticks_lbls, ylim_p, title, footer, fig, legend_handles, cash_unit='$k',
):
    """Apply consistent 05a1 styling across all 6 standalone trader walkthrough charts."""
    ax_c.set_ylim(0, ymax_c)
    ax_c.set_yticks(yticks_c)
    if cash_unit == '$':
        ax_c.yaxis.set_major_formatter(mtick.FuncFormatter(lambda v, p: f'${v:.0f}'))
        ax_c.set_ylabel('Cash Waiting Until Next Buy ($)', fontsize=9.8, fontweight='bold', color=bar_col)
    else:
        ax_c.yaxis.set_major_formatter(mtick.FuncFormatter(lambda v, p: f'${v:.0f}k'))
        ax_c.set_ylabel('Cash Waiting on Sidelines ($k)', fontsize=9.8, fontweight='bold', color=bar_col)

    ax.set_xticks(x)
    ax.set_xticklabels(xticks_lbls, fontsize=8.8, fontweight='bold')
    ax.set_xlim(x[0] - 0.58, x[-1] + 0.58)
    ax.set_ylim(*ylim_p)
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda v, p: f'${v:.0f}'))
    ax.set_ylabel('Share Price ($)', fontsize=10, fontweight='bold')
    ax.grid(True, alpha=0.7)
    ax.legend(handles=legend_handles, loc='upper left', fontsize=8.2, frameon=True, facecolor='white')
    ax.set_title(title, fontsize=12.3, fontweight='bold', pad=10)
    fig.text(0.01, 0.01, footer, fontsize=8.3, color=SLATE)
    plt.tight_layout(rect=[0, 0.035, 1, 0.98])


def make_05a1_time_traveller():
    """Strategy 1: True Time Traveller ($100 -> $80 -> $110 -> $125 -> $130 -> $120)."""
    months = np.arange(1, 7)
    prices = np.array([100.0, 80.0, 110.0, 125.0, 130.0, 120.0])
    cash_end = np.array([1.0, 0.0, 0.0, 1.0, 2.0, 0.0])
    actions = [
        ('hold', 0.0, 'Hold $1k\n($80 coming next)', (0, 24), (-0.16, -4.5)),
        ('buy',  2.0, 'BUY #1: $2k at $80\n(Exact dip bottom)', (0, -34), (0.16, -4.0)),
        ('buy',  1.0, 'BUY #2: $1k at $110\n(All future prices higher)', (0, -34), (-0.16, 4.0)),
        ('hold', 0.0, 'Hold $1k\n($120 coming in M6)', (0, 22), (0.16, -5.0)),
        ('hold', 0.0, 'Hold $2k\n(Still waiting for $120)', (-8, 20), (0.16, -4.8)),
        ('buy',  3.0, 'BUY #3: $3k at $120\n(Deploys hoarded cash)', (-14, -34), (0.17, 3.2)),
    ]

    fig, ax = plt.subplots(figsize=(13.6, 5.4))
    ax_c = ax.twinx()
    ax_c.bar(months, cash_end, width=0.42, color=PURPLE, alpha=0.18, edgecolor=PURPLE, lw=1.0, zorder=0)
    for m, c_k in zip(months, cash_end):
        if c_k > 0:
            ax_c.text(m, c_k + 0.08, f'${c_k:.0f}k cash\nwaiting', ha='center', va='bottom', fontsize=8.0, color=PURPLE, fontweight='bold')

    ax.plot(months, prices, color='#64748B', lw=2.3, zorder=2)
    for m, px, (act, amt, lbl, off, p_off) in zip(months, prices, actions):
        if act == 'buy':
            ax.scatter([m], [px], color=PURPLE, edgecolor='white', lw=1.6, s=90 + amt * 95, zorder=5)
            box_col, txt_col = '#F3E8FF', PURPLE
        else:
            ax.scatter([m], [px], color='white', edgecolor=PURPLE, lw=2.0, s=95, zorder=4)
            box_col, txt_col = '#F8FAFC', SLATE
        ax.annotate(lbl, xy=(m, px), xytext=off, textcoords='offset points', ha='center', va='center',
                    fontsize=8.3, fontweight='bold', color=txt_col,
                    bbox=dict(boxstyle='round,pad=0.25', facecolor=box_col, edgecolor=txt_col, alpha=0.95),
                    arrowprops=dict(arrowstyle='->', color=txt_col, lw=1.0), zorder=6)
        ax.text(m + p_off[0], px + p_off[1], f'${px:.0f}', ha='center', va='center', fontsize=8.4, color='#1F2937', fontweight='bold')

    handles = [
        plt.Line2D([0], [0], color='#64748B', lw=2.3, label='Share Price ($)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=PURPLE, markeredgecolor='white', markersize=10, label='Time Traveller BUY (size = cash deployed)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='white', markeredgecolor=PURPLE, markeredgewidth=2, markersize=8, label='Paycheck Held in Cash (cheaper day ahead)'),
        Patch(facecolor=PURPLE, alpha=0.18, edgecolor=PURPLE, label='Cash Waiting After Step ($k, right axis)'),
    ]
    _style_standalone_walkthrough(
        ax, ax_c, months, cash_end, PURPLE, 4.3, [0, 1, 2, 3],
        [f'Month {m}\n(+$1k)' for m in months], (54, 152),
        'Strategy 1 Walkthrough: True Time Traveller (Full Future Price Foresight)',
        'Toy example ($1,000/mo paycheck): Buys immediately when no future day is cheaper (M3 at $110); hoards cash only before dips (3 triggers shown).',
        fig, handles,
    )
    plt.savefig(os.path.join(OUT_DIR, '05a1_method_time_traveller.png'), dpi=200)
    plt.close()


def make_05a2_pro_trader():
    """Strategy 2: Professional Trader (>=5% exact bottoms) with 2 separate >=5% episodes and -5% reference levels."""
    x = np.arange(1, 8)
    prices = np.array([100.0, 96.0, 91.0, 105.0, 98.0, 84.0, 95.0])
    cash_end = np.array([1.0, 2.0, 0.0, 1.025, 2.025, 0.0, 1.0])
    lbls_x = ['M1 D1\n(+$1k)', 'M2 D1\n(+$1k)', 'M2 D12\nDrop #1 Bot', 'M3 D1\n(+$1k+$25 Div)', 'M4 D1\n(+$1k)', 'M5 D14\n(+$1k) Bot #2', 'M6 D1\n(+$1k)']
    actions = [
        ('hold', 0.0,   'Peak #1 ($100)\nHold $1k cash', (0, 24), (-0.17, -4.0)),
        ('hold', 0.0,   '-4.0% (<5% drop)\nHold $2k cash', (0, 24), (0.17, -3.5)),
        ('buy',  2.0,   'BUY #1: $2,000 at $91\n(Exact -9% bottom)', (0, -34), (0.18, -3.5)),
        ('hold', 0.0,   'New Peak #2 ($105)\nHold $1k + $25 div', (0, 22), (-0.18, 3.2)),
        ('hold', 0.0,   '-6.7% (past -5%!)\nSkips: knows $84 ahead', (0, 26), (0.19, -3.5)),
        ('buy',  3.025, 'BUY #2: $3,025 at $84\n(Exact -20% bottom)', (0, -32), (0.18, -3.5)),
        ('hold', 0.0,   'Rebound ($95)\nHolds $1k for next drop', (-12, 24), (-0.16, -4.0)),
    ]

    fig, ax = plt.subplots(figsize=(13.6, 5.4))
    ax_c = ax.twinx()
    ax_c.bar(x, cash_end, width=0.42, color=PINK, alpha=0.16, edgecolor=PINK, lw=1.0, zorder=0)
    for xi, c_k in zip(x, cash_end):
        if c_k > 0:
            txt_c = f'${c_k:.0f}k' if abs(c_k - round(c_k)) < 1e-6 else f'${c_k*1000:,.0f}'
            ax_c.text(xi, c_k * 0.45, f'{txt_c}\nwaiting', ha='center', va='center', fontsize=7.8, color=PINK, fontweight='bold')

    ax.hlines(95.0, 0.7, 3.3, colors=PINK, linestyles=':', lw=1.4, alpha=0.85)
    ax.hlines(99.75, 3.7, 6.4, colors=PINK, linestyles=':', lw=1.4, alpha=0.85)
    ax.text(1.55, 94.4, '-5% line ($95)', va='top', fontsize=7.6, color=PINK, style='italic', fontweight='bold')
    ax.text(5.55, 100.4, '-5% line ($99.75)', va='bottom', fontsize=7.6, color=PINK, style='italic', fontweight='bold')

    ax.plot(x, prices, color='#64748B', lw=2.3, zorder=2)
    for xi, px, (act, amt, lbl, off, p_off) in zip(x, prices, actions):
        if act == 'buy':
            ax.scatter([xi], [px], color=PINK, edgecolor='white', lw=1.6, s=90 + amt * 90, zorder=5)
            box_col, txt_col = '#FDF2F8', PINK
        else:
            ax.scatter([xi], [px], color='white', edgecolor=PINK, lw=2.0, s=95, zorder=4)
            box_col, txt_col = '#F8FAFC', SLATE
        ax.annotate(lbl, xy=(xi, px), xytext=off, textcoords='offset points', ha='center', va='center',
                    fontsize=8.1, fontweight='bold', color=txt_col,
                    bbox=dict(boxstyle='round,pad=0.24', facecolor=box_col, edgecolor=txt_col, alpha=0.95),
                    arrowprops=dict(arrowstyle='->', color=txt_col, lw=1.0), zorder=6)
        ax.text(xi + p_off[0], px + p_off[1], f'${px:.0f}', ha='center', va='center', fontsize=8.3, color='#1F2937', fontweight='bold')

    handles = [
        plt.Line2D([0], [0], color='#64748B', lw=2.3, label='Share Price ($)'),
        plt.Line2D([0], [0], color=PINK, ls=':', lw=1.5, label='-5% episode threshold (qualifies >=5% drops)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=PINK, markeredgecolor='white', markersize=10, label='Pro Trader BUY at exact bottom (all cash + div)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='white', markeredgecolor=PINK, markeredgewidth=2, markersize=8, label='Cash + Dividend Held Until Exact Bottom'),
        Patch(facecolor=PINK, alpha=0.16, edgecolor=PINK, label='Cash Waiting After Step ($k, right axis)'),
    ]
    _style_standalone_walkthrough(
        ax, ax_c, x, cash_end, PINK, 5.6, [0, 1, 2, 3],
        lbls_x, (64, 126),
        'Strategy 2 Walkthrough: Professional Trader (>=5% Exact Bottoms, Crystal Ball)',
        'Toy example ($1,000/mo + $25 div held in cash): Qualifies every >=5% drop and deploys all waiting cash on exact bottom days ($91 and $84).',
        fig, handles,
    )
    plt.savefig(os.path.join(OUT_DIR, '05a2_method_pro_trader.png'), dpi=200)
    plt.close()


def make_05a3_rule10():
    """Strategy 3: Rule-Based -10% Buyer showing 2 separate >=10% triggers + recovery back to cash."""
    x = np.arange(1, 9)
    prices = np.array([100.0, 95.0, 89.0, 82.0, 96.0, 100.0, 88.0, 97.0])
    cash_end = np.array([1.0, 2.0, 0.0, 0.0, 1.025, 2.025, 0.0, 1.0])
    lbls_x = ['M1 D1\n(+$1k)', 'M2 D1\n(+$1k)', 'M2 D10\nDip #1 (-11%)', 'M3 D1\n(+$1k)', 'M4 D1\n(+$1k+$25)', 'M5 D1\n(+$1k)', 'M5 D14\nDip #2 (-12%)', 'M6 D1\n(+$1k)']
    actions = [
        ('hold', 0.0,   'Hold $1k\n(Above -10%)', (0, 22), (-0.18, -3.5)),
        ('hold', 0.0,   '-5% (> -10%)\nHold $2k', (0, 23), (0.18, 2.8)),
        ('buy',  2.0,   'BUY #1: $2k at $89\n(1st day <= -10%)', (0, -32), (0.20, -2.5)),
        ('buy',  1.0,   'BUY $1k at $82\n(Still <= -10%: buys D1)', (0, -32), (-0.19, 3.0)),
        ('hold', 0.0,   'Recovered (-4%)\nHold $1k + $25 div', (0, 24), (-0.18, -3.5)),
        ('hold', 0.0,   'Back to $100\nHold $2,025 cash', (0, 23), (0.18, 2.8)),
        ('buy',  2.025, 'BUY #2: $2,025 at $88\n(2nd drop <= -10%)', (0, -32), (-0.19, -2.5)),
        ('hold', 0.0,   'Recovered (-3%)\nHold $1k again', (-12, 24), (0.18, -3.2)),
    ]

    fig, ax = plt.subplots(figsize=(13.6, 5.4))
    ax_c = ax.twinx()
    ax_c.bar(x, cash_end, width=0.42, color=SKY, alpha=0.16, edgecolor=SKY, lw=1.0, zorder=0)
    for xi, c_k in zip(x, cash_end):
        if c_k > 0:
            txt_c = f'${c_k:.0f}k' if abs(c_k - round(c_k)) < 1e-6 else f'${c_k*1000:,.0f}'
            ax_c.text(xi, c_k * 0.45, f'{txt_c}\nwaiting', ha='center', va='center', fontsize=7.6, color=SKY, fontweight='bold')

    ax.axhline(90.0, color=SKY, ls=':', lw=1.4, alpha=0.9)
    ax.axhspan(66, 90, color='#FEE2E2', alpha=0.18, zorder=0)
    ax.text(8.42, 90.4, '-10% trigger line ($90)', ha='right', va='bottom', fontsize=7.8, color=SKY, style='italic', fontweight='bold')

    ax.plot(x, prices, color='#64748B', lw=2.3, zorder=2)
    for xi, px, (act, amt, lbl, off, p_off) in zip(x, prices, actions):
        if act == 'buy':
            ax.scatter([xi], [px], color=SKY, edgecolor='white', lw=1.6, s=85 + amt * 90, zorder=5)
            box_col, txt_col = '#F0F9FF', SKY
        else:
            ax.scatter([xi], [px], color='white', edgecolor=SKY, lw=2.0, s=95, zorder=4)
            box_col, txt_col = '#F8FAFC', SLATE
        ax.annotate(lbl, xy=(xi, px), xytext=off, textcoords='offset points', ha='center', va='center',
                    fontsize=7.9, fontweight='bold', color=txt_col,
                    bbox=dict(boxstyle='round,pad=0.23', facecolor=box_col, edgecolor=txt_col, alpha=0.95),
                    arrowprops=dict(arrowstyle='->', color=txt_col, lw=1.0), zorder=6)
        ax.text(xi + p_off[0], px + p_off[1], f'${px:.0f}', ha='center', va='center', fontsize=8.2, color='#1F2937', fontweight='bold')

    handles = [
        plt.Line2D([0], [0], color='#64748B', lw=2.3, label='Share Price ($)'),
        plt.Line2D([0], [0], color=SKY, ls=':', lw=1.5, label='-10% trigger line ($90; pink zone = active buys)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=SKY, markeredgecolor='white', markersize=10, label='Rule -10% BUY (all cash + div on signal/D1)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='white', markeredgecolor=SKY, markeredgewidth=2, markersize=8, label='Cash Held (while market > -10%)'),
        Patch(facecolor=SKY, alpha=0.16, edgecolor=SKY, label='Cash Waiting After Step ($k, right axis)'),
    ]
    _style_standalone_walkthrough(
        ax, ax_c, x, cash_end, SKY, 5.8, [0, 1, 2, 3],
        lbls_x, (66, 123),
        'Strategy 3 Walkthrough: Rule-Based -10% Buyer (No Crystal Ball)',
        'Toy example ($1,000/mo + $25 div): Fires immediately at -10% ($89 & $88 = 2 triggers), buys M3 D1 while still <= -10%, and pauses once recovered.',
        fig, handles,
    )
    plt.savefig(os.path.join(OUT_DIR, '05a3_method_rule10.png'), dpi=200)
    plt.close()


def make_05a4_warchest():
    """Strategy 4: 80% DCA + 20% Warchest (-10% Dip) showing 2 separate warchest fires + $800 Day-1 DCA."""
    x = np.arange(1, 9)
    prices = np.array([100.0, 95.0, 89.0, 82.0, 96.0, 100.0, 88.0, 97.0])
    cash_end = np.array([200.0, 400.0, 0.0, 0.0, 225.0, 425.0, 0.0, 200.0])
    lbls_x = ['M1 D1\n(+$1k)', 'M2 D1\n(+$1k)', 'M2 D10\nDip #1 (-11%)', 'M3 D1\n(+$1k)', 'M4 D1\n(+$1k+$25)', 'M5 D1\n(+$1k)', 'M5 D14\nDip #2 (-12%)', 'M6 D1\n(+$1k)']
    steps = [
        ('dca',  0.0,   '$800 DCA\nPark $200 WC', (0, 22), (-0.18, -3.5)),
        ('dca',  0.0,   '$800 DCA\nWarchest -> $400', (0, 23), (0.18, 2.8)),
        ('fire', 400.0, 'FIRE #1: $400 WC\nat $89 (-11%)', (0, -32), (0.20, -2.5)),
        ('both', 200.0, '$800 DCA + $200 WC\nboth fire D1 ($0 left)', (0, -32), (-0.19, 3.0)),
        ('dca',  0.0,   '$800 DCA\nPark $200 + $25 div', (0, 24), (-0.18, -3.5)),
        ('dca',  0.0,   '$800 DCA\nWarchest -> $425', (0, 23), (0.18, 2.8)),
        ('fire', 425.0, 'FIRE #2: $425 WC\nat $88 (-12%)', (0, -32), (-0.19, -2.5)),
        ('dca',  0.0,   '$800 DCA\nRefills WC ($200)', (-12, 24), (0.18, -3.2)),
    ]

    fig, ax = plt.subplots(figsize=(13.6, 5.4))
    ax_c = ax.twinx()
    ax_c.bar(x, cash_end, width=0.42, color=TEAL, alpha=0.16, edgecolor=TEAL, lw=1.0, zorder=0)
    for xi, c_d in zip(x, cash_end):
        if c_d > 0:
            ax_c.text(xi, c_d * 0.45, f'${c_d:.0f}\nWC cash', ha='center', va='center', fontsize=7.6, color=TEAL, fontweight='bold')

    ax.axhline(90.0, color=TEAL, ls=':', lw=1.4, alpha=0.9)
    ax.axhspan(66, 90, color='#FEE2E2', alpha=0.18, zorder=0)
    ax.text(8.42, 90.4, '-10% trigger line ($90)', ha='right', va='bottom', fontsize=7.8, color=TEAL, style='italic', fontweight='bold')

    ax.plot(x, prices, color='#64748B', lw=2.3, zorder=2)
    for xi, px, (kind, amt, lbl, off, p_off) in zip(x, prices, steps):
        if kind == 'fire':
            ax.scatter([xi], [px], color=TEAL, edgecolor='white', lw=1.6, s=230, zorder=5)
            box_col, txt_col = '#ECFDF5', TEAL
        elif kind == 'both':
            ax.scatter([xi], [px], color=TEAL, edgecolor=NAVY, lw=2.2, s=165, zorder=5)
            box_col, txt_col = '#ECFDF5', TEAL
        else:
            ax.scatter([xi], [px], color=NAVY, edgecolor='white', lw=1.4, s=95, zorder=4)
            box_col, txt_col = '#EFF6FF', NAVY
        ax.annotate(lbl, xy=(xi, px), xytext=off, textcoords='offset points', ha='center', va='center',
                    fontsize=7.9, fontweight='bold', color=txt_col,
                    bbox=dict(boxstyle='round,pad=0.23', facecolor=box_col, edgecolor=txt_col, alpha=0.95),
                    arrowprops=dict(arrowstyle='->', color=txt_col, lw=1.0), zorder=6)
        ax.text(xi + p_off[0], px + p_off[1], f'${px:.0f}', ha='center', va='center', fontsize=8.2, color='#1F2937', fontweight='bold')

    handles = [
        plt.Line2D([0], [0], color='#64748B', lw=2.3, label='Share Price ($)'),
        plt.Line2D([0], [0], color=TEAL, ls=':', lw=1.5, label='-10% Warchest fire trigger ($90)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=NAVY, markeredgecolor='white', markersize=9, label='$800 Day-1 DCA Buy (+ parks $200 + div in WC)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=TEAL, markeredgecolor='white', markersize=11, label='Warchest FIRE (deploys all WC + div cash)'),
        Patch(facecolor=TEAL, alpha=0.16, edgecolor=TEAL, label='Warchest Cash Waiting After Step ($, right axis)'),
    ]
    _style_standalone_walkthrough(
        ax, ax_c, x, cash_end, TEAL, 1200.0, [0, 200, 400, 600],
        lbls_x, (66, 123),
        'Strategy 4 Walkthrough: 80% DCA + 20% Warchest (-10% Dip Trigger)',
        'Toy example ($1,000/mo + $25 div): Always buys $800 Day 1; empties accumulated Warchest + dividend cash at -10% ($89 & $88 = 2 lump fires).',
        fig, handles, cash_unit='$',
    )
    plt.savefig(os.path.join(OUT_DIR, '05a4_method_warchest.png'), dpi=200)
    plt.close()


def make_05a5_peak_buyer():
    """Strategy 5: Only Buys at the Peak (>=10% Exact Tops) in matching discrete 05a1 style."""
    x = np.arange(1, 8)
    prices = np.array([92.0, 100.0, 85.0, 95.0, 105.0, 112.0, 97.0])
    cash_end = np.array([1.0, 0.0, 1.0, 2.025, 3.025, 0.0, 1.0])
    lbls_x = ['M1 D1\n(+$1k)', 'M2 D10\nPeak #1 (+$1k)', 'M3 D1\n(+$1k)', 'M4 D1\n(+$1k+$25 Div)', 'M5 D1\n(+$1k)', 'M5 D15\nPeak #2', 'M6 D1\n(+$1k)']
    actions = [
        ('hold', 0.0,   'Hold $1k\n(Not a >=10% top)', (0, 23), (-0.17, -4.0)),
        ('buy',  2.0,   'BUY #1: $2k at $100\n(Exact top before -15% drop)', (0, 26), (-0.19, -3.5)),
        ('hold', 0.0,   'Crash Bottom ($85)\nSkips dip, holds $1k', (0, 24), (0.18, -3.5)),
        ('hold', 0.0,   'Hold $2k + $25 div\n(Waiting for next top)', (0, 24), (-0.18, -3.8)),
        ('hold', 0.0,   'Hold $3,025 cash\n(Higher peak coming)', (0, 24), (0.19, -3.5)),
        ('buy',  3.025, 'BUY #2: $3,025 at $112\n(Exact top before -13% drop)', (-10, 25), (0.20, -3.5)),
        ('hold', 0.0,   'Drops -13% ($97)\nHolds $1k waiting again', (-12, 24), (-0.18, -3.8)),
    ]

    fig, ax = plt.subplots(figsize=(13.6, 5.4))
    ax_c = ax.twinx()
    ax_c.bar(x, cash_end, width=0.42, color=RED, alpha=0.16, edgecolor=RED, lw=1.0, zorder=0)
    for xi, c_k in zip(x, cash_end):
        if c_k > 0:
            txt_c = f'${c_k:.0f}k' if abs(c_k - round(c_k)) < 1e-6 else f'${c_k*1000:,.0f}'
            ax_c.text(xi, c_k * 0.45, f'{txt_c}\nwaiting', ha='center', va='center', fontsize=7.8, color=RED, fontweight='bold')

    ax.plot(x, prices, color='#64748B', lw=2.3, zorder=2)
    for xi, px, (act, amt, lbl, off, p_off) in zip(x, prices, actions):
        if act == 'buy':
            ax.scatter([xi], [px], color=RED, edgecolor='white', lw=1.6, s=90 + amt * 90, zorder=5)
            box_col, txt_col = '#FEF2F2', RED
        else:
            ax.scatter([xi], [px], color='white', edgecolor=RED, lw=2.0, s=95, zorder=4)
            box_col, txt_col = '#F8FAFC', SLATE
        ax.annotate(lbl, xy=(xi, px), xytext=off, textcoords='offset points', ha='center', va='center',
                    fontsize=8.1, fontweight='bold', color=txt_col,
                    bbox=dict(boxstyle='round,pad=0.24', facecolor=box_col, edgecolor=txt_col, alpha=0.95),
                    arrowprops=dict(arrowstyle='->', color=txt_col, lw=1.0), zorder=6)
        ax.text(xi + p_off[0], px + p_off[1], f'${px:.0f}', ha='center', va='center', fontsize=8.3, color='#1F2937', fontweight='bold')

    handles = [
        plt.Line2D([0], [0], color='#64748B', lw=2.3, label='Share Price ($)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=RED, markeredgecolor='white', markersize=10, label='Peak Buyer BUY (all cash + div right before >=10% drop)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='white', markeredgecolor=RED, markeredgewidth=2, markersize=8, label='Paychecks + Dividends Held in Cash'),
        Patch(facecolor=RED, alpha=0.16, edgecolor=RED, label='Cash Waiting After Step ($k, right axis)'),
    ]
    _style_standalone_walkthrough(
        ax, ax_c, x, cash_end, RED, 7.2, [0, 1, 2, 3],
        lbls_x, (64, 138),
        'Strategy 5 Walkthrough: Only Buys at the Peak (>=10% Exact Tops)',
        'Toy example ($1,000/mo + $25 div held in cash): Hoards paychecks and dividends until the exact peak day before each >=10% crash (2 peak triggers).',
        fig, handles,
    )
    plt.savefig(os.path.join(OUT_DIR, '05a5_method_peak_buyer.png'), dpi=200)
    plt.close()


def make_05a6_just_dca():
    """Strategy 6: Just DCA showing Day-1 buys ONLY + dividends held in cash until next Month Day 1."""
    x = np.arange(1, 9)
    prices = np.array([100.0, 95.0, 89.0, 82.0, 96.0, 108.0, 112.0, 97.0])
    cash_end = np.array([0.0, 0.0, 18.0, 0.0, 0.0, 0.0, 28.0, 0.0])
    lbls_x = ['M1 D1\n(+$1k)', 'M2 D1\n(+$1k)', 'M2 D20\nEx-Div +$18', 'M3 D1\n(+$1k)', 'M4 D1\n(+$1k)', 'M5 D1\n(+$1k)', 'M5 D20\nEx-Div +$28', 'M6 D1\n(+$1k)']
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

    fig, ax = plt.subplots(figsize=(13.6, 5.4))
    ax_c = ax.twinx()
    ax_c.bar(x, cash_end, width=0.42, color=AMBER, alpha=0.22, edgecolor=AMBER, lw=1.0, zorder=0)
    for xi, c_d in zip(x, cash_end):
        if c_d > 0:
            ax_c.text(xi, c_d * 0.45, f'${c_d:.0f} div\nwaiting', ha='center', va='center', fontsize=8.0, color=AMBER, fontweight='bold')

    ax.plot(x, prices, color='#64748B', lw=2.3, zorder=2)
    for xi, px, (kind, amt, lbl, off, p_off) in zip(x, prices, steps):
        if kind == 'buy':
            ax.scatter([xi], [px], color=NAVY, edgecolor='white', lw=1.6, s=110 + (amt - 1000.0) * 1.5, zorder=5)
            box_col, txt_col = '#EFF6FF', NAVY
        else:
            ax.scatter([xi], [px], color='white', edgecolor=AMBER, marker='D', lw=2.0, s=85, zorder=5)
            box_col, txt_col = '#FFFBEB', AMBER
        ax.annotate(lbl, xy=(xi, px), xytext=off, textcoords='offset points', ha='center', va='center',
                    fontsize=7.9, fontweight='bold', color=txt_col,
                    bbox=dict(boxstyle='round,pad=0.23', facecolor=box_col, edgecolor=txt_col, alpha=0.95),
                    arrowprops=dict(arrowstyle='->', color=txt_col, lw=1.0), zorder=6)
        ax.text(xi + p_off[0], px + p_off[1], f'${px:.0f}', ha='center', va='center', fontsize=8.2, color='#1F2937', fontweight='bold')

    handles = [
        plt.Line2D([0], [0], color='#64748B', lw=2.3, label='Share Price ($)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=NAVY, markeredgecolor='white', markersize=10, label='Just DCA BUY (Day 1 only: $1,000 + accumulated div cash)'),
        plt.Line2D([0], [0], marker='D', color='w', markerfacecolor='white', markeredgecolor=AMBER, markeredgewidth=2, markersize=8, label='Intra-Month Ex-Div Payout (held in cash until Day 1)'),
        Patch(facecolor=AMBER, alpha=0.22, edgecolor=AMBER, label='Dividend Cash Waiting Until 1st of Month ($, right axis)'),
    ]
    _style_standalone_walkthrough(
        ax, ax_c, x, cash_end, AMBER, 105.0, [0, 20, 40, 60],
        lbls_x, (64, 138),
        'Strategy 6 Walkthrough: Just DCA (1st Trading Day Only + Dividend Cash Sweep)',
        'Toy example ($1,000/mo + 2 quarterly dividends): Ignores dips/peaks, holds dividends in cash, and sweeps all available cash into stocks on Day 1 monthly.',
        fig, handles, cash_unit='$',
    )
    plt.savefig(os.path.join(OUT_DIR, '05a6_method_just_dca.png'), dpi=200)
    plt.close()


def main():
    apply_chart_style()
    plt.rcParams['text.parse_math'] = False
    make_05a1_time_traveller()
    make_05a2_pro_trader()
    make_05a3_rule10()
    make_05a4_warchest()
    make_05a5_peak_buyer()
    make_05a6_just_dca()
    print('All 6 standalone methodology charts (05a1 to 05a6) generated successfully!')


if __name__ == '__main__':
    main()
