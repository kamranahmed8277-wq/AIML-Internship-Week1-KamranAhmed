# ============================================================
#  PAIR PLOT MULTI-VARIABLE ANALYSIS
# ============================================================

# In this step, we visualized relationships between multiple
# numerical variables using pair plots.

# ------------------------------------------------------------
#  ANALYSIS — GENDER:

# - Data points for male and female students overlap significantly.
# - No clear boundary or separation between genders.
# - This indicates gender alone is not a strong predictor of scores.

# ------------------------------------------------------------
#  ANALYSIS — PERFORMANCE GRADE:

# - Clear clustering of grades (A, B, C, etc.) is visible.
# - Higher grades (A, B) are concentrated in higher score ranges.
# - Lower grades (D, F) are clustered in lower score regions.

# ------------------------------------------------------------
#  CLASSIFICATION INSIGHT:

# - Performance grades are relatively well separable based on scores.
# - This suggests that a classification model (like logistic regression
#   or decision tree) would perform well in predicting grades.

# - However, gender-based classification would perform poorly
#   due to high overlap.

# ------------------------------------------------------------
#  FINAL CONCLUSION:

# The dataset shows strong separability for performance-based classes,
# making it suitable for machine learning classification tasks.
# However, demographic features like gender alone are not sufficient
# for accurate prediction.

# ============================================================

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("C:/Users/J J LAPTOP/Desktop/Student-Performance-EDA/data/StudentsPerformance.csv")

# ============================================================
#  FEATURE (ensure exists if running separately)
# ============================================================

df['average_score'] = (df['math score'] + df['reading score'] + df['writing score']) / 3

# If not already created in Step 11
def assign_grade(avg):
    if avg >= 80:
        return 'A'
    elif avg >= 70:
        return 'B'
    elif avg >= 60:
        return 'C'
    elif avg >= 50:
        return 'D'
    else:
        return 'F'

df['performance_grade'] = df['average_score'].apply(assign_grade)

# Columns for pairplot
cols = ['math score', 'reading score', 'writing score', 'average_score']

# ============================================================
#  PAIRPLOT — BY GENDER
# ============================================================

pairplot1 = sns.pairplot(
    df[cols + ['gender']],
    hue='gender',
    plot_kws=dict(alpha=0.5)
)

pairplot1.fig.suptitle("Pair Plot of Scores by Gender", y=1.02)
pairplot1.savefig("pairplot_scores.png", dpi=150)

plt.show()

# ============================================================
#  PAIRPLOT — BY PERFORMANCE GRADE
# ============================================================

pairplot2 = sns.pairplot(
    df[cols + ['performance_grade']],
    hue='performance_grade',
    plot_kws=dict(alpha=0.5)
)

pairplot2.fig.suptitle("Pair Plot of Scores by Performance Grade", y=1.02)
pairplot2.savefig("pairplot_grades.png", dpi=150)

plt.show()

# Are classes visually separable?
# Gender →  No (overlap)
# Performance grade →  Yes (clear clusters)
# What does this mean for ML?
# Grade prediction → Good model possible
# Gender prediction → Weak model