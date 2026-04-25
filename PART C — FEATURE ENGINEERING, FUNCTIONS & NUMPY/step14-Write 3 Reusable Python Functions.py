# ============================================================
#  FUNCTION-BASED ANALYSIS
# ============================================================

# In this step, we created reusable Python functions
# to simplify and modularize our analysis.

# 1. score_summary():
#    Provides quick statistical overview of any score column.

# 2. plot_distribution():
#    Visualizes score distribution along with mean line.

# 3. compare_groups():
#    Compares performance across categories with both
#    mean score and percentage above 70.

# ------------------------------------------------------------
#  KEY BENEFITS:

# - Reduces code repetition
# - Improves readability and maintainability
# - Makes analysis reusable for other datasets

# ------------------------------------------------------------
# CONCLUSION:

# Using functions allows scalable and efficient data analysis.
# This approach is essential in real-world data science projects.

# ============================================================
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("C:/Users/J J LAPTOP/Desktop/Student-Performance-EDA/data/StudentsPerformance.csv")

# ============================================================
#  FUNCTION (a): score_summary
# ============================================================

def score_summary(df, col):
    """
    Returns summary statistics for a given score column.

    Parameters:
    df (DataFrame): Input dataset
    col (str): Column name (e.g., 'math score')

    Returns:
    dict: mean, median, std, min, max, pct_above_70
    """
    return {
        "mean": df[col].mean(),
        "median": df[col].median(),
        "std": df[col].std(),
        "min": df[col].min(),
        "max": df[col].max(),
        "pct_above_70": (df[df[col] > 70].shape[0] / len(df)) * 100
    }

# ============================================================
#  FUNCTION (b): plot_distribution
# ============================================================

def plot_distribution(df, col, color):
    """
    Plots histogram with mean line and KDE curve.

    Parameters:
    df (DataFrame): Input dataset
    col (str): Column name
    color (str): Color for histogram
    """
    plt.figure(figsize=(6, 4))

    # Histogram
    plt.hist(df[col], bins=20, alpha=0.7, color=color)

    # Mean line
    mean_val = df[col].mean()
    plt.axvline(mean_val, linestyle='dashed', linewidth=2, label=f"Mean: {mean_val:.2f}")

    # Labels
    plt.title(f"Distribution of {col}")
    plt.xlabel("Score")
    plt.ylabel("Frequency")
    plt.legend()

    plt.show()

# ============================================================
# FUNCTION (c): compare_groups
# ============================================================

def compare_groups(df, group_col, score_col):
    """
    Returns group-wise mean scores and percentage above 70.

    Parameters:
    df (DataFrame): Input dataset
    group_col (str): Column to group by (e.g., 'gender')
    score_col (str): Score column (e.g., 'math score')

    Returns:
    DataFrame: Sorted by mean score with pct_above_70
    """
    group_mean = df.groupby(group_col)[score_col].mean()

    pct_above_70 = df.groupby(group_col).apply(
        lambda x: (x[x[score_col] > 70].shape[0] / len(x)) * 100
    )

    result = pd.DataFrame({
        "mean_score": group_mean,
        "pct_above_70": pct_above_70
    })

    return result.sort_values(by="mean_score", ascending=False).round(2)

# ============================================================
#  FUNCTION CALLS
# ============================================================

print("="*60)
print("SCORE SUMMARY (MATH)")
print(score_summary(df, 'math score'))

print("="*60)
print("SCORE SUMMARY (READING)")
print(score_summary(df, 'reading score'))

# Plot distributions
plot_distribution(df, 'math score', 'skyblue')
plot_distribution(df, 'reading score', 'orange')

print("="*60)
print("GROUP COMPARISON (GENDER - MATH)")
print(compare_groups(df, 'gender', 'math score'))

print("="*60)
print("GROUP COMPARISON (TEST PREP - READING)")
print(compare_groups(df, 'test preparation course', 'reading score'))