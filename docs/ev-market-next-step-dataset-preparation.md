# Next Step: Dataset Selection and Preparation

This is the first execution step for the **Business Analytics for Electric Vehicle Market in India** project. Complete this before building the Power BI or Tableau dashboard.

## Step 1: Choose One Main Dataset

Select a dataset that has at least 100 records and supports state-wise, time-wise, category-wise, or manufacturer-wise EV analysis.

### Recommended Dataset Choice

Use a dataset with monthly EV sales or registrations in India. The best structure is:

- Month or year
- State or union territory
- Vehicle category
- Manufacturer
- EV sales or registrations

This structure supports trend analysis, market-share analysis, state comparison, and category performance analysis.

## Step 2: Confirm Dataset Acceptance Criteria

Before finalizing the dataset, verify the following checklist:

| Requirement | Acceptance Rule | Status |
| --- | --- | --- |
| Record count | Dataset has at least 100 rows | Pending |
| Business relevance | Dataset is related to EV sales, registrations, charging infrastructure, or market adoption | Pending |
| Time period | Dataset includes month, quarter, or year | Pending |
| Geographic field | Dataset includes state, city, or region | Pending |
| Measurable value | Dataset includes sales, registrations, charging stations, or another numeric metric | Pending |
| Dashboard suitability | Dataset can support charts, filters, and KPIs | Pending |
| Source tracking | Dataset source link and access date are recorded | Pending |

## Step 3: Create the Raw and Clean Data Files

Use this folder structure for the project files:

```text
data/
  raw/
    ev_market_india_raw.csv
  clean/
    ev_market_india_clean.csv
reports/
  final-report.md
presentations/
  presentation-outline.md
dashboards/
  powerbi-or-tableau-file
```

Keep the original dataset unchanged in `data/raw/`. Save cleaned data separately in `data/clean/`.

## Step 4: Build a Data Dictionary

Create a data dictionary before dashboard development. Use the template below.

| Column Name | Data Type | Meaning | Example | Cleaning Required |
| --- | --- | --- | --- | --- |
| Date | Date | Month or date of EV sale or registration | 2024-01-01 | Convert to date format |
| Year | Number | Reporting year | 2024 | Check for valid year |
| Month | Text / Number | Reporting month | January | Standardize month names |
| State | Text | Indian state or union territory | Maharashtra | Standardize spelling |
| Region | Text | Indian region | West | Create if missing |
| Vehicle_Category | Text | Type of EV | 2-Wheeler | Standardize category names |
| Manufacturer | Text | EV manufacturer name | Tata Motors | Standardize spelling |
| EV_Sales | Number | EV units sold or registered | 5250 | Remove blanks and negatives |
| Total_Vehicle_Sales | Number | Total vehicle sales if available | 250000 | Optional for penetration KPI |
| Charging_Stations | Number | Charging stations in the state | 420 | Optional for infrastructure KPI |

## Step 5: Clean the Dataset

Perform these cleaning tasks:

1. Remove duplicate rows.
2. Remove rows without state, date, category, or sales values.
3. Convert sales and registration values to numeric format.
4. Convert date columns into proper date format.
5. Standardize state names, such as `Delhi`, `NCT of Delhi`, and `National Capital Territory of Delhi`.
6. Standardize vehicle categories, such as `2W`, `Two Wheeler`, and `2-Wheeler`.
7. Standardize manufacturer names, such as `TATA`, `Tata Motors`, and `Tata Motors Ltd.`.
8. Add a region column if the dataset does not already include one.
9. Create year, quarter, and month columns for time analysis.
10. Verify that the final cleaned dataset still has at least 100 records.

## Step 6: Add Region Mapping

Use this starter mapping if the dataset does not include regions.

| Region | States / Union Territories |
| --- | --- |
| North | Delhi, Haryana, Himachal Pradesh, Jammu and Kashmir, Ladakh, Punjab, Rajasthan, Uttar Pradesh, Uttarakhand, Chandigarh |
| South | Andhra Pradesh, Karnataka, Kerala, Tamil Nadu, Telangana, Puducherry, Lakshadweep, Andaman and Nicobar Islands |
| West | Goa, Gujarat, Maharashtra, Dadra and Nagar Haveli and Daman and Diu |
| East | Bihar, Jharkhand, Odisha, West Bengal |
| Central | Madhya Pradesh, Chhattisgarh |
| Northeast | Arunachal Pradesh, Assam, Manipur, Meghalaya, Mizoram, Nagaland, Sikkim, Tripura |

## Step 7: Prepare Calculated Columns

Create these columns in Power BI, Tableau, Excel, or Python:

| Calculated Field | Logic |
| --- | --- |
| Year | Extract year from date |
| Month Name | Extract month name from date |
| Month Number | Extract month number for sorting |
| Quarter | Convert month into Q1, Q2, Q3, or Q4 |
| Region | Map state to region |
| Sales Rank | Rank states or manufacturers by EV sales |
| Category Share | Category EV sales divided by total EV sales |
| Manufacturer Share | Manufacturer EV sales divided by total EV sales |

## Step 8: First Power BI or Tableau Build

Create a first dashboard draft with these minimum visuals:

1. KPI card: Total EV sales
2. KPI card: EV sales growth rate
3. KPI card: Top state by EV sales
4. KPI card: Top manufacturer by EV sales
5. Line chart: EV sales trend by month or year
6. Bar chart: Top 10 states by EV sales
7. Donut chart: Vehicle category share
8. Bar chart or treemap: Manufacturer market share
9. Map: State-wise EV sales
10. Slicers: Year, state, vehicle category, manufacturer

## Step 9: Write Initial Insights

After creating the first dashboard, write early insights using this structure:

1. **Trend insight:** EV sales increased or decreased during a specific time period.
2. **Regional insight:** A state or region contributed the highest sales.
3. **Category insight:** One EV category dominated total sales.
4. **Manufacturer insight:** One or more manufacturers led the market.
5. **Opportunity insight:** Some states had growth potential but low current adoption.

## Step 10: Immediate Work Allocation

| Student | Task | Output |
| --- | --- | --- |
| Student 1 | Find and validate dataset | Dataset source, raw CSV, source citation |
| Student 2 | Clean data and create data dictionary | Clean CSV and data dictionary |
| Student 3 | Create first dashboard draft | Dashboard page 1 with core KPIs |

For a two-member group, combine dataset validation with data cleaning for one student and dashboard design with insight writing for the other student.

## Completion Checklist

The next step is complete when the group has:

- A selected dataset with at least 100 records
- A raw dataset file saved separately
- A cleaned dataset file
- A completed data dictionary
- At least 8 planned KPIs
- A first dashboard draft with core visuals
- At least 5 draft insights from the dashboard

## Downloaded Government Starter Data

Government-sourced starter CSV files have been added under `data/`:

- `data/raw/gov_ev_registrations_2019_2024_pib_2084148.csv`
- `data/raw/gov_ev_charging_highways_annexure_a_pib_2036276.csv`
- `data/raw/gov_ev_charging_highways_annexure_b_pib_2036276.csv`
- `data/clean/ev_market_india_gov_combined_long.csv`

Use the cleaned long-format file for the first dashboard draft. It contains 100 data records from Government of India Press Information Bureau source tables, satisfying the minimum dataset size requirement.
