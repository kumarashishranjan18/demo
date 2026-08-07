# Business Analytics for Electric Vehicle Market in India

## Project Objective

Analyze the electric vehicle (EV) market in India to understand adoption trends, regional performance, vehicle-category demand, manufacturer performance, and infrastructure gaps. The project should help business managers, EV manufacturers, dealers, investors, and policymakers identify where EV demand is strongest and where future growth opportunities exist.

## Business Problem Statement

India's EV market is expanding because of rising fuel costs, government incentives, environmental awareness, and improvements in battery and charging infrastructure. However, adoption is uneven across states, vehicle types, manufacturers, and customer segments. Businesses need a dashboard-driven analysis to identify high-growth regions, successful product categories, market leaders, and infrastructure gaps before making investment, expansion, and marketing decisions.

## Key Business Questions

1. Which Indian states have the highest EV adoption?
2. Which EV vehicle categories are growing fastest?
3. Which manufacturers dominate the EV market?
4. How has EV adoption changed month by month or year by year?
5. Are charging infrastructure and EV adoption aligned across regions?
6. Which regions show high potential but low current penetration?
7. Which vehicle categories should companies prioritize for expansion?
8. What managerial actions can improve sales, infrastructure planning, and customer adoption?

## Recommended Dataset

Use a dataset with at least 100 records. A strong dataset should include state-wise, month-wise, category-wise, or manufacturer-wise EV sales or registration data for India.

### Preferred Data Sources

- Government EV registration data, such as VAHAN-style vehicle registration datasets
- Kaggle datasets on electric vehicle sales in India
- State transport department open datasets
- EV charging station datasets from public sources
- Company reports from EV manufacturers, if used for supplementary context

### Suggested Dataset Columns

| Column | Description | Example |
| --- | --- | --- |
| Date / Month / Year | Time period for sales or registrations | 2024-01 |
| State | Indian state or union territory | Maharashtra |
| Region | North, South, East, West, Central, Northeast | West |
| Vehicle Category | EV category | 2-Wheeler |
| Manufacturer | EV company name | Tata Motors |
| Sales / Registrations | Number of EVs sold or registered | 5,250 |
| Charging Stations | Available charging stations in the state | 420 |
| Subsidy Amount | Applicable incentive amount, if available | 10,000 |
| Total Vehicle Sales | Total vehicle sales for market-share comparison | 250,000 |
| Segment | Personal, commercial, fleet, passenger, goods | Personal |

## Data Cleaning and Preparation Plan

1. Remove duplicate records.
2. Standardize state names, manufacturer names, and vehicle categories.
3. Convert date fields into proper month, quarter, and year formats.
4. Check missing values in sales, state, category, and manufacturer columns.
5. Replace or remove invalid records such as negative sales values.
6. Create calculated fields for year, quarter, month number, and region.
7. Create KPI measures for total sales, growth rate, market share, and category share.
8. Validate that the cleaned dataset has at least 100 usable records.

## KPI Framework

| KPI | Formula / Calculation | Business Purpose | Suggested Visual |
| --- | --- | --- | --- |
| Total EV Sales | Sum of EV sales or registrations | Measures overall EV market size | KPI card |
| EV Sales Growth Rate | `(Current Period EV Sales - Previous Period EV Sales) / Previous Period EV Sales * 100` | Tracks market growth over time | Line chart and KPI card |
| State-wise EV Sales | Sum of EV sales by state | Identifies strongest geographic markets | Map and bar chart |
| Vehicle Category Share | `Category EV Sales / Total EV Sales * 100` | Shows which EV types dominate demand | Donut chart |
| Manufacturer Market Share | `Manufacturer EV Sales / Total EV Sales * 100` | Identifies market leaders | Bar chart or treemap |
| Average Monthly EV Sales | `Total EV Sales / Number of Months` | Measures stable monthly demand | KPI card |
| Charging Station Density | `Charging Stations / EV Sales or EV Registrations` | Evaluates infrastructure availability | Scatter plot or map |
| Year-over-Year Growth | `(Current Year Sales - Previous Year Sales) / Previous Year Sales * 100` | Compares annual market performance | Column chart |
| Top 5 High-Growth States | Rank states by sales growth percentage | Identifies expansion opportunities | Ranked bar chart |
| EV Penetration Rate | `EV Sales / Total Vehicle Sales * 100` | Measures EV share in the total vehicle market | KPI card and map |

## Dashboard Design

### Page 1: EV Market Overview

Include:

- Total EV sales KPI card
- EV growth rate KPI card
- Top state KPI card
- Top manufacturer KPI card
- Monthly or yearly EV sales trend line
- Vehicle category share chart
- State-wise sales map

### Page 2: State and Regional Analysis

Include:

- India map by EV sales or penetration rate
- Top 10 states by EV sales
- Region-wise EV adoption comparison
- State-wise table with sales, growth rate, and charging stations
- Filters for year, state, vehicle category, and manufacturer

### Page 3: Manufacturer and Category Analysis

Include:

- Top manufacturers by EV sales
- Manufacturer market-share treemap
- Vehicle category sales trend
- Manufacturer-by-category stacked bar chart
- Filters for year, region, and category

### Page 4: Infrastructure and Opportunity Analysis

Include:

- Charging stations versus EV sales scatter plot
- States with high EV demand but low charging infrastructure
- States with low EV adoption but high growth potential
- Recommendation summary cards

## Example Dashboard Filters

- Year
- Quarter
- Month
- State
- Region
- Vehicle category
- Manufacturer
- Segment

## Expected Business Insights

1. EV adoption is likely to be concentrated in a few leading states, which should be prioritized for deeper market expansion.
2. Electric two-wheelers and three-wheelers may represent the largest adoption opportunity because they are relatively affordable and practical for urban travel.
3. States with better charging infrastructure may show stronger EV adoption, suggesting that infrastructure development can support sales growth.
4. Manufacturer-level analysis can reveal whether the market is concentrated among a few leading companies or distributed across many competitors.
5. Regions with rising sales growth but low current penetration can be treated as future expansion markets.
6. If sales growth is seasonal, companies can time promotions, launches, and inventory planning around high-demand months.

## Managerial Recommendations

1. Prioritize expansion in states with high EV sales growth and supportive infrastructure.
2. Focus product and marketing strategy on two-wheeler and three-wheeler EV segments if the dataset confirms strong category demand.
3. Build partnerships with charging infrastructure providers in states where EV sales are growing faster than charging availability.
4. Use state-wise and category-wise dashboards to allocate dealer networks, service centers, and marketing budgets.
5. Develop targeted offers, financing schemes, and awareness campaigns in low-penetration but high-potential regions.

## Final Report Structure

1. Title Page
2. Executive Summary
3. Introduction to the Indian EV Market
4. Business Problem Statement and Objectives
5. Dataset Description
6. Data Cleaning and Preparation
7. KPI Design and Formulas
8. Dashboard Design
9. Key Findings and Insights
10. Managerial Recommendations
11. Limitations of the Analysis
12. Conclusion
13. References
14. Appendix

## Presentation Plan for 8-10 Minutes

| Slide | Topic | Suggested Time |
| --- | --- | --- |
| 1 | Title and group members | 30 seconds |
| 2 | Business problem and objectives | 1 minute |
| 3 | Dataset description | 1 minute |
| 4 | Data cleaning and KPI framework | 1 minute |
| 5 | Market overview dashboard | 1.5 minutes |
| 6 | State and regional insights | 1.5 minutes |
| 7 | Manufacturer and category insights | 1.5 minutes |
| 8 | Infrastructure and opportunity analysis | 1 minute |
| 9 | Recommendations | 1 minute |
| 10 | Conclusion and viva readiness | 30 seconds |

## Immediate Next Steps

1. Select and download one EV dataset with at least 100 records.
2. Save the raw dataset separately before cleaning.
3. Create a data dictionary describing each column.
4. Clean the dataset in Excel, Power Query, Python, or Tableau Prep.
5. Build at least 8 KPI measures.
6. Create a first dashboard draft in Power BI or Tableau.
7. Write 5 insights and 3 recommendations based on the dashboard results.

## Linked Execution Guide

After selecting this topic, begin with the dataset execution checklist in [`ev-market-next-step-dataset-preparation.md`](ev-market-next-step-dataset-preparation.md). That guide explains how to select the dataset, validate it, clean it, create a data dictionary, map Indian regions, and build the first dashboard draft.

## Dashboard Build Guide

After preparing the dataset and reviewing initial insights, build the first dashboard using [`ev-market-dashboard-build-guide.md`](ev-market-dashboard-build-guide.md). A concise dashboard draft plan is also available in [`../reports/ev-market-dashboard-draft-plan.md`](../reports/ev-market-dashboard-draft-plan.md).
