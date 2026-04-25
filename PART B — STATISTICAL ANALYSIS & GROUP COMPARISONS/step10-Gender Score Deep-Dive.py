# ============================================================
#  GENDER SCORE DEEP-DIVE ANALYSIS
# ============================================================

# In this step, we compared male and female performance
# using overlapping histograms and percentage analysis.

# 1. HISTOGRAM INSIGHT:
#    - Reading and writing distributions for females are shifted
#      towards higher scores.
#    - Math scores are more balanced between genders.

# 2. PERCENTAGE ABOVE 70:
#    - Females have a significantly higher percentage in reading
#      and writing compared to males.
#    - In math, the difference is smaller and sometimes males
#      perform slightly better.

# ------------------------------------------------------------
#  KEY FINDINGS:

#  Females outperform males in:
#    - Reading
#    - Writing

#   Math performance:
#    - More balanced
#    - Slight advantage may vary

# ------------------------------------------------------------
#  GAP ANALYSIS:

# - Reading & Writing gaps are noticeable (often 15–25%)
# - Math gap is small or minimal

# ------------------------------------------------------------
#  POSSIBLE EXPLANATIONS:

# - Females may have stronger language and comprehension skills
# - Reading habits and study patterns may differ
# - Social and educational factors can influence performance
# - Math relies more on logical reasoning, reducing gender gap

# ------------------------------------------------------------
#  FINAL CONCLUSION:

# Gender differences are subject-specific.
# Females show strong advantage in language-based subjects,
# while math performance is relatively equal.

# ============================================================

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("C:/Users/J J LAPTOP/Desktop/Student-Performance-EDA/data/StudentsPerformance.csv")

subjects = ['math score', 'reading score', 'writing score']

# ============================================================
#  OVERLAPPING HISTOGRAMS (ONLY ONCE)
# ============================================================

for subject in subjects:
    plt.figure(figsize=(6, 4))
    plt.hist(df[df['gender'] == 'male'][subject], alpha=0.6, label='Male')
    plt.hist(df[df['gender'] == 'female'][subject], alpha=0.6, label='Female')

    plt.title(f"{subject} Distribution by Gender")
    plt.xlabel("Score")
    plt.ylabel("Frequency")
    plt.legend()
    plt.show()

# ============================================================
#  PERCENTAGE ABOVE 70
# ============================================================

result = []

for subject in subjects:
    male_total = len(df[df['gender'] == 'male'])
    female_total = len(df[df['gender'] == 'female'])

    male_above_70 = len(df[(df['gender'] == 'male') & (df[subject] > 70)])
    female_above_70 = len(df[(df['gender'] == 'female') & (df[subject] > 70)])

    male_percent = (male_above_70 / male_total) * 100
    female_percent = (female_above_70 / female_total) * 100

    result.append([male_percent, female_percent])

summary_df = pd.DataFrame(
    result,
    index=subjects,
    columns=['Male % (>70)', 'Female % (>70)']
)

#  FORCE CLEAR OUTPUT
print("\n" + "=" * 60)
print("PERCENTAGE OF STUDENTS SCORING ABOVE 70\n")
print(summary_df.round(2).to_string())