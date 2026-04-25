# =====================================================
# Part A — Step 2: Load and Preview Dataset
# =====================================================

# In this step, we load the dataset using pandas.
# We then preview the data using:
# 1. First 10 rows (head)
# 2. Last 5 rows (tail)
# 3. Random sample of 8 rows
#
# Each row represents a student.
# Each column represents attributes such as gender, parental education,
# lunch type, test preparation course, and exam scores (math, reading, writing).

import pandas as pd

# Load dataset
df = pd.read_csv(r"C:\Users\J J LAPTOP\Desktop\Student-Performance-EDA\data\StudentsPerformance.csv")
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.expand_frame_repr', False)
# Display first 10 rows
print("=" * 60)
print("FIRST 10 ROWS")
print("=" * 60)
print(df.head(10))
# Display last 5 rows
print("=" * 60)
print("LAST 5 ROWS")
print("=" * 60)
print(df.tail(5))

# Display random sample of 8 rows
print("=" * 60)
print("RANDOM SAMPLE (8 ROWS)")
print("=" * 60)
print(df.sample(8, random_state=42))