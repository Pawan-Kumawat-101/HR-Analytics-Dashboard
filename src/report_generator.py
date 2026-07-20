import pandas as pd
import os

# Load Data
df = pd.read_csv("data/processed/hr_feature_engineered.csv")

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Basic Statistics
total_employee = len(df)

attrition_rate = (df["Attrition"] == "Yes").mean() * 100

avg_salary = df["MonthlyIncome"].mean()

avg_age = df["Age"].mean()

department = (
    df.groupby("Department")
      .size()
      .sort_values(ascending=False)
)

# Create Report
report = f"""
=========================================
HR ANALYTICS REPORT
=========================================

Total Employees : {total_employee}

Attrition Rate : {attrition_rate:.2f} %

Average Salary : ₹{avg_salary:,.2f}

Average Age : {avg_age:.2f}

=========================================

Department Wise Employees

{department}

=========================================
"""

# Save Report
with open(
    "reports/hr_business_report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(report)

print("Report Generated Successfully ✅")