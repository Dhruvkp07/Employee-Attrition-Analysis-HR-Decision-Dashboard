# Project Overview

This project analyzes employee attrition patterns and identifies key factors contributing to workforce turnover. The objective is to provide actionable recommendations to improve employee retention.

## Tools & Technologies

- Python
- Pandas
- NumPy
- SQL
- Power BI
- Gamma / PowerPoint
- GitHub

## Project Workflow

Data Cleaning
↓
EDA
↓
Business Insights
↓
SQL Analysis
↓
Power BI Dashboard
↓
Business Recommendations

## Reproduce the headline attrition rates

From the repository root, run these commands with Python 3.

```sh
python -m pip install pandas
python prepare_attrition.py
```

| Group | Attritions / employees | Rate |
| --- | ---: | ---: |
| Overall | 237 / 1,470 | 16.12% |
| Overtime | 127 / 416 | 30.53% |
| No overtime | 110 / 1,054 | 10.44% |

The script applies the cleaning and EDA notebook rules to `Data/HR_Analytics.csv`.
It removes exact duplicates, fills missing manager tenure with the median for
the employee's job role, drops the three constant columns, normalizes
`BusinessTravel`, and keeps the row with the longest manager tenure per
`EmpID`. The 1,480 source rows contain 238 attritions before cleaning.

To run [the SQL queries](SQL_Analysis/Queries), use
`python prepare_attrition.py --output /tmp/hr_attrition_clean.csv` (or supply
another new path outside the checkout). Import that CSV into your database as
`HR_Analytics`, using the header as column names and a numeric type for
`MonthlyIncome`. Keep the generated employee-level CSV local.

## Key Findings

- Overall Attrition Rate: 16.12%
- Overtime employees show 30.53% attrition vs 10.44% for non-overtime employees.
- Employees earning below 5k exhibit significantly higher attrition.
- Employees aged 18-25 show the highest attrition rate (35.77%).
- Sales Representatives working overtime show 66.67% attrition.

## Employee Attrition Analysis & HR Decision Support

• Analyzed 1,470 employee records using Python, SQL, and Power BI to identify drivers of workforce attrition.
• Performed data cleaning, exploratory analysis, and risk segmentation to uncover high-risk employee groups.
• Built an interactive Power BI dashboard tracking attrition across salary, overtime, age, department, and job role dimensions.
• Identified overtime and low compensation as major attrition drivers, with Sales Representatives working overtime showing 66.67% attrition.
• Delivered business recommendations aimed at improving retention and reducing turnover costs.

@dhruvkp
