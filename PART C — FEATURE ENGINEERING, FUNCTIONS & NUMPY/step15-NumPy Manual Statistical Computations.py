# ============================================================
#  NUMPY STATISTICAL ANALYSIS
# ============================================================

# In this step, we performed statistical computations using only NumPy,
# without relying on pandas built-in functions.

# ------------------------------------------------------------
#  BASIC STATISTICS:

# - Reading has the highest average score (~69),
#   followed by writing (~68) and math (~66).

# - Standard deviation is similar across subjects,
#   indicating comparable variability in scores.

# ------------------------------------------------------------
#  Z-SCORE ANALYSIS:

# - Only a small number of students have z-scores beyond ±2,
#   meaning extreme high/low performers are rare.

# - Most students fall within the normal range,
#   indicating a roughly normal distribution.

# ------------------------------------------------------------
#  PERCENTILES:

# - Median (P50) values align with earlier findings (~66–70 range).
# - Top performers (P90) score near 85–90 across subjects.
# - This shows a gradual distribution without sharp jumps.

# ------------------------------------------------------------
#  TOP PERFORMERS:

# - Using np.argsort(), we identified top 10 math scorers.
# - These represent the highest-performing students in math.

# ------------------------------------------------------------
#  PASS RATE:

# - Writing has the highest pass rate (>70), followed by reading.
# - Math has the lowest pass rate, confirming it is the most challenging subject.

# ------------------------------------------------------------
#  FINAL CONCLUSION:

# NumPy computations confirm earlier findings from pandas analysis.
# The dataset shows consistent performance trends:
# - Reading & writing outperform math
# - Most students fall within average range
# - Extreme performers are limited

# ============================================================

import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("C:/Users/J J LAPTOP/Desktop/Student-Performance-EDA/data/StudentsPerformance.csv")

# ============================================================
#  EXTRACT ARRAYS
# ============================================================

math_scores = df['math score'].values
reading_scores = df['reading score'].values
writing_scores = df['writing score'].values

subjects = {
    "Math": math_scores,
    "Reading": reading_scores,
    "Writing": writing_scores
}

# ============================================================
# (a) BASIC STATS USING NUMPY
# ============================================================

print("=" * 60)
print("NUMPY STATISTICS")

for name, arr in subjects.items():
    print(f"\n{name} Scores:")
    print("Mean:", np.mean(arr))
    print("Median:", np.median(arr))
    print("Std:", np.std(arr))
    print("Variance:", np.var(arr))
    print("Min:", np.min(arr))
    print("Max:", np.max(arr))

# ============================================================
# (b) Z-SCORE ANALYSIS
# ============================================================

print("=" * 60)
print("Z-SCORE ANALYSIS")

for name, arr in subjects.items():
    z_scores = (arr - np.mean(arr)) / np.std(arr)

    high_outliers = np.sum(z_scores > 2)
    low_outliers = np.sum(z_scores < -2)

    print(f"\n{name}:")
    print("Z > +2:", high_outliers)
    print("Z < -2:", low_outliers)

# ============================================================
# (c) PERCENTILES TABLE
# ============================================================

percentiles = [10, 25, 50, 75, 90]
percentile_data = []

for name, arr in subjects.items():
    vals = np.percentile(arr, percentiles)
    percentile_data.append(vals)

percentile_table = pd.DataFrame(
    percentile_data,
    index=["Math", "Reading", "Writing"],
    columns=[f"P{p}" for p in percentiles]
)

print("=" * 60)
print("PERCENTILE TABLE")
print(percentile_table.round(2))

# ============================================================
# (d) TOP 10 MATH SCORERS (INDEX)
# ============================================================

top10_indices = np.argsort(math_scores)[-10:][::-1]

print("=" * 60)
print("TOP 10 MATH SCORERS (INDEX)")
print(top10_indices)

# ============================================================
# (e) PASS/FAIL (SCORE > 70)
# ============================================================

print("=" * 60)
print("PASS RATE (SCORE > 70)")

for name, arr in subjects.items():
    pass_array = (arr > 70).astype(int)
    pass_rate = np.mean(pass_array) * 100

    print(f"{name} Pass Rate: {pass_rate:.2f}%")