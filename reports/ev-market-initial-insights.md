# EV Market in India: Initial Insights from Government Starter Data

## Dataset Used

This initial analysis uses `data/clean/ev_market_india_gov_analysis_wide.csv`, which was prepared from the government starter data files in `data/raw/`.

The analysis-ready file combines:

- State/UT-wise EV registrations and total vehicle sales for 01 April 2019 to 31 March 2024.
- State/UT-wise EV charging stations established along national highways.
- State/UT-wise planned or awarded oil marketing company EV chargers along highways.

## Core KPI Snapshot

| KPI | Value |
| --- | ---: |
| Total EV registrations | 3,639,617 |
| Total vehicles sold | 107,531,040 |
| Overall EV share | 3.38% |
| Established highway EV chargers | 5,072 |
| Planned OMC highway EV chargers | 5,589 |
| States/UTs in analysis-wide file | 35 |

## Top States by EV Registrations

| Rank | State/UT | EV Registrations | EV Share % | Established Highway Chargers |
| ---: | --- | ---: | ---: | ---: |
| 1 | Uttar Pradesh | 665,247 | 4.34 | 577 |
| 2 | Maharashtra | 439,358 | 3.97 | 750 |
| 3 | Karnataka | 350,810 | 4.80 | 300 |
| 4 | Rajasthan | 233,503 | 3.60 | 482 |
| 5 | Tamil Nadu | 228,850 | 2.70 | 369 |

## Top States/UTs by EV Share

| Rank | State/UT | EV Share % | EV Registrations |
| ---: | --- | ---: | ---: |
| 1 | Delhi | 7.72 | 216,084 |
| 2 | Tripura | 7.62 | 20,113 |
| 3 | Goa | 6.28 | 20,330 |
| 4 | Assam | 5.79 | 150,617 |
| 5 | Chandigarh | 5.64 | 12,375 |

## Region-Wise EV Registrations

| Rank | Region | EV Registrations |
| ---: | --- | ---: |
| 1 | North | 1,336,195 |
| 2 | South | 825,366 |
| 3 | West | 651,341 |
| 4 | East | 428,597 |
| 5 | Central | 225,130 |
| 6 | Northeast | 172,988 |

## Initial Business Insights

1. **North India leads EV registrations** with 1,336,195 registrations, mainly supported by Uttar Pradesh, Delhi, Rajasthan, Haryana, Punjab, Uttarakhand, and other northern states/UTs.
2. **Uttar Pradesh is the largest EV market by registration volume** with 665,247 EV registrations, making it a priority market for dealers, service networks, financing partners, and charging infrastructure.
3. **Delhi has the highest EV share among major markets** at 7.72%, showing stronger EV penetration even though its absolute registrations are lower than Uttar Pradesh and Maharashtra.
4. **Maharashtra combines high EV volume and strong highway charging availability**, with 439,358 EV registrations and 750 established highway EV chargers.
5. **Karnataka is a high-priority opportunity market** because it ranks third in EV registrations and has an EV share of 4.80%, but its EVs per established highway charger value is higher than Maharashtra, suggesting infrastructure expansion potential.
6. **Tripura, Goa, Assam, and Chandigarh show high EV-share performance**, which can be studied as smaller-market adoption examples.
7. **Infrastructure planning should not rely only on total state size**; states with high EV share or high EVs per charger may need targeted charger deployment even when their absolute registrations are smaller.

## Recommended Dashboard Visuals for the First Draft

1. KPI card: Total EV registrations.
2. KPI card: Overall EV share percentage.
3. KPI card: Total established highway EV chargers.
4. KPI card: Total planned OMC highway EV chargers.
5. Bar chart: Top 10 states by EV registrations.
6. Bar chart: Top 10 states/UTs by EV share percentage.
7. Map: State/UT-wise EV registrations.
8. Column chart: Region-wise EV registrations.
9. Scatter plot: EV registrations versus established highway EV chargers.
10. Table: State/UT, region, EV registrations, EV share, established chargers, planned chargers, and EVs per charger.

## Managerial Recommendations

1. **Prioritize market expansion in Uttar Pradesh, Maharashtra, Karnataka, Rajasthan, and Tamil Nadu** because these states have the highest EV registration volumes.
2. **Use Delhi, Tripura, Goa, Assam, and Chandigarh as adoption case studies** because they have relatively high EV share percentages.
3. **Invest in highway charging infrastructure where EV density is high relative to charger availability**, especially in markets such as Delhi, Bihar, Karnataka, and Uttar Pradesh.
4. **Build region-specific strategies** because EV adoption varies strongly by region; North and South India should be treated as immediate expansion zones, while East, Central, and Northeast India may require awareness, affordability, and infrastructure support.
5. **Use the planned OMC highway charger data to identify future-ready corridors** for dealership expansion, fleet partnerships, and charging-service collaborations.

## Next Work Item

Build the first dashboard page using `data/clean/ev_market_india_gov_analysis_wide.csv`. Start with KPI cards, state ranking charts, region-wise charts, and a map visual. Use `data/clean/ev_market_india_gov_combined_long.csv` only when a long-format metric selector is preferred.
