"""
HR Analytics - Employee Attrition EDA Script
Generates key insights and visualizations for the Power BI dashboard project.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

df = pd.read_csv('data/hr_employees.csv')

print("="*60)
print("HR ANALYTICS — EMPLOYEE ATTRITION EDA")
print("="*60)

# ─── 1. OVERVIEW ───────────────────────────────────────────
total = len(df)
left = (df['Attrition'] == 'Yes').sum()
rate = left / total * 100

print(f"\n📊 OVERVIEW")
print(f"Total Employees   : {total}")
print(f"Employees Left    : {left}")
print(f"Attrition Rate    : {rate:.2f}%")
print(f"Avg Monthly Income: ₹{df['MonthlyIncome'].mean():,.0f}")
print(f"Avg Age           : {df['Age'].mean():.1f}")

# ─── 2. DEPARTMENT-WISE ATTRITION ─────────────────────────
dept_attr = df.groupby('Department')['Attrition'].apply(lambda x: (x=='Yes').mean()*100).sort_values(ascending=False)

plt.figure()
dept_attr.plot(kind='bar', color='#C73E1D')
plt.title('Attrition Rate by Department (%)', fontsize=14, fontweight='bold')
plt.ylabel('Attrition Rate (%)')
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('python/01_department_attrition.png', dpi=120)
plt.close()
print("\n✅ Saved: 01_department_attrition.png")

# ─── 3. SALARY DISTRIBUTION BY DEPARTMENT ─────────────────
plt.figure()
sns.boxplot(data=df, x='Department', y='MonthlyIncome', palette='Set2')
plt.title('Salary Distribution by Department', fontsize=14, fontweight='bold')
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('python/02_salary_distribution.png', dpi=120)
plt.close()
print("✅ Saved: 02_salary_distribution.png")

# ─── 4. AGE GROUP ANALYSIS ─────────────────────────────────
df['Age_Group'] = pd.cut(df['Age'], bins=[17,24,34,44,54,100], labels=['18-24','25-34','35-44','45-54','55+'])
age_attr = df.groupby('Age_Group')['Attrition'].apply(lambda x: (x=='Yes').mean()*100)

plt.figure()
age_attr.plot(kind='bar', color='#2E86AB')
plt.title('Attrition Rate by Age Group (%)', fontsize=14, fontweight='bold')
plt.ylabel('Attrition Rate (%)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('python/03_age_group_attrition.png', dpi=120)
plt.close()
print("✅ Saved: 03_age_group_attrition.png")

# ─── 5. JOB SATISFACTION vs ATTRITION ─────────────────────
sat_attr = df.groupby('JobSatisfaction')['Attrition'].apply(lambda x: (x=='Yes').mean()*100)

plt.figure()
sat_attr.plot(kind='bar', color='#F18F01')
plt.title('Attrition Rate by Job Satisfaction Level (%)', fontsize=14, fontweight='bold')
plt.xlabel('Job Satisfaction (1=Low, 4=High)')
plt.ylabel('Attrition Rate (%)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('python/04_job_satisfaction.png', dpi=120)
plt.close()
print("✅ Saved: 04_job_satisfaction.png")

# ─── 6. OVERTIME vs ATTRITION ─────────────────────────────
ot_attr = df.groupby('OverTime')['Attrition'].apply(lambda x: (x=='Yes').mean()*100)

plt.figure()
ot_attr.plot(kind='bar', color=['#3B8686','#A23B72'])
plt.title('Attrition Rate by OverTime (%)', fontsize=14, fontweight='bold')
plt.ylabel('Attrition Rate (%)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('python/05_overtime_attrition.png', dpi=120)
plt.close()
print("✅ Saved: 05_overtime_attrition.png")

# ─── 7. ATTRITION REASONS ──────────────────────────────────
reasons = df[df['Attrition']=='Yes']['AttritionReason'].value_counts()

plt.figure()
reasons.plot(kind='barh', color='#8E44AD')
plt.title('Reasons for Attrition', fontsize=14, fontweight='bold')
plt.xlabel('Count')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('python/06_attrition_reasons.png', dpi=120)
plt.close()
print("✅ Saved: 06_attrition_reasons.png")

# ─── KEY INSIGHTS ──────────────────────────────────────────
print("\n" + "="*60)
print("📌 KEY BUSINESS INSIGHTS")
print("="*60)
print(f"1. Highest attrition department : {dept_attr.index[0]} ({dept_attr.iloc[0]:.1f}%)")
print(f"2. Highest risk age group        : {age_attr.idxmax()} ({age_attr.max():.1f}%)")
print(f"3. Low satisfaction attrition    : {sat_attr.iloc[0]:.1f}% (Level 1)")
print(f"4. OverTime='Yes' attrition      : {ot_attr['Yes']:.1f}% vs No: {ot_attr['No']:.1f}%")
print(f"5. Top attrition reason          : {reasons.index[0]} ({reasons.iloc[0]} cases)")

print("\n✅ EDA Complete! All charts saved in python/ folder.")
