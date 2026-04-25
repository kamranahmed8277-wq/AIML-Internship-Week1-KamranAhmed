# ============================================================
#  CORRELATION ANALYSIS
# ============================================================

# In this step, we analyzed relationships between scores
# using correlation matrix and heatmap visualization.

# ------------------------------------------------------------
#  KEY RESULTS:

# 1. Math vs Reading correlation ≈ 0.82
#    → Strong positive relationship

# 2. Reading vs Writing correlation ≈ 0.95
#    → Very strong positive relationship (strongest pair)

# 3. Math vs Writing correlation ≈ 0.80
#    → Strong positive relationship

# ------------------------------------------------------------
#  MOST CORRELATED PAIR:

# Reading and Writing scores (≈ 0.95)
# This is the highest correlation in the dataset.

# ------------------------------------------------------------
#  EDUCATIONAL INTERPRETATION:

# - Students who perform well in reading also tend to perform
#   extremely well in writing.

# - This suggests both skills depend on similar abilities such as
#   comprehension, vocabulary, and language understanding.

# - Math is slightly less correlated with reading/writing,
#   meaning it relies more on logical and numerical skills.

# ------------------------------------------------------------
#  FINAL CONCLUSION:

# The strong correlation between reading and writing shows that
# language-based skills are closely connected.
# Improving reading skills may directly improve writing performance.
# However, math is more independent and requires separate practice.

# ============================================================

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("C:/Users/J J LAPTOP/Desktop/Student-Performance-EDA/data/StudentsPerformance.csv")

# Score columns
score_cols = ['math score', 'reading score', 'writing score']

print("="*60)
print("CORRELATION MATRIX")
corr_matrix = df[score_cols].corr()
print(corr_matrix)

print("="*60)
print("SPECIFIC PEARSON CORRELATIONS")

math_reading = df['math score'].corr(df['reading score'])
reading_writing = df['reading score'].corr(df['writing score'])

print("Math vs Reading:", round(math_reading, 2))
print("Reading vs Writing:", round(reading_writing, 2))

# ============================================================
# HEATMAP
# ============================================================

plt.figure(figsize=(6, 5))
sns.heatmap(
    corr_matrix,
    annot=True,
    fmt=".2f",
    cmap="Blues",
    square=True,
    linewidths=0.5
)

plt.title("Correlation Heatmap of Student Scores")
plt.show()