# ============================================================
# 📊 GROUP MEAN SCORE ANALYSIS
# ============================================================

# In this step, we used groupby() to compare average scores
# across different categorical groups.

# We analyzed:
# - Gender
# - Race/Ethnicity
# - Parental Education
# - Lunch Type
# - Test Preparation Course

# ------------------------------------------------------------
#  KEY INSIGHT: PARENTAL EDUCATION IMPACT

# Students with higher parental education levels tend to score better:

# - Master's degree students:
#   Math ≈ 70.2, Reading ≈ 75.4, Writing ≈ 75.7

# - High school parents:
#   Math ≈ 62.1, Reading ≈ 65.5, Writing ≈ 63.1

#  Difference:
# Around 8–12 points higher scores for students whose parents
# have higher education levels.

# ------------------------------------------------------------
#  CONCLUSION:

# Yes, parental education has a clear impact on student performance.
# Higher parental education is associated with better average scores
# in math, reading, and writing.

# ============================================================

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("C:/Users/J J LAPTOP/Desktop/Student-Performance-EDA/data/StudentsPerformance.csv")

print("="*60)
print("MEAN SCORES BY GENDER")
print(df.groupby('gender')[['math score', 'reading score', 'writing score']].mean().round(2))

print("="*60)
print("MEAN SCORES BY RACE/ETHNICITY")
print(df.groupby('race/ethnicity')[['math score', 'reading score', 'writing score']].mean().round(2))

print("="*60)
print("MEAN SCORES BY PARENTAL EDUCATION")
parent_edu = df.groupby('parental level of education')[['math score', 'reading score', 'writing score']].mean().round(2)
print(parent_edu)

print("="*60)
print("MEAN SCORES BY LUNCH TYPE")
print(df.groupby('lunch')[['math score', 'reading score', 'writing score']].mean().round(2))

print("="*60)
print("MEAN SCORES BY TEST PREP COURSE")
print(df.groupby('test preparation course')[['math score', 'reading score', 'writing score']].mean().round(2))

# ============================================================
#  GROUPED BAR CHART (Parental Education vs Scores)
# ============================================================

parent_edu.plot(kind='bar', figsize=(14, 6))

plt.title("Parental Education vs Student Scores")
plt.xlabel("Parental Education Level")
plt.ylabel("Average Score")
plt.xticks(rotation=45)
plt.legend(title="Subjects")
plt.tight_layout()
plt.show()