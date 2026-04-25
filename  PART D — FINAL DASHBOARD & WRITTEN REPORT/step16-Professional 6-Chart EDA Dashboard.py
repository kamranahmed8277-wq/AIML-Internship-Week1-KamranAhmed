## Step 16 — Professional EDA Dashboard

#In this step, we create a 6-chart exploratory data analysis (EDA) dashboard to visualize student performance patterns across gender, race/ethnicity, parental education, and test preparation course.

#The dashboard includes:
#1. Math score distribution by gender
#2. Subject-wise score comparison (boxplot)
#3. Reading vs writing relationship (scatter + regression)
#4. Average scores by race/ethnicity
#5. Average scores by parental education level
#6. Performance grade distribution (pie chart)

#Finally, the dashboard is saved as **eda_dashboard.png**.
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Load dataset
df = pd.read_csv("C:/Users/J J LAPTOP/Desktop/Student-Performance-EDA/data/StudentsPerformance.csv")

# Rename columns (standard lowercase)
df.rename(columns={
    'math score': 'math',
    'reading score': 'reading',
    'writing score': 'writing'
}, inplace=True)

# Create average score
df['average'] = df[['math', 'reading', 'writing']].mean(axis=1)

# Grade function
def assign_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

df['grade'] = df['average'].apply(assign_grade)

sns.set_theme(style="whitegrid", font_scale=1.0)

# IMPORTANT FIX: constrained_layout prevents cut plots
fig, axes = plt.subplots(
    3, 2,
    figsize=(20, 18),
    constrained_layout=True
)

# -------------------- 1 --------------------
sns.histplot(
    data=df,
    x='math',
    hue='gender',
    kde=True,
    ax=axes[0, 0],
    palette="Set2"
)
axes[0, 0].set_title("Math Score Distribution by Gender")
axes[0, 0].set_xlabel("Math Score")

# -------------------- 2 --------------------
sns.boxplot(
    data=df[['math', 'reading', 'writing']],
    ax=axes[0, 1],
    palette="Set3"
)
axes[0, 1].set_title("Score Distribution Across Subjects")

# -------------------- 3 --------------------
sns.scatterplot(
    data=df,
    x='reading',
    y='writing',
    hue='test preparation course',
    ax=axes[1, 0],
    alpha=0.7
)

sns.regplot(
    data=df,
    x='reading',
    y='writing',
    scatter=False,
    ax=axes[1, 0],
    color='black'
)

axes[1, 0].set_title("Reading vs Writing Score Relationship")

# -------------------- 4 --------------------
race_avg = df.groupby('race/ethnicity')[['math', 'reading', 'writing']].mean()

race_avg.plot(kind='bar', ax=axes[1, 1])
axes[1, 1].set_title("Average Scores by Race/Ethnicity")
axes[1, 1].set_ylabel("Score")
axes[1, 1].legend(loc='upper left')

# Rotate labels for clarity
axes[1, 1].tick_params(axis='x', rotation=45)

# -------------------- 5 --------------------
parent_avg = df.groupby('parental level of education')[['average']].mean()
parent_avg = parent_avg.sort_values(by='average')

parent_avg.plot(kind='barh', ax=axes[2, 0], legend=False)
axes[2, 0].set_title("Average Score by Parental Education")
axes[2, 0].set_xlabel("Average Score")

# -------------------- 6 --------------------
grade_counts = df['grade'].value_counts()

axes[2, 1].pie(
    grade_counts,
    labels=grade_counts.index,
    autopct='%1.1f%%',
    startangle=90,
    textprops={'fontsize': 10}
)

axes[2, 1].set_title("Student Performance Grade Distribution")

# -------------------- FINAL --------------------
fig.suptitle("Student Performance EDA Dashboard", fontsize=20, fontweight='bold')

# extra safety spacing (prevents cut bottom charts)
plt.subplots_adjust(top=0.93, hspace=0.4, wspace=0.3)

plt.savefig("eda_dashboard.png", dpi=300, bbox_inches='tight')
plt.show()