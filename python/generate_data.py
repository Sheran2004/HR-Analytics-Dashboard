import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(7)
random.seed(7)

N_EMPLOYEES = 1500

DEPARTMENTS = {
    'Sales':              {'roles': ['Sales Executive','Sales Manager','Account Manager','Business Development'], 'salary': (300000, 1200000)},
    'Research & Development': {'roles': ['Research Scientist','Lab Technician','Research Director','Data Scientist'], 'salary': (400000, 1800000)},
    'Human Resources':    {'roles': ['HR Executive','HR Manager','Recruiter','HR Business Partner'], 'salary': (300000, 1100000)},
    'Engineering':        {'roles': ['Software Engineer','Senior Engineer','Tech Lead','QA Engineer','DevOps Engineer'], 'salary': (450000, 2200000)},
    'Marketing':          {'roles': ['Marketing Executive','Marketing Manager','Content Strategist','SEO Specialist'], 'salary': (300000, 1300000)},
    'Finance':            {'roles': ['Financial Analyst','Accountant','Finance Manager','Auditor'], 'salary': (350000, 1500000)},
}

EDUCATION = ['High School','Bachelors','Masters','PhD']
EDU_W = [0.10, 0.50, 0.32, 0.08]

MARITAL = ['Single','Married','Divorced']
MARITAL_W = [0.45, 0.45, 0.10]

GENDER = ['Male','Female']

TRAVEL = ['Non-Travel','Travel_Rarely','Travel_Frequently']
TRAVEL_W = [0.30, 0.55, 0.15]

ATTRITION_REASONS = ['Better Opportunity','Salary','Work-Life Balance','Relocation','Career Growth','Management Issues','Health Reasons','Higher Education']

cities = ['Delhi','Mumbai','Bengaluru','Hyderabad','Pune','Chennai','Kolkata','Ahmedabad','Jaipur','Noida']

rows = []
for i in range(1, N_EMPLOYEES + 1):
    dept = random.choice(list(DEPARTMENTS.keys()))
    info = DEPARTMENTS[dept]
    role = random.choice(info['roles'])

    age = int(np.clip(np.random.normal(35, 9), 21, 60))
    gender = random.choice(GENDER)
    education = random.choices(EDUCATION, weights=EDU_W)[0]
    marital = random.choices(MARITAL, weights=MARITAL_W)[0]

    years_at_company = min(random.randint(0, age - 21) if age > 21 else 0, 25)
    years_in_role = random.randint(0, min(years_at_company, 10))
    years_since_promo = random.randint(0, min(years_at_company, 8))
    total_working_years = years_at_company + random.randint(0, 10)

    monthly_income = int(np.random.uniform(*info['salary']) / 12)

    job_satisfaction = random.randint(1, 4)
    work_life_balance = random.randint(1, 4)
    job_involvement  = random.randint(1, 4)
    performance_rating = random.choices([1, 2, 3, 4], weights=[0.02, 0.15, 0.65, 0.18])[0]
    env_satisfaction = random.randint(1, 4)

    overtime = random.choices(['Yes', 'No'], weights=[0.30, 0.70])[0]
    travel = random.choices(TRAVEL, weights=TRAVEL_W)[0]
    distance_from_home = random.randint(1, 30)

    training_times = random.randint(0, 6)
    num_companies_worked = random.randint(0, 8)

    # Attrition probability logic — based on realistic risk factors
    attrition_score = 0
    if job_satisfaction <= 2: attrition_score += 2
    if work_life_balance <= 2: attrition_score += 2
    if overtime == 'Yes': attrition_score += 2
    if years_since_promo >= 4: attrition_score += 1
    if monthly_income < 30000: attrition_score += 2
    if distance_from_home > 20: attrition_score += 1
    if env_satisfaction <= 2: attrition_score += 1
    if age < 30: attrition_score += 1

    attrition_prob = min(0.05 + attrition_score * 0.07, 0.85)
    attrition = 'Yes' if random.random() < attrition_prob else 'No'

    hire_date = datetime(2026, 1, 1) - timedelta(days=years_at_company * 365 + random.randint(0, 364))

    row = {
        'EmployeeID':           f'EMP{str(i).zfill(5)}',
        'Age':                  age,
        'Gender':               gender,
        'Department':           dept,
        'JobRole':              role,
        'Education':            education,
        'MaritalStatus':        marital,
        'City':                 random.choice(cities),
        'HireDate':             hire_date.strftime('%Y-%m-%d'),
        'YearsAtCompany':       years_at_company,
        'YearsInCurrentRole':   years_in_role,
        'YearsSinceLastPromotion': years_since_promo,
        'TotalWorkingYears':    total_working_years,
        'MonthlyIncome':        monthly_income,
        'JobSatisfaction':      job_satisfaction,
        'EnvironmentSatisfaction': env_satisfaction,
        'WorkLifeBalance':      work_life_balance,
        'JobInvolvement':       job_involvement,
        'PerformanceRating':    performance_rating,
        'OverTime':             overtime,
        'BusinessTravel':       travel,
        'DistanceFromHome':     distance_from_home,
        'TrainingTimesLastYear':training_times,
        'NumCompaniesWorked':   num_companies_worked,
        'Attrition':            attrition,
        'AttritionReason':      random.choice(ATTRITION_REASONS) if attrition == 'Yes' else None,
    }
    rows.append(row)

df = pd.DataFrame(rows)
df.to_csv('data/hr_employees.csv', index=False)
print(f"hr_employees.csv → {len(df)} rows")
print(f"Attrition rate   → {(df['Attrition']=='Yes').mean()*100:.2f}%")
print("\n✅ Dataset generated successfully!")
