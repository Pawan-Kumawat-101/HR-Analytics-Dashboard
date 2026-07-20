import pandas as pd
import numpy as np

# ==========================================
# LOAD CLEAN DATA
# ==========================================

df = pd.read_csv(
    "data/processed/clean_hr_data.csv"
)

print("=" * 60)
print("FEATURE ENGINEERING")
print("=" * 60)

# ==========================================
# AGE GROUP
# ==========================================

df["Age Group"] = pd.cut(

    df["Age"],

    bins=[18,30,40,50,60],

    labels=[
        "Young",
        "Adult",
        "Mid Age",
        "Senior"
    ]
)

# ==========================================
# SALARY LEVEL
# ==========================================

df["Salary Level"] = pd.cut(

    df["MonthlyIncome"],

    bins=[0,5000,10000,15000,25000],

    labels=[
        "Low",
        "Medium",
        "High",
        "Very High"
    ]
)

# ==========================================
# EXPERIENCE LEVEL
# ==========================================

df["Experience Level"] = pd.cut(

    df["YearsAtCompany"],

    bins=[-1,2,5,10,40],

    labels=[
        "Fresher",
        "Junior",
        "Mid Level",
        "Senior"
    ]
)

# ==========================================
# ATTRITION FLAG
# ==========================================

df["Attrition Flag"] = np.where(

    df["Attrition"] == "Yes",

    1,

    0

)

# ==========================================
# OVERTIME FLAG
# ==========================================

df["OverTime Flag"] = np.where(

    df["OverTime"] == "Yes",

    1,

    0

)

# ==========================================
# SHOW NEW COLUMNS
# ==========================================

print("\nNew Columns")

print(df[

    [

        "Age",

        "Age Group",

        "MonthlyIncome",

        "Salary Level",

        "YearsAtCompany",

        "Experience Level",

        "Attrition",

        "Attrition Flag",

        "OverTime",

        "OverTime Flag"

    ]

].head())

# ==========================================
# SAVE DATA
# ==========================================

df.to_csv(

    "data/processed/hr_feature_engineered.csv",

    index=False

)

print("\nFeature Engineering Completed Successfully ✅")