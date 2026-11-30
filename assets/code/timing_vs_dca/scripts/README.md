# Chart & Backtest Scripts (`VFINX` `1980–2026`)

These scripts power all charts in `reddit_post_timing.md` and `bonus_insights.md` using `stock prices.csv` (`VFINX` `1980-01-02` to `2026-11-27`) and `VFINX dividend.csv`.

## Quick Run
```bash
python scripts/run_all_charts.py
```

Or run any generator individually:
- `scripts/common_vfinx.py`: Shared loader, unadjusted NAV reconstruction from adjusted `Close` + `VFINX dividend.csv`, episode peak/trough detector, rolling monthly window engine (daily execution), and IRR solver.
- `scripts/generate_main_charts.py`: Generates `05b`, `06`, `07` (`15Y`), `08`, `09`, `09b`, `10` (`2020–2023` + rolling drawdowns), `12` (`Peak-Start Recovery` & `Lost Decade`), and `14_warchest_grid_heatmap.png`.
- `scripts/generate_case_studies.py`: Generates the 3 split case-study charts (`11a`, `11b`, `11c`), each showing top portfolio growth + bottom buy-dots & idle-cash backgrounds.
- `scripts/generate_bonus_charts.py`: Generates `13_bonus_highs_and_droughts.png` for the `bonus_insights.md` draft.
