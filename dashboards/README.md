# EV Market Dashboard Assets

This folder contains starter dashboard assets for the **Business Analytics for Electric Vehicle Market in India** project.

## Files

| File | Purpose |
| --- | --- |
| `ev-market-dashboard-preview.svg` | Static dashboard preview generated from the government analysis dataset. Use it as a layout reference while building the interactive Power BI or Tableau dashboard. |

## How to Regenerate

Run:

```bash
python scripts/generate_ev_dashboard_preview.py
```

The script reads `data/clean/ev_market_india_gov_analysis_wide.csv` and regenerates the SVG preview.

## How to Use

1. Open the SVG preview to understand the layout.
2. Recreate the same structure in Power BI or Tableau.
3. Add slicers for region and state/UT in the interactive dashboard.
4. Replace the static preview with dashboard screenshots in the final report and presentation.
