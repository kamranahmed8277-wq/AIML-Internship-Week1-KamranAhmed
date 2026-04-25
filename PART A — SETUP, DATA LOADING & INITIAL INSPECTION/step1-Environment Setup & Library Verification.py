# =====================================================
# Part A — Step 1: Environment Setup & Library Verification
# =====================================================

# In this step, we import the required Python libraries such as NumPy,
# Pandas, Matplotlib, and Seaborn. We also disable warnings to keep the
# output clean. Finally, we print the versions of these libraries in a
# formatted table to verify that the environment is correctly configured.

# Import required libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

# Ignore warnings
warnings.filterwarnings('ignore')

# Create formatted version table
print("=" * 10)
print("Library Versions")
print("=" * 10)

print(f"{'Library':<15} {'Version'}")
print("-" * 10)

print(f"{'NumPy':<15} {np.__version__}")
print(f"{'Pandas':<15} {pd.__version__}")
print(f"{'Matplotlib':<15} {plt.matplotlib.__version__}")
print(f"{'Seaborn':<15} {sns.__version__}")