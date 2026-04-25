# ============================================================
#  DESCRIPTIVE STATISTICS ANALYSIS
# ============================================================

# In this step, we analyzed the numerical features (math, reading, writing scores)
# using both df.describe() and custom statistical calculations.

# 1. df.describe():
#    Provides a quick summary including count, mean, standard deviation,
#    minimum, maximum, and quartiles for all numerical columns.

# 2. Individual Statistics:
#    We calculated:
#    - Mean (average performance)
#    - Median (middle value)
#    - Mode (most frequent score)
#    - Standard Deviation (spread of data)
#    - Variance (data dispersion)
#    - Min & Max values
#    - Range (difference between max and min)

# ------------------------------------------------------------
#  ANALYSIS:

# - Reading scores have the highest average, indicating students perform
#   slightly better in reading compared to math and writing.

# - Math scores show relatively higher variation (spread),
#   meaning performance in math is more inconsistent.

# - Writing and reading scores are closer in mean and median,
#   suggesting similar performance trends.

# - The wide range (especially in math) shows a large gap between
#   lowest and highest scoring students.

# ------------------------------------------------------------
#  CONCLUSION:
# Overall, students perform best in reading, followed by writing,
# while math shows more variability and slightly lower average performance.

# ============================================================

import pandas as pd

# Load dataset
df = pd.read_csv(r"C:\Users\J J LAPTOP\Desktop\Student-Performance-EDA\data\StudentsPerformance.csv")

print("="*60)
print("DESCRIPTIVE STATISTICS (df.describe())")
print(df.describe())

print("="*60)
print("INDIVIDUAL STATISTICS FOR SCORE COLUMNS")

subjects = ['math score', 'reading score', 'writing score']

summary_data = []

for subject in subjects:
    mean = df[subject].mean()
    median = df[subject].median()
    mode = df[subject].mode()[0]
    std = df[subject].std()
    var = df[subject].var()
    min_val = df[subject].min()
    max_val = df[subject].max()
    range_val = max_val - min_val

    summary_data.append([mean, median, mode, std, var, min_val, max_val, range_val])

summary_df = pd.DataFrame(summary_data,
                          index=subjects,
                          columns=['Mean', 'Median', 'Mode', 'Std Dev', 'Variance', 'Min', 'Max', 'Range'])

print("\nFORMATTED SUMMARY TABLE")
print(summary_df)