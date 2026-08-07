# Business Analytics for Electric Vehicle Market in India

## 1. Title Page

**Project Title:** Business Analytics for Electric Vehicle Market in India  
**Course:** Project Analytics (247033PAT)  
**Dashboard Tool:** Power BI or Tableau  
**Dataset Source:** Government of India, Press Information Bureau  
**Group Members:** Add names and roll numbers

## 2. Executive Summary

This project analyzes the electric vehicle (EV) market in India using government-sourced data on EV registrations, total vehicle sales, established highway EV charging stations, and planned oil marketing company highway chargers. The objective is to identify leading EV markets, regional adoption patterns, EV penetration levels, and infrastructure gaps that can guide business expansion, charging investment, dealership planning, and policy support.

The prepared analysis shows total EV registrations of **3,639,617** during the registration period and total vehicle sales of **107,531,040**, resulting in an overall EV share of **3.38%**. Uttar Pradesh, Maharashtra, Karnataka, Rajasthan, and Tamil Nadu are the leading states by EV registration volume, while Delhi, Tripura, Goa, Assam, and Chandigarh show the highest EV share percentages.

## 3. Introduction

Electric vehicles are becoming an important part of India's transportation transition because they reduce dependence on fossil fuels, lower operating costs, and support sustainability goals. EV adoption is influenced by consumer awareness, vehicle affordability, charging infrastructure, state policy support, fuel prices, and manufacturer availability.

This project applies business analytics to understand where EV adoption is strongest and where business opportunities exist for manufacturers, dealers, charging providers, fleet operators, and policymakers.

## 4. Business Problem Statement

India's EV market is growing, but adoption is not uniform across states and regions. Some states have high EV registration volumes, while others show higher EV penetration rates despite smaller total markets. Charging infrastructure also differs across regions. Businesses need a data-driven dashboard to decide where to expand EV sales, service networks, charging stations, and customer awareness campaigns.

## 5. Project Objectives

1. Analyze state/UT-wise EV registrations in India.
2. Compare EV share across states/UTs.
3. Identify leading regions for EV adoption.
4. Compare EV adoption with highway charging infrastructure.
5. Identify high-opportunity markets for business expansion.
6. Recommend managerial actions for EV manufacturers, dealers, and charging infrastructure providers.

## 6. Dataset Description

The project uses government-sourced CSV files stored under `data/`.

| Dataset | Description |
| --- | --- |
| EV registrations dataset | State/UT-wise EV registrations and total vehicle sales for 01 April 2019 to 31 March 2024 |
| Charging stations Annexure A | State/UT-wise EV charging stations established along national highways |
| Charging stations Annexure B | State/UT-wise planned or awarded OMC EV chargers along highways |
| Analysis-wide dataset | Cleaned state/UT-level file joining EV registrations, EV share, region, established chargers, planned chargers, and source links |
| Combined long dataset | 100-record long-format dataset for metric-selector dashboard designs |

## 7. Data Cleaning and Preparation

The data preparation process included:

1. Importing government CSV files.
2. Standardizing state and union territory names.
3. Mapping states/UTs to Indian regions.
4. Joining EV registration data with charging infrastructure data.
5. Creating calculated fields for EVs per established highway charger.
6. Sorting states/UTs by EV registration volume.
7. Preserving source URLs for traceability.

## 8. KPI Framework

| KPI | Formula | Business Meaning |
| --- | --- | --- |
| Total EV Registrations | Sum of EV registrations | Measures EV market size |
| Total Vehicle Sales | Sum of total vehicle sales | Measures total vehicle market base |
| Overall EV Share | Total EV registrations / Total vehicle sales | Measures EV penetration |
| State-wise EV Registrations | Sum of EV registrations by state/UT | Identifies large EV markets |
| EV Share % | EV registrations / total vehicle sales | Shows EV adoption intensity |
| Established Highway Chargers | Sum of established highway EV chargers | Measures current infrastructure |
| Planned OMC Highway Chargers | Sum of planned OMC chargers | Shows expected infrastructure expansion |
| EVs per Established Highway Charger | EV registrations / established highway chargers | Identifies infrastructure pressure |
| Region-wise EV Registrations | Sum of EV registrations by region | Shows regional concentration |

## 9. Dashboard Design

The dashboard should include:

- KPI cards for total EV registrations, total vehicle sales, EV share, established chargers, and planned chargers.
- A bar chart for top 10 states by EV registrations.
- A bar chart for top 10 states/UTs by EV share.
- A region-wise EV registrations column chart.
- A scatter plot comparing EV registrations and established highway chargers.
- A state/UT detail table.
- Filters for region and state/UT.

## 10. Key Findings

1. Uttar Pradesh has the highest EV registration volume with **665,247** EV registrations.
2. Maharashtra ranks second with **439,358** EV registrations and has **750** established highway EV chargers.
3. Karnataka ranks third with **350,810** EV registrations and an EV share of **4.80%**.
4. Delhi has the highest EV share among major markets at **7.72%**.
5. North India leads regional EV registrations with **1,336,195** EV registrations.
6. The overall EV share across the dataset is **3.38%**, showing that EVs are growing but still represent a relatively small portion of the total vehicle market.
7. Charging infrastructure pressure differs by state, so charger expansion should be prioritized using both EV volume and EVs per charger.

## 11. Managerial Recommendations

1. **Prioritize high-volume EV markets:** EV manufacturers and dealers should focus expansion in Uttar Pradesh, Maharashtra, Karnataka, Rajasthan, and Tamil Nadu.
2. **Study high-penetration markets:** Delhi, Tripura, Goa, Assam, and Chandigarh can provide lessons on adoption drivers and policy effectiveness.
3. **Expand charging infrastructure in high-pressure markets:** Charging providers should target states where EV registrations are high relative to established highway chargers.
4. **Build region-specific strategies:** North and South India require scale-up strategies, while East, Central, and Northeast India may require awareness campaigns and infrastructure support.
5. **Use planned charger data for future expansion:** Dealerships, fleets, and charging companies should align investments with planned highway charger corridors.

## 12. Limitations

1. The dataset is state/UT-level and does not include city-level customer behavior.
2. The registration data covers a specific period and may not represent the latest monthly trend.
3. Manufacturer-wise and vehicle-category-wise breakdowns are not included in the government starter dataset.
4. Charging infrastructure data focuses on national highways and may not fully capture urban, private, or residential chargers.

## 13. Conclusion

The analysis shows that India's EV market has strong growth potential but uneven adoption across states and regions. High-volume states such as Uttar Pradesh, Maharashtra, and Karnataka offer immediate market opportunities, while high-share markets such as Delhi, Tripura, Goa, Assam, and Chandigarh show strong adoption intensity. Businesses should combine EV registration volume, EV share, and charging infrastructure pressure to decide expansion priorities.

## 14. References

1. Government of India, Press Information Bureau, Ministry of Heavy Industries, PRID 2084148.
2. Government of India, Press Information Bureau, Ministry of Road Transport and Highways, PRID 2036276.
