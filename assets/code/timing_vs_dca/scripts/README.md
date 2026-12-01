# Chart & Backtest Scripts (`VFINX` `1980–2026`)

These scripts power all charts in `reddit_post_timing.md`, `minus5_comparison_section.md`, `website_bonus_and_methodology.md`, and `bonus_insights.md` using `stock prices.csv` (`VFINX` `1980-01-02` to `2026-11-30`) and `VFINX dividend.csv`.

## Quick Run
```bash
python scripts/run_all_charts.py
```

Or run any generator individually:
- `scripts/common_vfinx.py`: Shared loader, unadjusted NAV reconstruction from adjusted `Close` + `VFINX dividend.csv`, episode peak/trough detector, rolling monthly window engine (daily execution), and IRR solver.
- `scripts/generate_method_charts.py`: Generates all 6 standalone toy-example methodology walkthroughs (`05a1_method_time_traveller.png` through `05a6_method_just_dca.png`) for all 6 strategies.
- `scripts/generate_main_charts.py`: Generates `05b`, `06`, `07` (`15Y`), `08`, `09`, `09b`, `10`, `12`, and `14_warchest_grid_heatmap.png`.
- `scripts/generate_case_studies.py`: Generates the 3 split case-study charts (`11a`, `11b`, `11c`), each showing top portfolio growth + bottom buy-dots and idle-cash panels.
- `scripts/generate_story_charts.py`: Generates beginner-friendly narrative charts (`10a`, `10b`, `12a`, `12b`, `15_peak_buyer_vs_cash_forever.png`).
- `scripts/generate_bonus_charts.py`: Generates `13_bonus_highs_and_droughts.png` for the `bonus_insights.md` draft.
- `scripts/generate_minus5_comparison.py`: Generates the standalone `-5%` vs `-10%` sensitivity comparison (`16_minus5_vs_minus10_comparison.png`).
