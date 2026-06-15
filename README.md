# 👥 HR Analytics — Employee Attrition Dashboard

An end-to-end HR analytics project analyzing employee attrition patterns, department-wise turnover, salary trends, and job satisfaction using **SQL, Python, and Power BI**.

![Status](https://img.shields.io/badge/status-completed-brightgreen)
![Tech](https://img.shields.io/badge/tech-PowerBI%20%7C%20SQL%20%7C%20Python%20%7C%20Streamlit-blue)

---

## 📌 Project Overview

This project simulates a realistic HR dataset (1,500 employees) and builds a complete analytics pipeline to identify **why employees leave** and **which groups are at highest risk**.

1. **Data Generation** — Realistic synthetic HR dataset (Python/Pandas)
2. **SQL Analysis** — 15 queries covering attrition, salary, satisfaction, tenure
3. **EDA & Visualization** — Python (Pandas, Matplotlib, Seaborn)
4. **Interactive Dashboards** — Power BI + bonus Streamlit web app

---

## 🎯 Business Questions Answered

- What is the overall employee attrition rate?
- Which departments and job roles have the highest turnover?
- How does salary relate to attrition?
- Which age groups are most likely to leave?
- Does job satisfaction / work-life balance affect attrition?
- Does overtime increase attrition risk?
- What are the top reasons employees leave?
- Does promotion gap (years since last promotion) drive attrition?

---

## 📁 Project Structure

```
hr-analytics-dashboard/
├── data/
│   ├── hr_employees.csv     # 1,500 employee records
│   └── hr_analytics.db       # SQLite database
├── sql/
│   └── analysis_queries.sql  # 15 SQL analysis queries
├── python/
│   ├── generate_data.py      # Dataset generation script
│   ├── eda_analysis.py        # EDA & chart generation
│   └── *.png                 # Generated visualizations
├── powerbi/
│   └── POWERBI_GUIDE.md       # Step-by-step dashboard build guide (DAX)
├── streamlit_app/             # Bonus: Live interactive web dashboard
│   ├── app.py
│   ├── requirements.txt
│   └── DEPLOY_GUIDE.md
├── screenshots/               # Power BI dashboard screenshots
└── README.md
```

---

## 🔍 Key Insights

| Metric | Value |
|---|---|
| Total Employees | 1,500 |
| Employees Left | 482 |
| Overall Attrition Rate | 32.1% |
| Avg Monthly Income | ₹77,454 |
| Avg Age | 34.7 |
| Highest Attrition Department | Human Resources (37.4%) |
| Highest Risk Age Group | 35-44 (34.5%) |
| OverTime='Yes' Attrition | 40.7% vs 28.5% (No) |
| Top Attrition Reason | Relocation |
| Low Job Satisfaction Attrition | 36.1% |

---

## 📈 Visualizations

| Department Attrition | Salary Distribution |
|---|---|
| ![Dept](python/01_department_attrition.png) | ![Salary](python/02_salary_distribution.png) |

| Age Group Attrition | Job Satisfaction |
|---|---|
| ![Age](python/03_age_group_attrition.png) | ![Satisfaction](python/04_job_satisfaction.png) |

| OverTime vs Attrition | Attrition Reasons |
|---|---|
| ![OT](python/05_overtime_attrition.png) | ![Reasons](python/06_attrition_reasons.png) |

---

## 🛠️ Tech Stack

- **Power BI** — Interactive dashboard, DAX measures, drill-through
- **Streamlit + Plotly** — Bonus live web dashboard with filters
- **SQL (SQLite)** — Data analysis queries, joins, aggregations
- **Python** — Pandas, NumPy, Matplotlib, Seaborn for EDA

---

## 🚀 How to Run

```bash
# 1. Generate the dataset
cd python
python generate_data.py

# 2. Run EDA and generate charts
python eda_analysis.py

# 3. Load CSV into Power BI Desktop
# Follow powerbi/POWERBI_GUIDE.md for dashboard build steps

# 4. (Bonus) Run live web dashboard
cd ../streamlit_app
pip install -r requirements.txt
streamlit run app.py
```

---

## 📊 Dashboard Pages (Power BI)

1. **Executive Summary** — KPIs, attrition donut, department/role breakdown
2. **Demographics** — Age groups, gender, salary distribution
3. **Job Satisfaction & Work Factors** — Satisfaction, work-life balance, overtime, travel
4. **Retention Risk Factors** — Promotion gap, tenure, attrition reasons

*(See `powerbi/POWERBI_GUIDE.md` for full DAX measures and build steps)*

---

## 💡 Business Recommendations (from analysis)

- **Reduce overtime dependency** — employees working overtime show ~12% higher attrition.
- **Focus retention efforts on HR & Sales departments** — highest attrition rates.
- **Review promotion cycles** — employees with 4+ years since last promotion show elevated attrition.
- **Improve job satisfaction programs** — Level 1 satisfaction employees leave at 36%+ rate.

---

## 👤 Author

**Mohammad Sheran Asgar**
B.Tech CSE, Noida Institute of Engineering and Technology (NIET)

---

## 📄 Resume Bullet Points

- Developed an HR Analytics dashboard analyzing **1,500 employee records** to identify attrition patterns across departments, age groups, and job roles using Power BI.
- Performed data cleaning and EDA in Python to uncover key attrition drivers — overtime, job satisfaction, and promotion gaps.
- Wrote 15+ SQL queries to segment attrition by salary bracket, tenure, and demographic factors.
- Built an interactive Streamlit web dashboard with live filters for HR decision-making, deployable for free hosting.
