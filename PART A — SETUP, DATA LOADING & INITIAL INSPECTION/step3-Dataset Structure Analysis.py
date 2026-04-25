# ============================================================
#  DATASET STRUCTURE ANALYSIS
# ============================================================

# In this step, we analyzed the structure of the dataset using pandas functions.

# 1. df.shape:
#    Shows total number of rows and columns.
#    Example: (1000, 8) means 1000 records and 8 features.

# 2. df.info():
#    Provides summary including:
#    - Column names
#    - Data types
#    - Non-null values
#    Helps identify missing data and overall dataset health.

# 3. df.dtypes:
#    Displays data type of each column.
#    - object → categorical data
#    - int64/float64 → numerical data

# 4. df.columns.tolist():
#    Lists all column names for easy reference.

# 5. Categorical vs Numerical Columns:
#    - Categorical columns: text-based data (e.g., gender, lunch)
#    - Numerical columns: numeric scores (math, reading, writing)

# ------------------------------------------------------------
#  CONCLUSION:
# The dataset is well-structured and contains both categorical
# and numerical features, making it suitable for further
# analysis, visualization, and machine learning tasks.
# ============================================================



import pandas as pd

# Load dataset
df = pd.read_csv(r"C:\Users\J J LAPTOP\Desktop\Student-Performance-EDA\data\StudentsPerformance.csv")

print("="*60)
print("SHAPE OF DATASET (ROWS, COLUMNS)")
print(df.shape)

print("="*60)
print("DATASET INFO")
df.info()

print("="*60)
print("DATA TYPES OF EACH COLUMN")
print(df.dtypes)

print("="*60)
print("COLUMN NAMES")
print(df.columns.tolist())

print("="*60)
print("CATEGORICAL VS NUMERICAL COLUMNS")

categorical_cols = df.select_dtypes(include=['object', 'str']).columns
numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns

print("Categorical Columns:", len(categorical_cols))
print(list(categorical_cols))

print("Numerical Columns:", len(numerical_cols))
print(list(numerical_cols))