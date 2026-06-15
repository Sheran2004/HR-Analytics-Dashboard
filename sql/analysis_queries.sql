-- ============================================================
-- HR ANALYTICS — EMPLOYEE ATTRITION ANALYSIS
-- Table: hr_employees
-- ============================================================

-- 1. OVERALL ATTRITION RATE
SELECT
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS Attrition_Rate_Pct
FROM hr_employees;


-- 2. DEPARTMENT-WISE ATTRITION
SELECT
    Department,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS Attrition_Rate_Pct
FROM hr_employees
GROUP BY Department
ORDER BY Attrition_Rate_Pct DESC;


-- 3. JOB ROLE ATTRITION (TOP RISK ROLES)
SELECT
    JobRole,
    COUNT(*) AS Total,
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Left_Count,
    ROUND(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS Attrition_Rate_Pct
FROM hr_employees
GROUP BY JobRole
ORDER BY Attrition_Rate_Pct DESC
LIMIT 10;


-- 4. SALARY ANALYSIS BY DEPARTMENT
SELECT
    Department,
    ROUND(AVG(MonthlyIncome), 2)  AS Avg_Monthly_Income,
    MIN(MonthlyIncome)            AS Min_Income,
    MAX(MonthlyIncome)            AS Max_Income
FROM hr_employees
GROUP BY Department
ORDER BY Avg_Monthly_Income DESC;


-- 5. SALARY vs ATTRITION
SELECT
    CASE
        WHEN MonthlyIncome < 30000 THEN '< 30K'
        WHEN MonthlyIncome BETWEEN 30000 AND 60000 THEN '30K-60K'
        WHEN MonthlyIncome BETWEEN 60001 AND 100000 THEN '60K-100K'
        ELSE '> 100K'
    END AS Income_Bracket,
    COUNT(*) AS Total,
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Left_Count,
    ROUND(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS Attrition_Rate_Pct
FROM hr_employees
GROUP BY Income_Bracket
ORDER BY Attrition_Rate_Pct DESC;


-- 6. AGE GROUP ANALYSIS
SELECT
    CASE
        WHEN Age < 25 THEN '18-24'
        WHEN Age BETWEEN 25 AND 34 THEN '25-34'
        WHEN Age BETWEEN 35 AND 44 THEN '35-44'
        WHEN Age BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55+'
    END AS Age_Group,
    COUNT(*) AS Total,
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Left_Count,
    ROUND(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS Attrition_Rate_Pct,
    ROUND(AVG(MonthlyIncome), 2) AS Avg_Income
FROM hr_employees
GROUP BY Age_Group
ORDER BY Age_Group;


-- 7. JOB SATISFACTION vs ATTRITION
SELECT
    JobSatisfaction,
    COUNT(*) AS Total,
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Left_Count,
    ROUND(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS Attrition_Rate_Pct
FROM hr_employees
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;


-- 8. WORK-LIFE BALANCE vs ATTRITION
SELECT
    WorkLifeBalance,
    COUNT(*) AS Total,
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Left_Count,
    ROUND(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS Attrition_Rate_Pct
FROM hr_employees
GROUP BY WorkLifeBalance
ORDER BY WorkLifeBalance;


-- 9. OVERTIME vs ATTRITION
SELECT
    OverTime,
    COUNT(*) AS Total,
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Left_Count,
    ROUND(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS Attrition_Rate_Pct
FROM hr_employees
GROUP BY OverTime;


-- 10. YEARS AT COMPANY vs ATTRITION (Tenure Risk)
SELECT
    CASE
        WHEN YearsAtCompany <= 1 THEN '0-1 yrs'
        WHEN YearsAtCompany BETWEEN 2 AND 4 THEN '2-4 yrs'
        WHEN YearsAtCompany BETWEEN 5 AND 9 THEN '5-9 yrs'
        ELSE '10+ yrs'
    END AS Tenure_Group,
    COUNT(*) AS Total,
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Left_Count,
    ROUND(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS Attrition_Rate_Pct
FROM hr_employees
GROUP BY Tenure_Group
ORDER BY Tenure_Group;


-- 11. ATTRITION REASONS BREAKDOWN
SELECT
    AttritionReason,
    COUNT(*) AS Count,
    ROUND(COUNT(*)*100.0/(SELECT COUNT(*) FROM hr_employees WHERE Attrition='Yes'), 2) AS Pct_of_Attrition
FROM hr_employees
WHERE Attrition = 'Yes'
GROUP BY AttritionReason
ORDER BY Count DESC;


-- 12. GENDER-WISE ATTRITION & SALARY
SELECT
    Gender,
    COUNT(*) AS Total,
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Left_Count,
    ROUND(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS Attrition_Rate_Pct,
    ROUND(AVG(MonthlyIncome), 2) AS Avg_Income
FROM hr_employees
GROUP BY Gender;


-- 13. PROMOTION GAP vs ATTRITION
SELECT
    CASE
        WHEN YearsSinceLastPromotion = 0 THEN '0 yrs'
        WHEN YearsSinceLastPromotion BETWEEN 1 AND 2 THEN '1-2 yrs'
        WHEN YearsSinceLastPromotion BETWEEN 3 AND 5 THEN '3-5 yrs'
        ELSE '6+ yrs'
    END AS Promotion_Gap,
    COUNT(*) AS Total,
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Left_Count,
    ROUND(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS Attrition_Rate_Pct
FROM hr_employees
GROUP BY Promotion_Gap
ORDER BY Promotion_Gap;


-- 14. BUSINESS TRAVEL vs ATTRITION
SELECT
    BusinessTravel,
    COUNT(*) AS Total,
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Left_Count,
    ROUND(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS Attrition_Rate_Pct
FROM hr_employees
GROUP BY BusinessTravel
ORDER BY Attrition_Rate_Pct DESC;


-- 15. PERFORMANCE RATING vs ATTRITION
SELECT
    PerformanceRating,
    COUNT(*) AS Total,
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Left_Count,
    ROUND(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS Attrition_Rate_Pct,
    ROUND(AVG(MonthlyIncome), 2) AS Avg_Income
FROM hr_employees
GROUP BY PerformanceRating
ORDER BY PerformanceRating;
