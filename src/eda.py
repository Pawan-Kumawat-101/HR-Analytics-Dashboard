import pandas as pd

# ==========================================
# LOAD CLEAN DATA
# ==========================================

df = pd.read_csv(
    "data/processed/clean_hr_data.csv"
)

print("=" * 60)
print("HR ANALYTICS REPORT")
print("=" * 60)

# ==========================================
# BASIC KPI
# ==========================================

print("\n👨 Total Employees")

print(len(df))

# ==========================================
# ATTRITION
# ==========================================

attrition_count = df["Attrition"].value_counts()

print("\n🚪 Attrition Count")

print(attrition_count)

attrition_rate = (
    (df["Attrition"] == "Yes").mean()
) * 100

print(f"\nAttrition Rate : {attrition_rate:.2f}%")

# ==========================================
# MONTHLY INCOME
# ==========================================

print("\n💰 Monthly Income")

print(f"Average : ₹{df['MonthlyIncome'].mean():,.2f}")

print(f"Maximum : ₹{df['MonthlyIncome'].max():,.2f}")

print(f"Minimum : ₹{df['MonthlyIncome'].min():,.2f}")

# ==========================================
# AGE
# ==========================================

print("\n🎂 Age")

print(f"Average Age : {df['Age'].mean():.2f}")

print(f"Youngest : {df['Age'].min()}")

print(f"Oldest : {df['Age'].max()}")

# ==========================================
# DEPARTMENT
# ==========================================

department = (
    df.groupby("Department")
      .size()
      .sort_values(ascending=False)
)

print("\n🏢 Employees by Department")

print(department)

# ==========================================
# GENDER
# ==========================================

gender = (
    df["Gender"]
      .value_counts()
)

print("\n👨 Male vs Female")

print(gender)

# ==========================================
# EDUCATION
# ==========================================

education = (
    df["EducationField"]
      .value_counts()
)

print("\n🎓 Education")

print(education)

# ==========================================
# JOB ROLE
# ==========================================

job = (
    df["JobRole"]
      .value_counts()
)

print("\n💼 Job Roles")

print(job)

# ==========================================
# OVERTIME
# ==========================================

overtime = (
    df["OverTime"]
      .value_counts()
)

print("\n⏰ Overtime")

print(overtime)

# ==========================================
# JOB SATISFACTION
# ==========================================

satisfaction = (
    df.groupby("JobSatisfaction")
      .size()
)

print("\n😊 Job Satisfaction")

print(satisfaction)

# ==========================================
# YEARS AT COMPANY
# ==========================================

print("\n📈 Experience")

print(df["YearsAtCompany"].describe())

print("\nEDA Completed Successfully ✅")