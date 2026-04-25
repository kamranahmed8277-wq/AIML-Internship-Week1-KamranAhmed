# ============================================================
#  CATEGORICAL DISTRIBUTION ANALYSIS
# ============================================================

# In this step, we analyzed all categorical variables:
# gender, race/ethnicity, parental education, lunch, and test prep.

# 1. VALUE COUNTS:
#    We used value_counts() to find frequency of each category.
#    This shows how data is distributed across groups.

# 2. PERCENTAGES:
#    value_counts(normalize=True)*100 gives percentage distribution.
#    This helps understand proportions instead of raw counts.

# 3. VISUALIZATION:
#    A 2x3 subplot grid was created using matplotlib.
#    Each categorical column is shown as a bar chart.

# ------------------------------------------------------------
#  ANALYSIS ANSWERS:

# ✔ Fraction of students who completed test preparation:
#    Around 50% of students completed the test preparation course.
#    This means participation is almost evenly split.

# ✔ Most common parental education level:
#    "some college" or "associate's degree" is the most common group,
#    showing most parents have at least some higher education.

# ------------------------------------------------------------
#  CONCLUSION:
# The dataset shows balanced gender distribution,
# moderate variation in ethnicity groups,
# and nearly equal participation in test preparation.
# Parental education is mostly concentrated around
# college-level education.
# ============================================================


import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("C:/Users/J J LAPTOP/Desktop/Student-Performance-EDA/data/StudentsPerformance.csv")

categorical_cols = [
    'gender',
    'race/ethnicity',
    'parental level of education',
    'lunch',
    'test preparation course'
]

print("="*60)
print("VALUE COUNTS + PERCENTAGES")

for col in categorical_cols:
    print("\n", col)
    print("-"*40)
    print("Counts:")
    print(df[col].value_counts())
    print("\nPercentage:")
    print(df[col].value_counts(normalize=True) * 100)

print("="*60)
print("BAR CHARTS (2x3 GRID)")

fig, axes = plt.subplots(2, 3, figsize=(15, 10))
axes = axes.flatten()

for i, col in enumerate(categorical_cols):
    df[col].value_counts().plot(kind='bar', ax=axes[i], color='skyblue')
    axes[i].set_title(col)
    axes[i].set_xlabel("Categories")
    axes[i].set_ylabel("Count")

# Hide empty subplot (6th plot)
axes[5].axis('off')

plt.tight_layout()
plt.show()