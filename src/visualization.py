import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# LOAD FEATURE ENGINEERED DATA
# ==========================================

df = pd.read_csv(
    "data/processed/hr_feature_engineered.csv"
)

os.makedirs("graphs", exist_ok=True)

# ==========================================
# STYLE
# ==========================================

sns.set_style("whitegrid")

# ==========================================
# 1. DEPARTMENT WISE EMPLOYEES
# ==========================================

plt.figure(figsize=(8,5))

sns.countplot(
    data=df,
    x="Department"
)

plt.title("Employees by Department")

plt.tight_layout()

plt.savefig("graphs/department.png")

plt.show()

# ==========================================
# 2. GENDER DISTRIBUTION
# ==========================================

gender = df["Gender"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    gender,
    labels=gender.index,
    autopct="%1.1f%%"
)

plt.title("Gender Distribution")

plt.savefig("graphs/gender.png")

plt.show()

# ==========================================
# 3. AGE DISTRIBUTION
# ==========================================

plt.figure(figsize=(8,5))

sns.histplot(
    data=df,
    x="Age",
    bins=15,
    kde=True
)

plt.title("Age Distribution")

plt.savefig("graphs/age.png")

plt.show()

# ==========================================
# 4. MONTHLY INCOME
# ==========================================

plt.figure(figsize=(8,5))

sns.boxplot(
    data=df,
    x="MonthlyIncome"
)

plt.title("Monthly Income")

plt.savefig("graphs/salary_box.png")

plt.show()

# ==========================================
# 5. ATTRITION
# ==========================================

plt.figure(figsize=(7,5))

sns.countplot(
    data=df,
    x="Attrition"
)

plt.title("Attrition Count")

plt.savefig("graphs/attrition.png")

plt.show()

# ==========================================
# 6. OVERTIME
# ==========================================

plt.figure(figsize=(8,5))

sns.countplot(
    data=df,
    x="OverTime",
    hue="Attrition"
)

plt.title("OverTime vs Attrition")

plt.savefig("graphs/overtime_attrition.png")

plt.show()

# ==========================================
# 7. JOB SATISFACTION
# ==========================================

plt.figure(figsize=(8,5))

sns.countplot(
    data=df,
    x="JobSatisfaction"
)

plt.title("Job Satisfaction")

plt.savefig("graphs/job_satisfaction.png")

plt.show()

print("\nGraphs Saved Successfully ✅")