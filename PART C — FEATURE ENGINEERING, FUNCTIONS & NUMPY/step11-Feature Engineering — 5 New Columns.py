# ============================================================
#  FEATURE ENGINEERING ANALYSIS
# ============================================================

# In this step, we created new features to enhance the dataset.

# 1. total_score:
#    Represents overall performance across all subjects.

# 2. average_score:
#    Provides a normalized measure of student performance.

# 3. performance_grade:
#    Categorizes students into A–F grades based on average score.

# 4. high_achiever:
#    Identifies top-performing students (average >= 80).

# 5. lowest_subject:
#    Shows the weakest subject for each student.

# ------------------------------------------------------------
#  INSIGHTS:

# - Grade distribution shows most students fall in B and C categories.
# - Fewer students achieve grade A, indicating high performance is limited.
# - The lowest_subject column helps identify weak areas across students.

# ------------------------------------------------------------
#  CONCLUSION:

# Feature engineering improves dataset usability by adding
# meaningful insights and making it easier to analyze performance patterns.

# ============================================================

import pandas as pd

# Load dataset
df = pd.read_csv("C:/Users/J J LAPTOP/Desktop/Student-Performance-EDA/data/StudentsPerformance.csv")

# ============================================================
#  FEATURE ENGINEERING
# ============================================================

# (a) Total Score
df['total_score'] = df['math score'] + df['reading score'] + df['writing score']

# (b) Average Score
df['average_score'] = df['total_score'] / 3

# (c) Performance Grade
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

# (d) High Achiever
df['high_achiever'] = df['average_score'] >= 80

# (e) Lowest Subject
df['lowest_subject'] = df[['math score', 'reading score', 'writing score']].idxmin(axis=1)

# ============================================================
#  OUTPUT
# ============================================================

print("="*60)
print("FIRST 10 ROWS WITH NEW FEATURES")
print(df.head(10))

print("="*60)
print("GRADE DISTRIBUTION")
print(df['performance_grade'].value_counts())

print("="*60)
print("LOWEST SUBJECT DISTRIBUTION")
print(df['lowest_subject'].value_counts())
