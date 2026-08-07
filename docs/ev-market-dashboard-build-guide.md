# EV Market Dashboard Build Guide

This guide converts the prepared government dataset into a first Power BI or Tableau dashboard for the **Business Analytics for Electric Vehicle Market in India** project.

## Dataset to Import

Use this file for the first dashboard:

```text
data/clean/ev_market_india_gov_analysis_wide.csv
```

This file has one row per state/UT and includes EV registrations, total vehicle sales, EV share, established highway chargers, planned OMC highway chargers, region, and source links.

## Dashboard Objective

Create an executive dashboard that answers four questions:

1. Which states/UTs have the highest EV registrations?
2. Which states/UTs have the highest EV penetration?
3. Which regions lead EV adoption?
4. Where is highway charging infrastructure most stretched compared with EV registrations?

## Recommended Dashboard Page Layout

### Page Title

**Electric Vehicle Market Analytics in India**

### Top KPI Cards

| Card | Field / Measure | Purpose |
| --- | --- | --- |
| Total EV Registrations | `SUM(total_ev_registered)` | Shows overall EV market size |
| Total Vehicle Sales | `SUM(total_vehicles_sold)` | Shows total vehicle base |
| Overall EV Share | `SUM(total_ev_registered) / SUM(total_vehicles_sold)` | Shows EV penetration |
| Established Highway Chargers | `SUM(established_highway_ev_chargers)` | Shows current infrastructure |
| Planned OMC Chargers | `SUM(planned_omc_highway_ev_chargers)` | Shows planned infrastructure expansion |

### Main Visuals

| Visual | Chart Type | Fields |
| --- | --- | --- |
| Top 10 States by EV Registrations | Horizontal bar chart | Axis: `state_ut`; Value: `total_ev_registered` |
| Top 10 States/UTs by EV Share | Horizontal bar chart | Axis: `state_ut`; Value: `ev_share_percent` |
| Region-wise EV Registrations | Column chart | Axis: `region`; Value: `total_ev_registered` |
| EV Registrations vs Highway Chargers | Scatter plot | X: `established_highway_ev_chargers`; Y: `total_ev_registered`; Details: `state_ut` |
| State/UT Data Table | Table | `state_ut`, `region`, `total_ev_registered`, `ev_share_percent`, `established_highway_ev_chargers`, `evs_per_established_highway_charger` |

### Filters / Slicers

- Region
- State/UT
- EV share percentage range
- Established highway charger range

## Power BI Measures

Create these DAX measures after importing the CSV.

```DAX
Total EV Registrations = SUM('ev_market_india_gov_analysis_wide'[total_ev_registered])
```

```DAX
Total Vehicle Sales = SUM('ev_market_india_gov_analysis_wide'[total_vehicles_sold])
```

```DAX
Overall EV Share % = DIVIDE([Total EV Registrations], [Total Vehicle Sales])
```

```DAX
Established Highway Chargers = SUM('ev_market_india_gov_analysis_wide'[established_highway_ev_chargers])
```

```DAX
Planned OMC Highway Chargers = SUM('ev_market_india_gov_analysis_wide'[planned_omc_highway_ev_chargers])
```

```DAX
EVs per Established Highway Charger =
DIVIDE(
    [Total EV Registrations],
    [Established Highway Chargers]
)
```

```DAX
Average EV Share % = AVERAGE('ev_market_india_gov_analysis_wide'[ev_share_percent])
```

```DAX
State Count = DISTINCTCOUNT('ev_market_india_gov_analysis_wide'[state_ut])
```

## Tableau Calculated Fields

Create these calculated fields in Tableau if you use Tableau instead of Power BI.

### Overall EV Share

```text
SUM([total_ev_registered]) / SUM([total_vehicles_sold])
```

Format the result as a percentage.

### EVs per Established Highway Charger

```text
SUM([total_ev_registered]) / SUM([established_highway_ev_chargers])
```

### High Adoption Flag

```text
IF [ev_share_percent] >= 5 THEN "High EV Share"
ELSEIF [ev_share_percent] >= 3 THEN "Medium EV Share"
ELSE "Low EV Share"
END
```

### Infrastructure Pressure Flag

```text
IF [evs_per_established_highway_charger] >= 1000 THEN "High Pressure"
ELSEIF [evs_per_established_highway_charger] >= 500 THEN "Medium Pressure"
ELSE "Lower Pressure"
END
```

## Recommended Formatting

- Use green or teal for EV growth and sustainability themes.
- Use orange or red only for infrastructure pressure or gaps.
- Sort state ranking charts in descending order.
- Format registration values with comma separators.
- Format EV share values as percentages.
- Add source note at the bottom: **Source: Government of India, Press Information Bureau, PRID 2084148 and PRID 2036276.**

## Dashboard Interpretation Guide

Use the visuals to explain:

1. **Market size:** Total EV registrations show the scale of adoption.
2. **Penetration:** EV share percentage shows how important EVs are within total vehicle sales.
3. **Regional strength:** Region-wise charts show where EV adoption is concentrated.
4. **Infrastructure gap:** EVs per established highway charger shows where charger capacity may be stretched.
5. **Expansion priority:** States with high registrations and high infrastructure pressure should be prioritized for chargers, service centers, and dealer expansion.

## Minimum Dashboard Completion Checklist

The first dashboard draft is complete when it includes:

- 5 KPI cards
- 4 charts
- 1 detailed state/UT table
- At least 2 slicers
- Clear title and source note
- At least 5 written insights linked to dashboard visuals
- At least 3 recommendations linked to dashboard evidence
