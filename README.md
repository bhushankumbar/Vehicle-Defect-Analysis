# Vehicle Defect Analysis

NHTSA vehicle complaint analysis to help safety teams prioritize defects by complaint volume, severity, and growth.

## Business question

Which vehicle defects should a safety team prioritize based on how many complaints they receive, how severe they are, and how quickly they are growing?

## Data

NHTSA Office of Defects Investigation consumer complaints, January 2020 to mid-December 2026. Tires, equipment, and child seats were excluded; dealer contact details, VINs, and free-text descriptions were dropped.

## Tools

Python (pandas) for cleaning; MySQL (CTEs, window functions, joins) for analysis; Power BI (DAX) for a three-page dashboard.

## Approach

Cleaned and prepared the complaint data in Python, excluding non-target components and unnecessary identifying and free-text fields.
Analyzed complaint volume, severity, and trends in MySQL using CTEs, window functions, and joins.
Built a three-page Power BI dashboard covering Overview, Safety Risk, and Emerging Issues.

## Key findings

- The dataset contains 637,291 component records across 442,095 unique complaints; complaints grew 50.9% from 2021 to 2025.
- 27,212 complaints were severe (6.2%), with 787 deaths and 15,226 injuries.
- Air bags had the highest component severity rate (24.4%); vehicle speed control had a 13.6% rate and the most deaths.
- Forward collision avoidance complaints grew 193.6% from 2021 to 2025, the fastest increase among the listed components.
- Recommendation: prioritize forward collision avoidance for its growth, air bags for their severity, and vehicle speed control for its severity and deaths.

Note: complaints are voluntary and not adjusted for vehicles sold, so rates show reported problems, not true failure rates.

## Dashboard

**Overview:** Complaint volume and high-level patterns.

![Vehicle Defect Analysis - Overview](dashboard/page1_overview.png)

**Safety Risk:** Severity patterns across components and manufacturers.

![Vehicle Defect Analysis - Safety Risk](dashboard/page2_safety_risk.png)

**Emerging Issues:** Fast-growing complaint categories.

![Vehicle Defect Analysis - Emerging Issues](dashboard/page3_emerging_issues.png)
