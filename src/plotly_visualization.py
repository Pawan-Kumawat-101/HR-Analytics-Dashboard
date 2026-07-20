import pandas as pd
import plotly.express as px

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv(
    "data/processed/hr_feature_engineered.csv"
)

# ==========================================
# 1. DEPARTMENT WISE EMPLOYEES
# ==========================================

department = (
    df.groupby("Department")
      .size()
      .reset_index(name="Employees")
)

fig = px.bar(
    department,
    x="Department",
    y="Employees",
    color="Department",
    title="Department Wise Employees"
)

fig.show()

# ==========================================
# 2. GENDER DISTRIBUTION
# ==========================================

gender = (
    df.groupby("Gender")
      .size()
      .reset_index(name="Employees")
)

fig = px.pie(
    gender,
    names="Gender",
    values="Employees",
    title="Gender Distribution"
)

fig.show()

# ==========================================
# 3. AGE DISTRIBUTION
# ==========================================

fig = px.histogram(
    df,
    x="Age",
    nbins=20,
    color="Gender",
    title="Age Distribution"
)

fig.show()

# ==========================================
# 4. MONTHLY INCOME
# ==========================================

fig = px.box(
    df,
    x="Department",
    y="MonthlyIncome",
    color="Department",
    title="Department Wise Salary"
)

fig.show()

# ==========================================
# 5. ATTRITION
# ==========================================

attrition = (
    df.groupby("Attrition")
      .size()
      .reset_index(name="Employees")
)

fig = px.bar(
    attrition,
    x="Attrition",
    y="Employees",
    color="Attrition",
    title="Attrition Count"
)

fig.show()

# ==========================================
# 6. OVERTIME VS ATTRITION
# ==========================================

fig = px.histogram(
    df,
    x="OverTime",
    color="Attrition",
    barmode="group",
    title="OverTime vs Attrition"
)

fig.show()

# ==========================================
# 7. SCATTER
# ==========================================

fig = px.scatter(
    df,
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

fig.show()

# print("\nPlotly Visualization Completed Successfully ✅")