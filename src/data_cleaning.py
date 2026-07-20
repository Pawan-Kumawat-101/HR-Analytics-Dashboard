import pandas as pd

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv(
    "data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv"
)

print("=" * 60)
print("HR DATA CLEANING")
print("=" * 60)

# ==========================================
# MISSING VALUES
# ==========================================

print("\nMissing Values")
print(df.isnull().sum())

print("\nTotal Missing Values")
print(df.isnull().sum().sum())

# ==========================================
# DUPLICATES
# ==========================================

print("\nDuplicate Rows")
print(df.duplicated().sum())

# Remove duplicates (if any)

df = df.drop_duplicates()

print("\nDuplicate Rows After Cleaning")
print(df.duplicated().sum())

# ==========================================
# DATA TYPES
# ==========================================

print("\nData Types")
print(df.dtypes)

# ==========================================
# UNIQUE VALUES
# ==========================================

print("\nUnique Values in Each Column")

print(df.nunique())

# ==========================================
# ATTRITION DISTRIBUTION
# ==========================================

print("\nAttrition Count")

print(df["Attrition"].value_counts())

# ==========================================
# DEPARTMENT DISTRIBUTION
# ==========================================

print("\nDepartment Count")

print(df["Department"].value_counts())

# ==========================================
# JOB ROLE DISTRIBUTION
# ==========================================

print("\nJob Role Count")

print(df["JobRole"].value_counts())

# ==========================================
# GENDER DISTRIBUTION
# ==========================================

print("\nGender Count")

print(df["Gender"].value_counts())

# ==========================================
# OVERTIME DISTRIBUTION
# ==========================================

print("\nOverTime Count")

print(df["OverTime"].value_counts())

# ==========================================
# SAVE CLEAN DATA
# ==========================================

df.to_csv(
    "data/processed/clean_hr_data.csv",
    index=False
)

print("\n✅ Clean Dataset Saved Successfully")