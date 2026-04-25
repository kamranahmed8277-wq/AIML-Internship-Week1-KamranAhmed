# ============================================================
#  MISSING VALUE & DUPLICATE ANALYSIS
# ============================================================

# In this step, we checked the dataset for missing values
# and duplicate records to evaluate data quality.

# 1. Missing Values:
#    Using df.isnull().sum(), we found that all columns have 0 missing values.
#    The percentage calculation also confirms 0% missing data in the dataset.

# 2. Duplicate Records:
#    Using df.duplicated().sum(), we found that there are no duplicate rows.
#    This means each record in the dataset is unique.

# 3. Data Visualization:
#    A bar chart was created to visually confirm missing values per column.
#    All bars show zero, verifying that the dataset is complete.

# ------------------------------------------------------------
# 🔎 CONCLUSION:
# The dataset is clean, with no missing values and no duplicate records.
# This makes it reliable for further analysis and modeling.

# If missing values were present:
# - We could fill them using mean/median (for numerical data)
# - Use mode or most frequent value (for categorical data)
# - Or remove rows/columns if missing data is too large

# ============================================================



import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(r"C:\Users\J J LAPTOP\Desktop\Student-Performance-EDA\data\StudentsPerformance.csv")

print("="*60)
print("MISSING VALUES COUNT")
missing_count = df.isnull().sum()
print(missing_count)

print("="*60)
print("MISSING VALUES PERCENTAGE")
missing_percent = (df.isnull().sum() / len(df)) * 100
print(missing_percent)

print("="*60)
print("DUPLICATE ROWS")
duplicate_count = df.duplicated().sum()
print("Total Duplicates:", duplicate_count)

print("="*60)
print("BAR CHART: MISSING VALUES PER COLUMN")

missing_count.plot(kind='bar')
plt.title("Missing Values Per Column")
plt.xlabel("Columns")
plt.ylabel("Count")
plt.xticks(rotation=30)
plt.grid(axis='y')  # adds grid for clarity
plt.tight_layout()
plt.show()