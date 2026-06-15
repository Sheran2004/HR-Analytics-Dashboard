"""
HR Analytics - Employee Attrition Dashboard - Streamlit App
Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="HR Analytics Dashboard", page_icon="👥", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("data/hr_employees.csv", parse_dates=["HireDate"])
    df['Age_Group'] = pd.cut(df['Age'], bins=[17,24,34,44,54,100], labels=['18-24','25-34','35-44','45-54','55+'])
    df['Income_Bracket'] = pd.cut(df['MonthlyIncome'], bins=[0,30000,60000,100000,999999], labels=['<30K','30K-60K','60K-100K','>100K'])
    df['Tenure_Group'] = pd.cut(df['YearsAtCompany'], bins=[-1,1,4,9,100], labels=['0-1 yrs','2-4 yrs','5-9 yrs','10+ yrs'])
    return df

df = load_data()

# ─── SIDEBAR FILTERS ───────────────────────────────────────
st.sidebar.title("🔍 Filters")

departments = st.sidebar.multiselect("Department", options=df["Department"].unique(), default=df["Department"].unique())
genders = st.sidebar.multiselect("Gender", options=df["Gender"].unique(), default=df["Gender"].unique())
overtime = st.sidebar.multiselect("OverTime", options=df["OverTime"].unique(), default=df["OverTime"].unique())
age_groups = st.sidebar.multiselect("Age Group", options=df["Age_Group"].dropna().unique().tolist(), default=df["Age_Group"].dropna().unique().tolist())

filtered = df[
    (df["Department"].isin(departments)) &
    (df["Gender"].isin(genders)) &
    (df["OverTime"].isin(overtime)) &
    (df["Age_Group"].isin(age_groups))
]

# ─── HEADER ────────────────────────────────────────────────
st.title("👥 HR Analytics — Employee Attrition Dashboard")
st.markdown("Interactive dashboard for employee attrition, satisfaction & retention analysis")

# ─── KPI CARDS ─────────────────────────────────────────────
total = len(filtered)
left = (filtered["Attrition"] == "Yes").sum()
rate = (left / total * 100) if total else 0
avg_income = filtered["MonthlyIncome"].mean() if total else 0
avg_age = filtered["Age"].mean() if total else 0

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Employees", f"{total:,}")
col2.metric("Employees Left", f"{left:,}")
col3.metric("Attrition Rate", f"{rate:.1f}%")
col4.metric("Avg Monthly Income", f"₹{avg_income:,.0f}")
col5.metric("Avg Age", f"{avg_age:.1f}")

st.divider()

# ─── ROW 1: ATTRITION DONUT + DEPT BAR ────────────────────
c1, c2 = st.columns(2)

with c1:
    attr_counts = filtered["Attrition"].value_counts().reset_index()
    attr_counts.columns = ["Attrition", "Count"]
    fig = px.pie(attr_counts, names="Attrition", values="Count", title="Overall Attrition", hole=0.4,
                  color="Attrition", color_discrete_map={"Yes": "#C73E1D", "No": "#3B8686"})
    st.plotly_chart(fig, use_container_width=True)

with c2:
    dept_attr = filtered.groupby("Department")["Attrition"].apply(lambda x: (x=="Yes").mean()*100).sort_values(ascending=False).reset_index()
    dept_attr.columns = ["Department", "Attrition_Rate"]
    fig = px.bar(dept_attr, x="Department", y="Attrition_Rate", title="Attrition Rate by Department (%)",
                  color="Attrition_Rate", color_continuous_scale="Reds")
    st.plotly_chart(fig, use_container_width=True)

# ─── ROW 2: AGE GROUP + SALARY DISTRIBUTION ────────────────
c3, c4 = st.columns(2)

with c3:
    age_attr = filtered.groupby("Age_Group")["Attrition"].apply(lambda x: (x=="Yes").mean()*100).reset_index()
    age_attr.columns = ["Age_Group", "Attrition_Rate"]
    fig = px.bar(age_attr, x="Age_Group", y="Attrition_Rate", title="Attrition Rate by Age Group (%)", color_discrete_sequence=["#2E86AB"])
    st.plotly_chart(fig, use_container_width=True)

with c4:
    fig = px.box(filtered, x="Department", y="MonthlyIncome", title="Salary Distribution by Department")
    st.plotly_chart(fig, use_container_width=True)

# ─── ROW 3: JOB SATISFACTION + OVERTIME ────────────────────
c5, c6 = st.columns(2)

with c5:
    sat_attr = filtered.groupby("JobSatisfaction")["Attrition"].apply(lambda x: (x=="Yes").mean()*100).reset_index()
    sat_attr.columns = ["JobSatisfaction", "Attrition_Rate"]
    fig = px.bar(sat_attr, x="JobSatisfaction", y="Attrition_Rate", title="Attrition Rate by Job Satisfaction (1=Low, 4=High)",
                  color_discrete_sequence=["#F18F01"])
    st.plotly_chart(fig, use_container_width=True)

with c6:
    ot_attr = filtered.groupby("OverTime")["Attrition"].apply(lambda x: (x=="Yes").mean()*100).reset_index()
    ot_attr.columns = ["OverTime", "Attrition_Rate"]
    fig = px.bar(ot_attr, x="OverTime", y="Attrition_Rate", title="Attrition Rate by OverTime (%)",
                  color="OverTime", color_discrete_map={"Yes": "#A23B72", "No": "#3B8686"})
    st.plotly_chart(fig, use_container_width=True)

# ─── ROW 4: ATTRITION REASONS + TENURE ─────────────────────
c7, c8 = st.columns(2)

with c7:
    reasons = filtered[filtered["Attrition"]=="Yes"]["AttritionReason"].value_counts().reset_index()
    reasons.columns = ["Reason", "Count"]
    fig = px.bar(reasons, x="Count", y="Reason", orientation="h", title="Attrition Reasons", color_discrete_sequence=["#8E44AD"])
    fig.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig, use_container_width=True)

with c8:
    tenure_attr = filtered.groupby("Tenure_Group")["Attrition"].apply(lambda x: (x=="Yes").mean()*100).reset_index()
    tenure_attr.columns = ["Tenure_Group", "Attrition_Rate"]
    fig = px.bar(tenure_attr, x="Tenure_Group", y="Attrition_Rate", title="Attrition Rate by Tenure Group (%)",
                  color_discrete_sequence=["#E67E22"])
    st.plotly_chart(fig, use_container_width=True)

# ─── RAW DATA ──────────────────────────────────────────────
with st.expander("📋 View Filtered Raw Data"):
    st.dataframe(filtered, use_container_width=True)

st.divider()
st.caption("Built by Mohammad Sheran Asgar | HR Analytics — Employee Attrition Project")
