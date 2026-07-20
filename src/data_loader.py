import pandas as pd

# ==========================================
# LOAD DATASET
# ==========================================

df = pd.read_csv(
    "data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv"
)

print("=" * 50)
print("HR ANALYTICS DATASET")
print("=" * 50)

# ==========================================
# FIRST 5 ROWS
# ==========================================

print("\nFirst 5 Rows")
print(df.head())

# ==========================================
# LAST 5 ROWS
# ==========================================

print("\nLast 5 Rows")
print(df.tail())

# ==========================================
# SHAPE
# ==========================================

print("\nDataset Shape")
print(df.shape)

# ==========================================
# COLUMN NAMES
# ==========================================

print("\nColumns")
print(df.columns)

# ==========================================
# DATA TYPES
# ==========================================

print("\nData Types")
print(df.dtypes)

# ==========================================
# BASIC INFO
# ==========================================

print("\nDataset Info")
df.info()

# ==========================================
# STATISTICS
# ==========================================

print("\nStatistics")
print(df.describe())

# ==========================================
# RANDOM SAMPLE
# ==========================================

print("\nRandom Sample")
print(df.sample(5))