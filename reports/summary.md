# Employee Attrition Analysis: Summary

## Problem
What is linked to employees leaving, and where should HR act first?

## Data
IBM HR Analytics dataset: 1,470 employees, 35 columns. Missing values, duplicates and messy text were added on purpose to practise cleaning (1,480 -> 1,470 rows, 139 -> 0 missing, 10 -> 0 duplicates). Income outliers were capped with the IQR rule.

## Key insights
1. Overtime workers leave far more often: 30.5% vs 10.4% (about 2.9 times). Sales with overtime is highest at 34.8%.
2. Sales has the highest attrition by department (19.8%), then Human Resources (19.0%) and Research & Development (14.2%).
3. Pay follows seniority: JobLevel and MonthlyIncome correlate at r = 0.93. Managers earn about 15,044 a month, Sales Representatives about 2,713.

## Recommendations
1. Review overtime workloads, starting with Sales.
2. Review pay and career paths for entry-level Sales roles and track whether attrition falls.

## Limitations
- Correlation is not cause: overtime is linked to leaving, not proven to cause it.
- Human Resources has only 63 employees, so its figures are less reliable.
- Missing values were added artificially, so this is a practice exercise, not a real HR audit.
- Capped incomes slightly understate senior pay.