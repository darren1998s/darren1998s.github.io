"""Shared VFINX data loader, dividend unadjustment, and backtest helpers."""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE_DIR, 'charts')

NAVY = '#1B365D'
PURPLE = '#7C3AED'
PINK = '#DB2777'
SKY = '#0284C7'
TEAL = '#1B8A6B'
RED = '#D64541'
SLATE = '#64748B'
AMBER = '#D97706'

COL_MAP = {
    'TT': PURPLE,
    'Pro5': PINK,
    'Rule10': SKY,
    'WC80': TEAL,
    'Peak': RED,
    'DCA': NAVY,
}

COMP_META = [
    ('TT',     '1. True Time Traveller\n(Crystal Ball Daily Lows)', 'True Time Traveller (Daily Lows)'),
    ('Pro5',   '2. Professional Trader\n(>=5% Exact Bottoms)',      'Professional Trader (>=5% Bottoms)'),
    ('Rule10', '3. Rule-Based -10% Buyer\n(No Foresight)',         'Rule-Based -10% Buyer (No Foresight)'),
    ('WC80',   '4. 80% DCA + 20% Warchest\n(-10% Dip)',            '80% DCA + 20% Warchest (-10% Dip)'),
    ('Peak',   '5. Only Buys at the Peak\n(>=10% Exact Tops)',     'Only Buys at the Peak (>=10% Tops)'),
]


def apply_chart_style():
    """Apply uniform Matplotlib typography and grid styling across all charts."""
    os.makedirs(OUT_DIR, exist_ok=True)
    plt.rcParams.update({
        'figure.facecolor': '#FFFFFF',
        'axes.facecolor': '#FAFAFA',
        'axes.edgecolor': '#CCCCCC',
        'axes.linewidth': 0.8,
        'grid.color': '#E5E5E5',
        'grid.linestyle': '--',
        'grid.linewidth': 0.7,
        'font.family': 'sans-serif',
        'font.sans-serif': ['Segoe UI', 'DejaVu Sans', 'Arial'],
        'text.color': '#1F2937',
        'text.parse_math': False,
        'axes.labelcolor': '#1F2937',
        'xtick.color': '#374151',
        'ytick.color': '#374151',
    })


def get_episodes(px, dates, thresh):
    """Find peak and exact trough indices for all >=thresh peak-to-trough drops."""
    peaks, troughs, eps = set(), set(), []
    n = len(px)
    i = 0
    while i < n:
        pk_idx = i
        j = i + 1
        in_dd = False
        tr_idx = i
        min_dd = 0.0
        while j < n:
            if px[j] >= px[pk_idx]:
                if in_dd:
                    peaks.add(pk_idx)
                    troughs.add(tr_idx)
                    eps.append((dates[pk_idx], dates[tr_idx], min_dd * 100.0))
                    break
                pk_idx = j
            else:
                dd = px[j] / px[pk_idx] - 1.0
                if dd <= min_dd:
                    min_dd = dd
                    tr_idx = j
                if dd <= -thresh:
                    in_dd = True
            j += 1
        if j == n and in_dd:
            peaks.add(pk_idx)
            troughs.add(tr_idx)
            eps.append((dates[pk_idx], dates[tr_idx], min_dd * 100.0))
        i = j if j > i else i + 1
    return peaks, troughs, eps


def load_vfinx_data(start_date='1980-01-01', end_cm_date='2026-11-30'):
    """Load VFINX prices + dividends, reconstruct exact unadjusted NAV, and extract episodes."""
    sp = pd.read_csv(os.path.join(BASE_DIR, 'stock prices.csv'))
    dv = pd.read_csv(os.path.join(BASE_DIR, 'VFINX dividend.csv'))
    v = sp[sp['Ticker'] == 'VFINX'].dropna(subset=['Close']).sort_values('Date').reset_index(drop=True)
    dv['d'] = dv['Date'].str.slice(0, 10)
    div_map = dv.groupby('d')['Dividends'].sum().to_dict()

    adj = v['Close'].values
    dates_str = v['Date'].values
    unadj = adj.copy()
    cum_f = 1.0
    for t in range(len(adj) - 1, 0, -1):
        unadj[t] = adj[t] / cum_f
        if dates_str[t] in div_map:
            div_amt = div_map[dates_str[t]]
            p_prev = (adj[t - 1] / cum_f) + div_amt
            cum_f *= (p_prev - div_amt) / p_prev
    unadj[0] = adj[0] / cum_f

    v['Unadj'] = unadj
    v['Div'] = [div_map.get(d, 0.0) for d in dates_str]
    v['Date_dt'] = pd.to_datetime(v['Date'])
    v['h52w_u'] = v['Unadj'].rolling(252, min_periods=1).max()
    v['dd_52w_u'] = v['Unadj'] / v['h52w_u'] - 1.0
    v['ym'] = v['Date_dt'].dt.to_period('M')

    v_cm = v[(v['Date_dt'] >= start_date) & (v['Date_dt'] <= end_cm_date)].copy().reset_index(drop=True)
    m_indices = np.sort(v_cm.groupby('ym').head(1).index.values)

    unadj_c = v_cm['Unadj'].values
    dates = v_cm['Date_dt'].values
    pk10, tr10, eps10 = get_episodes(unadj_c, dates, 0.10)
    pk5, tr5, eps5 = get_episodes(unadj_c, dates, 0.05)

    return {
        'v_full': v,
        'v_cm': v_cm,
        'm_indices': m_indices,
        'unadj_c': unadj_c,
        'adj_c': v_cm['Close'].values,
        'divs': v_cm['Div'].values,
        'dd_u': v_cm['dd_52w_u'].values,
        'dates': dates,
        'pk10': pk10,
        'tr10': tr10,
        'eps10': eps10,
        'pk5': pk5,
        'tr5': tr5,
        'eps5': eps5,
    }


def solve_irr(end_val, K, monthly_contrib=1000.0):
    """Solve annualized money-weighted IRR (%) for K monthly deposits ending at end_val."""
    target = end_val / monthly_contrib
    lo, hi = -0.15, 0.15
    exps = np.arange(K, 0, -1, dtype=float)
    for _ in range(45):
        mid = 0.5 * (lo + hi)
        if np.sum((1.0 + mid) ** exps) < target:
            lo = mid
        else:
            hi = mid
    return ((1.0 + 0.5 * (lo + hi)) ** 12 - 1.0) * 100.0


def run_window(data, s, yrs, cash_rate):
    """Simulate all 6 strategies over a single rolling window starting at monthly index s."""
    m_indices = data['m_indices']
    unadj_c = data['unadj_c']
    divs = data['divs']
    dd_u = data['dd_u']
    dates = data['dates']
    tr5, pk10 = data['tr5'], data['pk10']

    K = yrs * 12
    i0, i1 = m_indices[s], m_indices[s + K]
    cset = set(m_indices[s : s + K])
    daily_cf = (1.0 + cash_rate) ** (1.0 / 252.0)
    contrib = 1000.0

    # Just DCA: accumulate dividends in cash and deploy all available cash on 1st trading day of month
    sh_d, cash_d = 0.0, 0.0
    for d in range(i0, i1):
        cash_d *= daily_cf
        if divs[d] > 0 and sh_d > 0:
            cash_d += sh_d * divs[d]
        if d in cset:
            sh_d += (contrib + cash_d) / unadj_c[d]
            cash_d = 0.0
    dca_val = sh_d * unadj_c[i1] + cash_d * daily_cf

    # True Time Traveller: future minimum remaining close inside [i0, i1]
    win_u = unadj_c[i0 : i1 + 1]
    suf_min = np.minimum.accumulate(win_u[::-1])[::-1]
    sh_tt, cash_tt = 0.0, 0.0
    for off, d in enumerate(range(i0, i1)):
        cash_tt *= daily_cf
        if divs[d] > 0 and sh_tt > 0:
            cash_tt += sh_tt * divs[d]
        if d in cset:
            cash_tt += contrib
        if unadj_c[d] <= suf_min[off] and cash_tt > 0:
            sh_tt += cash_tt / unadj_c[d]
            cash_tt = 0.0
    tt_val = sh_tt * unadj_c[i1] + cash_tt * daily_cf

    def run_strat(trig_fn, dca_frac=0.0):
        sh, cash = 0.0, 0.0
        for d in range(i0, i1):
            cash *= daily_cf
            if divs[d] > 0 and sh > 0:
                cash += sh * divs[d]
            if d in cset:
                if dca_frac > 0:
                    sh += (contrib * dca_frac) / unadj_c[d]
                cash += contrib * (1.0 - dca_frac)
            if trig_fn(d) and cash > 0:
                sh += cash / unadj_c[d]
                cash = 0.0
        return sh * unadj_c[i1] + cash * daily_cf, cash

    p5_v, _ = run_strat(lambda d: d in tr5, 0.0)
    r10_v, r10_c = run_strat(lambda d: dd_u[d] <= -0.10, 0.0)
    w80_v, w80_c = run_strat(lambda d: dd_u[d] <= -0.10, 0.80)
    pk_v, pk_c = run_strat(lambda d: d in pk10, 0.0)

    return {
        'start_date': pd.Timestamp(dates[i0]),
        'end_date': pd.Timestamp(dates[i1]),
        'DCA': dca_val,
        'TT': tt_val,
        'Pro5': p5_v,
        'Rule10': r10_v,
        'WC80': w80_v,
        'Peak': pk_v,
        'r10_endc': r10_c,
        'w80_endc': w80_c,
        'pk_endc': pk_c,
    }


def run_all_horizons(data, horizons=(5, 10, 15, 20, 30), cash_rates=(0.0, 0.03)):
    """Run rolling-window simulations and IRR calculations across horizons and cash yields."""
    results = {cr: {} for cr in cash_rates}
    irr_data = {cr: {} for cr in cash_rates}
    m_indices = data['m_indices']
    for cr in cash_rates:
        for yrs in horizons:
            K = yrs * 12
            rdf = pd.DataFrame([run_window(data, s, yrs, cr) for s in range(len(m_indices) - K)])
            results[cr][yrs] = rdf
            dca_irrs = np.array([solve_irr(x, K) for x in rdf['DCA']])
            irr_dict = {'DCA': dca_irrs}
            for k, _, _ in COMP_META:
                irr_dict[k] = np.array([solve_irr(x, K) for x in rdf[k]])
            irr_data[cr][yrs] = irr_dict
    return results, irr_data
