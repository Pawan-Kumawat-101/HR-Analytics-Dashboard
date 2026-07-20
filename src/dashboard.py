import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
import matplotlib.pyplot as plt

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# LOAD DATA
# =====================================================

@st.cache_data
def load_data():

    df = pd.read_csv(
        "data/processed/hr_feature_engineered.csv"
    )

    return df


df = load_data()

# =====================================================
# TITLE
# =====================================================

st.title("📊 HR Analytics Dashboard")

st.markdown(
"""
Interactive HR Dashboard built using

- Python
- Pandas
- Plotly
- Streamlit
"""
)

st.divider()

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.header("Dashboard Filters")

department = st.sidebar.multiselect(
    "Department",
    sorted(df["Department"].unique()),
    default=sorted(df["Department"].unique())
)

gender = st.sidebar.multiselect(
    "Gender",
    sorted(df["Gender"].unique()),
    default=sorted(df["Gender"].unique())
)

education = st.sidebar.multiselect(
    "Education Field",
    sorted(df["EducationField"].unique()),
    default=sorted(df["EducationField"].unique())
)

job_role = st.sidebar.multiselect(
    "Job Role",
    sorted(df["JobRole"].unique()),
    default=sorted(df["JobRole"].unique())
)

age = st.sidebar.slider(
    "Age Range",
    int(df["Age"].min()),
    int(df["Age"].max()),
    (
        int(df["Age"].min()),
        int(df["Age"].max())
    )
)

salary = st.sidebar.slider(
    "Monthly Salary",
    int(df["MonthlyIncome"].min()),
    int(df["MonthlyIncome"].max()),
    (
        int(df["MonthlyIncome"].min()),
        int(df["MonthlyIncome"].max())
    )
)

# =====================================================
# FILTER DATA
# =====================================================

filtered_df = df[

    (df["Department"].isin(department)) &

    (df["Gender"].isin(gender)) &

    (df["EducationField"].isin(education)) &

    (df["JobRole"].isin(job_role)) &

    (df["Age"]>=age[0]) &

    (df["Age"]<=age[1]) &

    (df["MonthlyIncome"]>=salary[0]) &

    (df["MonthlyIncome"]<=salary[1])

]

# =====================================================
# KPI
# =====================================================

total_employee = len(filtered_df)

attrition_rate = (

    (filtered_df["Attrition"]=="Yes").mean()

)*100

avg_salary = filtered_df["MonthlyIncome"].mean()

avg_age = filtered_df["Age"].mean()

col1,col2,col3,col4 = st.columns(4)

col1.metric(
    "Employees",
    total_employee
)

col2.metric(
    "Attrition %",
    f"{attrition_rate:.2f}%"
)

col3.metric(
    "Average Salary",
    f"₹ {avg_salary:,.0f}"
)

col4.metric(
    "Average Age",
    f"{avg_age:.1f}"
)

st.divider()

# =====================================================
# ROW 1
# =====================================================

department_chart = (
    filtered_df
    .groupby("Department")
    .size()
    .reset_index(name="Employees")
)

fig1 = px.bar(
    department_chart,
    x="Department",
    y="Employees",
    color="Department",
    title="Department Wise Employees"
)

gender_chart = (
    filtered_df
    .groupby("Gender")
    .size()
    .reset_index(name="Employees")
)

fig2 = px.pie(
    gender_chart,
    names="Gender",
    values="Employees",
    title="Gender Distribution"
)

left, right = st.columns(2)

with left:
    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with right:
    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# =====================================================
# ROW 2
# =====================================================

fig3 = px.histogram(
    filtered_df,
    x="Age",
    color="Gender",
    nbins=20,
    title="Age Distribution"
)

fig4 = px.box(
    filtered_df,
    x="Department",
    y="MonthlyIncome",
    color="Department",
    title="Department Wise Salary"
)

left, right = st.columns(2)

with left:
    st.plotly_chart(
        fig3,
        use_container_width=True
    )

with right:
    st.plotly_chart(
        fig4,
        use_container_width=True
    )

# =====================================================
# ROW 3
# =====================================================

attrition_chart = (
    filtered_df
    .groupby("Attrition")
    .size()
    .reset_index(name="Employees")
)

fig5 = px.bar(
    attrition_chart,
    x="Attrition",
    y="Employees",
    color="Attrition",
    title="Attrition Count"
)

overtime_chart = px.histogram(
    filtered_df,
    x="OverTime",
    color="Attrition",
    barmode="group",
    title="OverTime vs Attrition"
)

left, right = st.columns(2)

with left:
    st.plotly_chart(
        fig5,
        use_container_width=True
    )

with right:
    st.plotly_chart(
        overtime_chart,
        use_container_width=True
    )

# =====================================================
# ROW 4
# =====================================================

scatter = px.scatter(
    filtered_df,
    x="Age",
    y="MonthlyIncome",
    color="Attrition",
    hover_data=[
        "Department",
        "JobRole",
        "Gender"
    ],
    title="Age vs Monthly Income"
)

st.plotly_chart(
    scatter,
    use_container_width=True
)

st.divider()

# =====================================================
# CORRELATION HEATMAP
# =====================================================

st.subheader("🔥 Correlation Heatmap")

numeric_df = filtered_df.select_dtypes(include="number")

corr = numeric_df.corr()

fig, ax = plt.subplots(figsize=(12, 7))

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    ax=ax
)

st.pyplot(fig)

st.divider()

# =====================================================
# TOP 10 HIGHEST PAID EMPLOYEES
# =====================================================

st.subheader("🏆 Top 10 Highest Paid Employees")

top_salary = (

    filtered_df

    .sort_values(
        by="MonthlyIncome",
        ascending=False
    )

    [[
        "EmployeeNumber",
        "Department",
        "JobRole",
        "MonthlyIncome"
    ]]

    .head(10)

)

st.dataframe(
    top_salary,
    use_container_width=True
)

st.divider()

# =====================================================
# DEPARTMENT WISE AVERAGE SALARY
# =====================================================

salary_department = (

    filtered_df

    .groupby("Department")["MonthlyIncome"]

    .mean()

    .reset_index()

)

fig = px.bar(

    salary_department,

    x="Department",

    y="MonthlyIncome",

    color="Department",

    title="Average Salary by Department"

)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# =====================================================
# EXPERIENCE LEVEL
# =====================================================

experience = (

    filtered_df

    .groupby("Experience Level")

    .size()

    .reset_index(name="Employees")

)

fig = px.pie(

    experience,

    names="Experience Level",

    values="Employees",

    title="Experience Level Distribution"

)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# =====================================================
# AGE GROUP
# =====================================================

age_group = (

    filtered_df

    .groupby("Age Group")

    .size()

    .reset_index(name="Employees")

)

fig = px.bar(

    age_group,

    x="Age Group",

    y="Employees",

    color="Age Group",

    title="Age Group Distribution"

)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# =====================================================
# DOWNLOAD FILTERED DATA
# =====================================================

st.divider()

st.subheader("📥 Download Filtered Dataset")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV",
    data=csv,
    file_name="Filtered_HR_Data.csv",
    mime="text/csv"
)

# =====================================================
# DOWNLOAD REPORT
# =====================================================

try:
    with open(
        "reports/hr_business_report.txt",
        "r",
        encoding="utf-8"
    ) as file:

        report = file.read()

    st.download_button(
        label="📄 Download HR Report",
        data=report,
        file_name="HR_Report.txt",
        mime="text/plain"
    )

except:
    st.info("Generate Report First.")

# =====================================================
# DATASET PREVIEW
# =====================================================

st.divider()

st.subheader("📋 Dataset Preview")

st.dataframe(
    filtered_df.head(20),
    use_container_width=True
)

st.write("Rows :", filtered_df.shape[0])

st.write("Columns :", filtered_df.shape[1])

st.divider()

st.markdown(
"""
---
### 👨‍💻 Developed by Pawan Kumawat

**HR Analytics Dashboard**

Python | Pandas | Plotly | Streamlit

2026
"""
)