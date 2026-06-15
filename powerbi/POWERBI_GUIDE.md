# Power BI Dashboard — Build Guide (HR Analytics)

## Step 1: Import Data
1. Open **Power BI Desktop**
2. **Get Data → Text/CSV** → import `data/hr_employees.csv`
3. Click **Transform Data**

## Step 2: Data Cleaning (Power Query)
- Set data types:
  - `HireDate` → Date
  - `MonthlyIncome`, `Age`, `YearsAtCompany`, `DistanceFromHome`, etc. → Whole Number
  - `Attrition`, `Department`, `JobRole`, `Gender` → Text
- Create a binned column **Age Group** using "Add Column → Conditional Column" or use DAX (Step 4)

## Step 3: Key DAX Measures
```dax
Total Employees = COUNT(hr_employees[EmployeeID])

Employees Left = CALCULATE(COUNT(hr_employees[EmployeeID]), hr_employees[Attrition]="Yes")

Attrition Rate % = DIVIDE([Employees Left], [Total Employees])

Avg Monthly Income = AVERAGE(hr_employees[MonthlyIncome])

Avg Age = AVERAGE(hr_employees[Age])

Active Employees = CALCULATE(COUNT(hr_employees[EmployeeID]), hr_employees[Attrition]="No")

Age Group =
SWITCH(
    TRUE(),
    hr_employees[Age] < 25, "18-24",
    hr_employees[Age] <= 34, "25-34",
    hr_employees[Age] <= 44, "35-44",
    hr_employees[Age] <= 54, "45-54",
    "55+"
)

Income Bracket =
SWITCH(
    TRUE(),
    hr_employees[MonthlyIncome] < 30000, "< 30K",
    hr_employees[MonthlyIncome] <= 60000, "30K-60K",
    hr_employees[MonthlyIncome] <= 100000, "60K-100K",
    "> 100K"
)

Tenure Group =
SWITCH(
    TRUE(),
    hr_employees[YearsAtCompany] <= 1, "0-1 yrs",
    hr_employees[YearsAtCompany] <= 4, "2-4 yrs",
    hr_employees[YearsAtCompany] <= 9, "5-9 yrs",
    "10+ yrs"
)
```
> Note: `Age Group`, `Income Bracket`, `Tenure Group` should be created as **Calculated Columns** (not measures) so they can be used in slicers/axes.

## Step 4: Dashboard Pages

### Page 1 — Executive Summary
- KPI Cards: Total Employees, Employees Left, Attrition Rate %, Avg Income, Avg Age
- Donut chart: Attrition (Yes/No)
- Bar chart: Attrition Rate by Department
- Bar chart: Attrition Rate by Job Role (Top 10)

### Page 2 — Demographics
- Bar chart: Attrition Rate by Age Group
- Bar chart: Attrition Rate by Gender
- Box/Bar: Salary distribution by Department
- Table: Education vs Attrition

### Page 3 — Job Satisfaction & Work Factors
- Bar chart: Attrition by Job Satisfaction Level
- Bar chart: Attrition by Work-Life Balance
- Bar chart: Attrition by OverTime
- Bar chart: Attrition by Business Travel

### Page 4 — Retention Risk Factors
- Bar chart: Attrition by Promotion Gap (Years Since Last Promotion)
- Bar chart: Attrition by Tenure Group
- Horizontal bar: Attrition Reasons breakdown
- Scatter: Monthly Income vs Years at Company, colored by Attrition

## Step 5: Add Interactivity
- Slicers: Department, Gender, Age Group, OverTime, Attrition
- Cross-filter all visuals
- Add drill-through: Department → Job Role detail

## Step 6: Export Screenshots
Save dashboard page screenshots to `screenshots/` for GitHub README.
