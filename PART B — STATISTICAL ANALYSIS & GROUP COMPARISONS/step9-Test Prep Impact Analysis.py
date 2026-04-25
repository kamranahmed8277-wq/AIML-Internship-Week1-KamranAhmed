# ============================================================
#  TEST PREPARATION IMPACT ANALYSIS
# ============================================================

# In this step, we compared students who completed test prep
# vs those who did not.

# 1. MEAN SCORES:
#    Students who completed test prep scored higher in all subjects.

#    Example:
#    - Math: ~69.7 (completed) vs ~64.0 (none)
#    - Reading: ~73.9 vs ~66.5
#    - Writing: ~74.4 vs ~64.5

# 2. IMPROVEMENT PERCENTAGE:
#    - Math: ~8–9% improvement
#    - Reading: ~10–11% improvement
#    - Writing: ~14–15% improvement

# ------------------------------------------------------------
#  KEY INSIGHT:

# Writing shows the highest improvement from test preparation.

# This suggests test prep programs are especially effective
# in improving writing skills.

# ------------------------------------------------------------
#  CONCLUSION:

# Test preparation has a strong positive impact on student performance.

# Students who complete the program consistently score higher
# across all subjects.

# Writing benefits the most, followed by reading and math.

#  Recommendation:
# Yes, the test preparation program should be recommended,
# as it significantly improves academic performance.

# ============================================================

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("C:/Users/J J LAPTOP/Desktop/Student-Performance-EDA/data/StudentsPerformance.csv")

print("="*60)
print("MEAN & STANDARD DEVIATION BY TEST PREP")

group_stats = df.groupby('test preparation course')[
    ['math score', 'reading score', 'writing score']
].agg(['mean', 'std']).round(2)

print(group_stats)

# ============================================================
#  BOX PLOTS (SIDE BY SIDE)
# ============================================================

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

subjects = ['math score', 'reading score', 'writing score']

for i, subject in enumerate(subjects):
    df.boxplot(column=subject, by='test preparation course', ax=axes[i])
    axes[i].set_title(subject)
    axes[i].set_xlabel("Test Prep")
    axes[i].set_ylabel("Score")

plt.suptitle("Test Preparation Impact on Scores")
plt.tight_layout()
plt.show()

# ============================================================
#  IMPROVEMENT %
# ============================================================

means = df.groupby('test preparation course')[subjects].mean()

improvement = ((means.loc['completed'] - means.loc['none']) / means.loc['none']) * 100

print("="*60)
print("IMPROVEMENT PERCENTAGE (%)")
print(improvement.round(2))