---
title: "S&P 500 Top-N Winner-Picking Backtest (1990–2024)"
sort: 1
collapse_code: true
---

# Backtesting Only Buying the S&P 500's Biggest Companies (1990–2024)

**Author:** [Darren Teo](https://www.linkedin.com/in/darren-teo-3125871a1/) · **Original Thread:** [r/singaporefi (525 upvotes, Nov 2025)](https://www.reddit.com/r/singaporefi/comments/1on7thd/i_backtested_only_buying_the_sp500s_biggest/)

## Executive Summary

Can a simple point-in-time rule ("every January, buy only the **Top $$N$$ largest S&P 500 companies** by market cap from the prior year-end") beat the full S&P 500? Extending the original 1990–2024 backtest to include **Total Return (`^SP500TR`)** and **Singapore dividend withholding tax (WHT)** friction shows that **Top 2 (`12.81%` CAGR, `$678k`)** and **Top 4 (`11.99%` CAGR, `$526k`, Sharpe `0.46`)** beat the benchmark in cumulative return, but at dramatically higher drawdown risk (`-65.9%` to `-78.9%`) and zero free lunch on risk-adjusted return.

---

## Methodology (Zero Look-Ahead Bias)

On the first trading day of each year from 1990 to 2024, the strategy liquidates prior holdings and splits 100% of capital equally across the **Top $$N$$** S&P 500 stocks ($$N \in \{1, 2, 3, 4\}$$) ranked by prior year-end market cap ([finhacker.cz](https://www.finhacker.cz/top-20-sp-500-companies-by-market-cap)). All total-return adjusted Yahoo Finance series are compared directly against both the **S&P 500 Total Return (`^SP500TR`)** and **S&P 500 Price Index (`^GSPC`)**.

```python
import yfinance as yf
import pandas as pd
import numpy as np

# Point-in-time annual rotation template for Top N holdings
def run_top_n_backtest(adj_prices: pd.DataFrame, rankings_by_year: dict, top_n: int):
    """Equal-weight annual rebalance on first trading day of each year."""
    daily_rets = adj_prices.pct_change().fillna(0.0)
    port_rets = []
    for yr, tickers in sorted(rankings_by_year.items()):
        yr_slice = daily_rets[daily_rets.index.year == yr][tickers[:top_n]]
        # Equal-weight at start of year, drift intra-year
        cum = (1.0 + yr_slice).cumprod()
        port_val = cum.mean(axis=1)
        port_rets.append(port_val.pct_change().fillna(port_val.iloc[0] - 1.0))
    full_rets = pd.concat(port_rets)
    equity = 10_000.0 * (1.0 + full_rets).cumprod()
    return equity, full_rets
```

---

## Equity Curves & Performance Breakdown (1990–2024)

![Growth of $10,000 buying Top 1-4 S&P 500 companies vs Total Return and Price benchmarks](/assets/images/reddit_analysis/equity_curves_combined.png)

| Metric (Total Return) | S&P 500 Price (`^GSPC`) | S&P 500 TR (`^SP500TR`) | Top 1 | **Top 2** | Top 3 | **Top 4** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Terminal Value ($10k)** | $164k | $334k | $472k | **$678k** | $425k | $526k |
| **35-Year CAGR** | 8.31% | 10.55% | 11.64% | **12.81%** | 11.31% | 11.99% |
| **Annualized Volatility** | ~18.0% | ~18.0% | 27.88% | 24.39% | 22.89% | ~22.0% |
| **Sharpe Ratio** *(rf = 2%)* | 0.35 | **0.47** | 0.35 | 0.44 | 0.41 | **0.46** |
| **Max Drawdown** | -56.78% | **-55.3%** | -78.9% | -72.9% | -70.6% | -65.9% |
| **SG Net Proxy CAGR** *(WHT + Costs)* | N/A | 10.14% | 10.83% | **12.13%** | 10.63% | 11.35% |

**Top 2** posted the highest terminal wealth (**`$678k`**, `12.81%` CAGR) and beat `^SP500TR` in **22 of 35 years (`62.9%`)**. Meanwhile, **Top 4** achieved the best risk-adjusted Sharpe (**`0.46`**) among concentrated portfolios, though it still sits slightly below the full **S&P 500 Total Return (`0.47`)**.

---

## Drawdowns, Rolling 10Y Windows & The Dividend Caveat

![Underwater drawdown comparison across Top 1, Top 2, Top 4 and S&P 500 TR](/assets/images/reddit_analysis/drawdowns_underwater.png)

**Top 1 stayed underwater for ~15 years (2000–2015)** after peaking in the Dot-Com bubble (`-78.9%` max drawdown), delivering zero Sharpe improvement (`0.35`) over holding the price index.

![Rolling 10-year excess CAGR and Top 2 annual excess returns](/assets/images/reddit_analysis/rolling_10y_and_annual.png)

Notice the **regime dependence** as well: 10-year rolling windows ending in **2008–2016 mostly trailed `^SP500TR`**, while almost all outperformance came from the post-2018 mega-cap tech surge (`AAPL`, `MSFT`, `GOOG`, `AMZN`).

![Price-only vs Total Return and Risk-Return Sharpe frontier](/assets/images/reddit_analysis/price_vs_total_return.png)

![Point-in-time Top 1-4 holdings by year and SG dividend WHT drag](/assets/images/reddit_analysis/leadership_and_friction.png)

```python
def perf_metrics(equity: pd.Series, rf: float = 0.02):
    rets = equity.pct_change().dropna()
    years = (equity.index[-1] - equity.index[0]).days / 365.2425
    cagr = (equity.iloc[-1] / equity.iloc[0]) ** (1.0 / years) - 1.0
    vol = rets.std() * np.sqrt(252)
    sharpe = (cagr - rf) / vol
    max_dd = (equity / equity.cummax() - 1.0).min()
    return {"cagr": cagr, "vol": vol, "sharpe": sharpe, "max_dd": max_dd}
```

**Takeaway:** Reinvesting dividends (`^SP500TR`: `$334k` vs. `^GSPC`: `$164k`) accounts for more than half of the apparent "gap" in naive price-only backtests. Accounting for total return, **30% US stock WHT vs. 15% UCITS ETF WHT**, and `-66%` to `-79%` drawdowns, broad indexing (`VWRA`/`CSPX`) remains far easier to hold through multi-year bear markets.
