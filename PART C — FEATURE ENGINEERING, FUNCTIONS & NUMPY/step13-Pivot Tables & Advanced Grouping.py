# ============================================================
#  PIVOT TABLE & INTERSECTION ANALYSIS
# ============================================================

# In this step, we analyzed how multiple variables interact
# using pivot tables and heatmaps.

# ------------------------------------------------------------
#  ANALYSIS: GENDER vs PARENTAL EDUCATION

# - Across almost all parental education levels, females tend
#   to have slightly higher average scores than males.

# - The gender gap is present but not extremely large,
#   usually around 2–5 points difference.

# - For higher education levels (bachelor's, master's),
#   both genders perform better overall, but females still
#   maintain a small advantage.

# - In lower education categories (high school, some high school),
#   the gap becomes smaller, indicating performance is more similar.

# ------------------------------------------------------------
#  KEY INSIGHT:

# The gender gap does NOT change drastically across parental
# education levels — it remains relatively consistent.

# However, parental education has a stronger impact on overall
# performance than gender differences.

# ------------------------------------------------------------
#  FINAL CONCLUSION:

# While females generally outperform males slightly,
# the effect of parental education on scores is much more significant.
# Students from higher-educated families perform better regardless of gender.

# ============================================================

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("C:/Users/J J LAPTOP/Desktop/Student-Performance-EDA/data/StudentsPerformance.csv")

# Ensure average_score exists
df['average_score'] = (df['math score'] + df['reading score'] + df['writing score']) / 3

# ============================================================
#  PIVOT TABLE 1: Parental Education vs Gender
# ============================================================

pivot1 = pd.pivot_table(
    df,
    values='average_score',
    index='parental level of education',
    columns='gender',
    aggfunc='mean'
).round(2)

print("="*60)
print("PIVOT TABLE: PARENTAL EDUCATION vs GENDER")
print(pivot1)

# Heatmap 1
plt.figure(figsize=(8, 5))
sns.heatmap(pivot1, annot=True, fmt=".2f", cmap="coolwarm", linewidths=0.5)

plt.title("Average Score by Parental Education & Gender")
plt.xlabel("Gender")
plt.ylabel("Parental Education")
plt.tight_layout()
plt.show()

# ============================================================
#  PIVOT TABLE 2: Race/Ethnicity vs Test Prep (Math Score)
# ============================================================

pivot2 = pd.pivot_table(
    df,
    values='math score',
    index='race/ethnicity',
    columns='test preparation course',
    aggfunc='mean'
).round(2)

print("="*60)
print("PIVOT TABLE: RACE vs TEST PREP (MATH SCORE)")
print(pivot2)

# Heatmap 2
plt.figure(figsize=(8, 5))
sns.heatmap(pivot2, annot=True, fmt=".2f", cmap="Blues", linewidths=0.5)

plt.title("Math Score by Race & Test Preparation")
plt.xlabel("Test Preparation")
plt.ylabel("Race/Ethnicity")
plt.tight_layout()
plt.show()