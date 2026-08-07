# Government EV Data Files

This folder contains government-sourced starter data for the **Business Analytics for Electric Vehicle Market in India** project.

## Sources

| File | Source | Notes |
| --- | --- | --- |
| `raw/gov_ev_registrations_2019_2024_pib_2084148.csv` | Press Information Bureau, Ministry of Heavy Industries, PRID 2084148 | State/UT-wise EV registrations and total vehicles sold for 01 April 2019 to 31 March 2024. |
| `raw/gov_ev_charging_highways_annexure_a_pib_2036276.csv` | Press Information Bureau, Ministry of Road Transport and Highways, PRID 2036276 | State/UT-wise EV charging stations established along national highways, Annexure A. |
| `raw/gov_ev_charging_highways_annexure_b_pib_2036276.csv` | Press Information Bureau, Ministry of Road Transport and Highways, PRID 2036276 | State/UT-wise oil marketing company EV chargers planned/awarded along highways, Annexure B. |
| `clean/ev_market_india_gov_combined_long.csv` | Combined from the three raw files above | Analysis-ready long-format dataset with 100 government-data records plus a header row. |
| `clean/ev_market_india_gov_analysis_wide.csv` | Prepared from the raw government files by `scripts/prepare_ev_analysis_dataset.py` | State/UT-level analysis table with registrations, EV share, charging infrastructure, regions, and source links. |

## Source URLs

- <https://www.pib.gov.in/PressReleasePage.aspx?PRID=2084148>
- <https://www.pib.gov.in/PressReleasePage.aspx?PRID=2036276>

## How to Use in Power BI or Tableau

1. Import `data/clean/ev_market_india_gov_analysis_wide.csv` for the easiest first dashboard, or `data/clean/ev_market_india_gov_combined_long.csv` for a metric-selector design.
2. Use `dataset` as a filter to switch between EV registrations, established highway charging stations, and planned highway chargers.
3. Use `state_ut` for map, bar chart, and ranking visuals.
4. Use `metric_name` and `metric_value` for KPI cards and comparisons.
5. Use the raw files when you need the original wide-format tables for validation.

## Notes

- The cleaned long-format file intentionally preserves source URLs at row level for traceability.
- State/UT naming follows the published source tables and can be standardized further during dashboard preparation.
- The project team should record the access date in the final report when submitting the assignment.
