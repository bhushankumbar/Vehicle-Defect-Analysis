# Vehicle Defect Analysis

A Python, MySQL, and Power BI portfolio project analyzing NHTSA vehicle complaint data to help safety teams prioritize vehicle defects.

## Business question

Which vehicle defects should a safety team prioritize based on how many complaints they receive, how severe they are, and how quickly they are growing?

## Data

The data source is NHTSA Office of Defects Investigation consumer complaints in the [NHTSA datasets and APIs](https://www.nhtsa.gov/nhtsa-datasets-and-apis). This analysis uses the January 2020 to mid-December 2026 flat files in `COMPLAINTS_RECEIVED_2020-2024/` and `COMPLAINTS_RECEIVED_2025-2026/`, plus the `docs/CMPL.txt` column dictionary.

The repository does not include the source data or generated CSV files because of their size. Download the 2020-2024 and 2025-2026 complaints flat files from the NHTSA source above, extract both folders in the project root, and keep `CMPL.txt` in `docs/`.

- 637,291 vehicle component records
- 442,095 unique complaints; one complaint can list several components
- Tires, equipment, and child seats excluded
- Dealer contact details, VINs, and free-text descriptions dropped
- Mileage missing from about 68% of records

**Severity:** A complaint is severe when it involved a crash, fire, injury, or death.

- 27,212 severe complaints (6.2%)
- 787 deaths
- 15,226 injuries

Unique complaints per year:

| Year | Unique complaints |
|---|---:|
| 2020 | 58,465 |
| 2021 | 49,044 |
| 2022 | 53,221 |
| 2023 | 62,774 |
| 2024 | 67,449 |
| 2025 | 74,002 |
| 2026 (partial year) | 77,140 |

Complaints grew 50.9% from 2021 to 2025.

### Severity by component

| Component | Severe complaints |
|---|---:|
| Air bags | 24.4% |
| Vehicle speed control | 13.6% |
| Forward collision avoidance | 11.9% |
| Service brakes | 11.2% |

Vehicle speed control has the most deaths.

### Severity by manufacturer

Manufacturers with at least 5,000 records:

| Manufacturer | Severe complaints |
|---|---:|
| Tesla | 13.4% |
| BMW | 11.6% |
| Toyota | 10.3% |
| Ford | 5.0% |

Ford has the most complaints, with 110,553 records.

### Severity by mileage

| Mileage | Severe complaints |
|---|---:|
| Under 30K miles | 10.7% |
| 60K-100K miles | 6.4% |
| Above 100K miles | 8.4% |

### Fastest-growing components, 2021 to 2025

| Component | Growth | Complaints: 2021 to 2025 |
|---|---:|---:|
| Forward collision avoidance | 193.6% | 1,924 to 5,648 |
| Power train | 97.2% | - |
| Engine | 81.5% | - |
| Electrical system | 63.3% | - |

## Tools

- Python with pandas for cleaning and data preparation
- MySQL with CTEs, window functions, and joins for analysis
- Power BI with DAX measures for a three-page dashboard

## Approach

Run the numbered scripts and SQL files in this order:

1. `01_prepare_data.py` prepares the NHTSA source files.
2. `02_explore.py` explores the prepared data.
3. `03_clean.py` cleans and transforms the records.
4. `04_make_sql_file.py` creates the SQL-ready output.
5. `05_load_to_mysql.py` loads the data into MySQL.
6. `06_make_powerbi_file.py` prepares the Power BI output.
7. Run `sql/create_table.sql`, then `sql/overview_01.sql`, and finally `sql/overview_02.sql`.

## Key findings

- Forward collision avoidance is the fastest-growing component, up 193.6% from 2021 to 2025.
- Air bags have the highest severity rate at 24.4%.
- Vehicle speed control has a 13.6% severity rate and the most deaths.
- Tesla has the highest severe-complaint rate among the listed manufacturers.

**Recommendation:** Prioritize forward collision avoidance because it is growing fastest, air bags because they are the most severe, and vehicle speed control because it is severe and associated with the most deaths.

## Dashboard

### Overview

![Vehicle Defect Analysis - Overview](dashboard/page1_overview.png)

### Safety Risk

![Vehicle Defect Analysis - Safety Risk](dashboard/page2_safety_risk.png)

### Emerging Issues

![Vehicle Defect Analysis - Emerging Issues](dashboard/page3_emerging_issues.png)

The Power BI report is available as `dashboard/Vehicle_Defect_Analysis.pbix`.

## How to reproduce

1. Download the 2020-2024 and 2025-2026 NHTSA complaint flat files from the source listed above.
2. Extract them into the two `COMPLAINTS_RECEIVED_*` folders in the project root.
3. Install pandas, SQLAlchemy, and PyMySQL.
4. Create the MySQL database and run the numbered Python scripts in order.
5. Run `sql/create_table.sql`, `sql/overview_01.sql`, and `sql/overview_02.sql`.
6. Open `dashboard/Vehicle_Defect_Analysis.pbix` in Power BI Desktop.

## Limitations

- Complaints are voluntary and not adjusted for the number of vehicles sold, so they show reported problems rather than true failure rates.
- 2026 is a partial year.
- Many records fall under "UNKNOWN OR OTHER."

## Author

Bhushan Kumbar
